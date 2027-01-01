import ARKit
import CoreVideo
import Metal
import RealityKit
import Synchronization

/// Draws what is still missing over the live camera picture, sixty times a second, as the last step of every picture
/// that RealityKit draws. What to draw comes from `CoverageMap`, and how from Coverage.metal:
///
/// - dark with stripes: not recorded yet
/// - amber: recorded, but too fast, from too far away or too briefly
/// - the plain camera picture: done
///
/// Until version 0.2 this was a small square for every 3 cm of surface, five times a second.
///
/// `show`, `update` and `clear` are called on the capture queue, `draw` wherever RealityKit draws.
final class CoverageOverlay: @unchecked Sendable {
    /// Where the newest depth picture is, and how to get from the screen to it.
    private struct Now {
        var depth: CVPixelBuffer?
        var pose = matrix_identity_float4x4
        var lens = SIMD4<Float>.zero
        var turn = SIMD4<Float>.zero, shift = SIMD2<Float>.zero
        var orientation = UIInterfaceOrientation.portrait
        var screen = CGSize(width: 1, height: 1)
        var scale: Float = 3
    }
    private struct Box: @unchecked Sendable { var now = Now() }
    private let box = Mutex(Box())
    private let painter: CoveragePainter
    private var textures: CVMetalTextureCache?

    init?() {
        guard let device = MTLCreateSystemDefaultDevice(), let library = device.makeDefaultLibrary(),
              let painter = try? CoveragePainter(device: device, library: library),
              CVMetalTextureCacheCreate(nil, nil, device, nil, &textures) == kCVReturnSuccess else { return nil }
        self.painter = painter
    }

    /// The screen's shape and which way up it is held.
    @MainActor
    func fit(_ view: ARView) {
        guard let scene = view.window?.windowScene, view.bounds.width > 0 else { return }
        let way = scene.interfaceOrientation, size = view.bounds.size, scale = Float(view.contentScaleFactor)
        box.withLock { $0.now.orientation = way; $0.now.screen = size; $0.now.scale = scale }
    }

    /// Switches the drawing on or off.
    @MainActor
    func draw(in view: ARView, _ on: Bool) {
        view.renderCallbacks.postProcess = on ? Self.drawer(self) : nil
    }

    /// Made outside the main actor: RealityKit may call it from another thread.
    private nonisolated static func drawer(_ overlay: CoverageOverlay) -> (ARView.PostProcessContext) -> Void {
        { context in overlay.draw(context) }
    }

    // MARK: From the capture queue

    func show(_ frame: ARFrame) {
        guard let depth = (frame.smoothedSceneDepth ?? frame.sceneDepth)?.depthMap,
              CVPixelBufferGetPixelFormatType(depth) == kCVPixelFormatType_DepthFloat32 else { return }
        let (way, size) = box.withLock { ($0.now.orientation, $0.now.screen) }
        guard size.width > 1 else { return }  // not on the screen yet
        let back = frame.displayTransform(for: way, viewportSize: size).inverted()
        let camera = frame.camera, k = camera.intrinsics
        let sx = Float(CVPixelBufferGetWidth(depth)) / Float(camera.imageResolution.width)
        let sy = Float(CVPixelBufferGetHeight(depth)) / Float(camera.imageResolution.height)
        let fresh = Box(now: Now(depth: depth, pose: camera.transform,
                                 lens: SIMD4(k.columns.0.x * sx, k.columns.1.y * sy, k.columns.2.x * sx, k.columns.2.y * sy),
                                 turn: SIMD4(Float(back.a), Float(back.b), Float(back.c), Float(back.d)),
                                 shift: SIMD2(Float(back.tx), Float(back.ty))))
        box.withLock {
            $0.now.depth = fresh.now.depth
            $0.now.pose = fresh.now.pose
            $0.now.lens = fresh.now.lens
            $0.now.turn = fresh.now.turn
            $0.now.shift = fresh.now.shift
        }
    }

    func update(_ map: CoverageMap, around eye: SIMD3<Float>) { painter.update(map, around: eye) }
    func clear() { painter.clear() }

    // MARK: For the arrow

    /// Which way a place lies, as seen on the screen: radians clockwise from "up". Nil if it is straight ahead.
    func bearing(to place: SIMD3<Float>) -> (angle: Double, metres: Float)? {
        let (pose, way) = box.withLock { ($0.now.pose, $0.now.orientation) }
        let p = pose.inverse * SIMD4(place, 1), far = simd_length(SIMD3(p.x, p.y, p.z))
        guard far > 0.05, -p.z / far < cos(20 * .pi / 180) else { return nil }
        // The camera's own right and up are those of a phone lying on its left side.
        let (right, up): (Float, Float) = switch way {
        case .portrait: (p.y, -p.x)
        case .portraitUpsideDown: (-p.y, p.x)
        case .landscapeLeft: (-p.x, -p.y)
        default: (p.x, p.y)
        }
        return (Double(atan2(right, up)), far)
    }

    // MARK: From RealityKit

    private func draw(_ context: ARView.PostProcessContext) {
        let now = box.withLock { $0 }.now
        if let depth = now.depth, let textures {
            var cut: CVMetalTexture?
            CVMetalTextureCacheCreateTextureFromImage(nil, textures, depth, nil, .r32Float, CVPixelBufferGetWidth(depth),
                                                      CVPixelBufferGetHeight(depth), 0, &cut)
            if let cut, let texture = CVMetalTextureGetTexture(cut),
               painter.draw(context.commandBuffer, picture: context.sourceColorTexture, depth: texture, target: context.targetColorTexture,
                            look: .init(pose: now.pose, lens: now.lens, window: CoveragePainter.metres, turn: now.turn, shift: now.shift,
                                        dots: now.scale, strength: 1)) {
                // The chip reads the depth picture later. Until then it must stay.
                let keep = Held(cut: cut, depth: depth)
                context.commandBuffer.addCompletedHandler { _ in withExtendedLifetime(keep) {} }
                return
            }
        }
        // Nothing to show yet: the picture as it is.
        guard let copy = context.commandBuffer.makeBlitCommandEncoder() else { return }
        copy.copy(from: context.sourceColorTexture, to: context.targetColorTexture)
        copy.endEncoding()
    }
    private struct Held: @unchecked Sendable { let cut: CVMetalTexture; let depth: CVPixelBuffer }
}
