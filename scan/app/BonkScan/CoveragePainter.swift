import Foundation
import Metal
import simd

/// Draws what is still missing over the camera picture, with Coverage.metal. No ARKit and no RealityKit in here, so the
/// same code draws on a Mac (`Tests/replay.swift`).
final class CoveragePainter {
    /// The same layout as `CoverageLook` in Coverage.metal.
    struct Look {
        var pose: simd_float4x4
        var lens: SIMD4<Float>
        var window: SIMD4<Float>
        var turn: SIMD4<Float>
        var shift: SIMD2<Float>
        var dots: Float
        var strength: Float
    }
    static let metres = SIMD4(SIMD3<Float>(CoverageMap.window) * 16 * CoverageMap.cell, 0)

    enum Trouble: Error { case noTexture, noProgram }

    private let lookup: MTLComputePipelineState, paint: MTLComputePipelineState
    private let map: MTLTexture
    private let device: MTLDevice
    private var state: MTLTexture?

    init(device: MTLDevice, library: MTLLibrary) throws {
        self.device = device
        guard let a = library.makeFunction(name: "coverage_lookup"), let b = library.makeFunction(name: "coverage_draw") else { throw Trouble.noProgram }
        lookup = try device.makeComputePipelineState(function: a)
        paint = try device.makeComputePipelineState(function: b)
        let d = MTLTextureDescriptor()
        d.textureType = .type3D
        d.pixelFormat = .rg8Unorm
        d.width = Int(CoverageMap.window.x) * 16
        d.height = Int(CoverageMap.window.y) * 16
        d.depth = Int(CoverageMap.window.z) * 16
        d.usage = .shaderRead
        d.storageMode = .shared
        guard let t = device.makeTexture(descriptor: d) else { throw Trouble.noTexture }
        map = t
        clear()
    }

    func clear() {
        let none = [UInt8](repeating: 0, count: map.width * map.height * 2)
        for z in 0..<map.depth {
            map.replace(region: MTLRegionMake3D(0, 0, z, map.width, map.height, 1), mipmapLevel: 0, slice: 0,
                        withBytes: none, bytesPerRow: map.width * 2, bytesPerImage: none.count)
        }
    }

    /// Copies what changed to the chip. A picture that is being drawn meanwhile may show half of it, for one sixtieth of a second.
    func update(_ coverage: CoverageMap, around eye: SIMD3<Float>) {
        coverage.upload(around: eye) { slot, bytes in
            map.replace(region: MTLRegionMake3D(Int(slot.x) * 16, Int(slot.y) * 16, Int(slot.z) * 16, 16, 16, 16), mipmapLevel: 0, slice: 0,
                        withBytes: bytes, bytesPerRow: 32, bytesPerImage: 512)
        }
    }

    /// Returns false, and draws nothing, if the chip refuses.
    @discardableResult
    func draw(_ commands: MTLCommandBuffer, picture: MTLTexture, depth: MTLTexture, target: MTLTexture, look: Look) -> Bool {
        if state == nil || state!.width != depth.width || state!.height != depth.height {
            let d = MTLTextureDescriptor.texture2DDescriptor(pixelFormat: .rg16Float, width: depth.width, height: depth.height, mipmapped: false)
            d.usage = [.shaderRead, .shaderWrite]
            d.storageMode = .private
            state = device.makeTexture(descriptor: d)
        }
        guard let state, let e = commands.makeComputeCommandEncoder() else { return false }
        var look = look
        e.setComputePipelineState(lookup)
        e.setTexture(depth, index: 0)
        e.setTexture(map, index: 1)
        e.setTexture(state, index: 2)
        e.setBytes(&look, length: MemoryLayout<Look>.stride, index: 0)
        e.dispatchThreads(MTLSize(width: depth.width, height: depth.height, depth: 1), threadsPerThreadgroup: MTLSize(width: 16, height: 16, depth: 1))
        e.setComputePipelineState(paint)
        e.setTexture(picture, index: 0)
        e.setTexture(state, index: 1)
        e.setTexture(target, index: 2)
        e.setBytes(&look, length: MemoryLayout<Look>.stride, index: 0)
        e.dispatchThreads(MTLSize(width: target.width, height: target.height, depth: 1), threadsPerThreadgroup: MTLSize(width: 16, height: 16, depth: 1))
        e.endEncoding()
        return true
    }
}
