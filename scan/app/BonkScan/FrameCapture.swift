import Accelerate
import ARKit
import AVFoundation
import CoreImage
import Synchronization

/// Keyframes packed for the web side but not yet acknowledged with `frameDone`.
/// Bytes per frame: depth f32le (w*h*4) | confidence u8 (w*h, if hasConfidence) | rgb u8 (cw*ch*3),
/// where w×h is the depth resolution and cw×ch the colour resolution (2× depth).
final class FrameStore: Sendable {
    static let maxPending = 4

    private struct State {
        var frames: [Int: Data] = [:]
        var nextId = 1
        var accepting = false
        /// ARKit's labelled mesh at Finish (MeshSemantics), served to the page as `__semantic`.
        var semantic: Data?
    }
    private let state = Mutex(State())

    /// Frames are only accepted after the web side said `ready`, and while scanning.
    func setAccepting(_ on: Bool) { state.withLock { $0.accepting = on } }

    var hasRoom: Bool { state.withLock { $0.accepting && $0.frames.count < Self.maxPending } }

    /// Stores the bytes and returns their id, or nil when not accepting or full.
    func insert(_ bytes: Data) -> Int? {
        state.withLock { s -> Int? in
            guard s.accepting, s.frames.count < Self.maxPending else { return nil }
            let id = s.nextId
            s.nextId += 1
            s.frames[id] = bytes
            return id
        }
    }

    func bytes(for id: Int) -> Data? { state.withLock { $0.frames[id] } }
    func remove(_ id: Int) { state.withLock { _ = $0.frames.removeValue(forKey: id) } }
    func removeAll() { state.withLock { $0.frames.removeAll(); $0.semantic = nil } }

    func setSemantic(_ data: Data?) { state.withLock { $0.semantic = data } }
    var semantic: Data? { state.withLock { $0.semantic } }
}

/// The JSON metadata passed to `window.bonkNative.frame(id, meta)`.
struct FrameMeta: Encodable {
    /// Depth (and confidence) resolution.
    let width: Int
    let height: Int
    /// RGB resolution: 2× depth (e.g. 512×384), same aspect and field of view as capturedImage.
    let colorWidth: Int
    let colorHeight: Int
    /// fx, fy, cx, cy scaled to the depth resolution.
    let intrinsics: [Float]
    /// camera-to-world, 16 floats column-major (ARKit camera convention, landscape-right).
    let pose: [Float]
    let timestamp: Double
    let hasConfidence: Bool
    /// ARKit exposure offset (EV from the auto-exposure target); fusion undoes it.
    let exposureOffset: Float
}

/// The recording that the home copy is made from.
struct Saved: Sendable {
    let url: URL?
    let depths: Int
    let photos: Int
    let bytes: UInt64
    let failure: String?
}

/// ARSession delegate: picks keyframes and packs them for the web side.
/// Runs on its own serial queue so packing never blocks the UI.
final class FrameCapture: NSObject, ARSessionDelegate, @unchecked Sendable {
    static let minTranslation: Float = 0.03                 // metres
    static let minRotationCos: Float = cos(3 * .pi / 180)   // 3 degrees
    static let minInterval: TimeInterval = 0.2              // seconds

    /// Keyframe spacing for the phone's temperature: when it runs hot, take fewer keyframes
    /// (each one is packed, compressed, written and fused) rather than let iOS throttle it.
    static var interval: TimeInterval {
        switch ProcessInfo.processInfo.thermalState {
        case .serious: return 0.4
        case .critical: return 0.8
        default: return minInterval
        }
    }
    /// RGB is sent at this multiple of the depth resolution (256×192 depth -> 512×384 colour).
    static let colorScale = 2

    let queue = DispatchQueue(label: "science.bonk.scan.capture", qos: .userInitiated)
    private let store: FrameStore
    private let images: KeyframeImages
    private let onFrame: @MainActor (Int, String) -> Void
    private let onTracking: @MainActor (String, Bool) -> Void
    private let onError: @MainActor (String) -> Void

    // Only touched on `queue`.
    private var lastPose: simd_float4x4?
    private var lastTime: TimeInterval = -.infinity
    /// Raw capture of the scan (Documents/Captures/*.bonkcap), keyframed on its own so frames
    /// the fusion had no room for are still kept.
    private let recorder = CaptureRecorder()
    private var recLastPose: simd_float4x4?
    private var recLastTime: TimeInterval = -.infinity
    /// Full-resolution photos for training the twin's look: at most one per
    /// `photoInterval`, at a recorded keyframe, and none while the phone is hot.
    static let photoInterval: TimeInterval = 1.0
    private var photoLastTime: TimeInterval = -.infinity
    /// The recording for the home copy (`HomeRecorder`): raw depth, and the calmest photos.
    private let home = HomeRecorder()
    private var calmest = CalmestFrame<ARFrame>(every: 1.0 / 3)
    private var depthPace = DepthPace()
    private var coach = ScanCoach()
    private var light = LightChoice()
    private var previous: (pose: simd_float4x4, time: TimeInterval)?
    /// How well every bit of surface is recorded, and what draws that over the camera picture.
    private let map = CoverageMap()
    private let overlay: CoverageOverlay?
    private var tidied: TimeInterval = -.infinity, counted: TimeInterval = -.infinity
    private var counting: TimeInterval = 0
    private var left: (open: Int, next: CoverageMap.Place?) = (0, nil)
    private let onCoach: @MainActor (Coaching) -> Void
    private let photoContext = CIContext(options: [.cacheIntermediates: false])

    init(store: FrameStore,
         images: KeyframeImages,
         overlay: CoverageOverlay?,
         onFrame: @escaping @MainActor (Int, String) -> Void,
         onTracking: @escaping @MainActor (String, Bool) -> Void,
         onCoach: @escaping @MainActor (Coaching) -> Void,
         onError: @escaping @MainActor (String) -> Void) {
        self.store = store
        self.images = images
        self.overlay = overlay
        self.onFrame = onFrame
        self.onTracking = onTracking
        self.onCoach = onCoach
        self.onError = onError
    }

    func reset() {
        queue.async {
            self.lastPose = nil; self.lastTime = -.infinity
            self.stableSince = nil; self.warmedUp = false
        }
    }

    /// Frames taken while tracking is limited are recorded (marked, never fused) so a capture
    /// shows when and why tracking struggled. At most one per `minInterval`.
    private func recordLimited(_ frame: ARFrame) {
        guard recorder.isRecording, warmedUp, frame.timestamp - recLastTime >= Self.minInterval,
              let depth = frame.smoothedSceneDepth ?? frame.sceneDepth,
              let packed = Self.pack(frame, depth: depth) else { return }
        recLastTime = frame.timestamp
        let reason: String
        switch frame.camera.trackingState {
        case .limited(.excessiveMotion): reason = "limited:excessiveMotion"
        case .limited(.insufficientFeatures): reason = "limited:insufficientFeatures"
        case .limited(.initializing): reason = "limited:initializing"
        case .limited(.relocalizing): reason = "limited:relocalizing"
        case .limited: reason = "limited"
        case .notAvailable: reason = "notAvailable"
        case .normal: reason = "normal"
        }
        recorder.append(packed: packed.bytes, meta: packed.meta, extra: .init(
            tracking: reason,
            depth_kind: frame.smoothedSceneDepth != nil ? "smoothed" : "raw",
            ambient_lux: frame.lightEstimate.map { Float($0.ambientIntensity) },
            color_temperature_k: frame.lightEstimate.map { Float($0.ambientColorTemperature) },
            exposure_s: frame.camera.exposureDuration,
            exposure_offset: frame.camera.exposureOffset,
            fused: false))
    }

    /// Starts (or restarts) recording the raw capture.
    func startRecording(device: String, name: String) {
        queue.async {
            self.recorder.start()
            self.home.start(in: CaptureRecorder.capturesDirectory, name: name, device: device)
            self.calmest = CalmestFrame(every: 1.0 / 3)
            self.depthPace = DepthPace()
            self.coach = ScanCoach()
            self.light = LightChoice()
            self.previous = nil
            self.map.clear()
            self.overlay?.clear()
            self.tidied = -.infinity
            self.counted = -.infinity
            self.left = (0, nil)
            self.recLastPose = nil
            self.recLastTime = -.infinity
            self.photoLastTime = -.infinity
        }
    }

    /// Stops recording and writes the files; `done` gets what the home copy needs, on the main actor.
    ///
    /// Older recordings stay on the phone. Until version 0.2 the ninth recording deleted the first one, which
    /// loses rooms when somebody scans a whole home.
    func finishRecording(device: String, name: String, done: @escaping @MainActor (Saved) -> Void) {
        queue.async {
            if let last = self.calmest.flush() { self.keepPhoto(last.frame, blur: last.blur) }
            let depths = self.home.depths, photos = self.home.photos, bytes = self.home.bytes
            let failure = self.home.failure
            let url = self.home.finish()
            _ = self.recorder.finish(device: device, name: name)
            let saved = Saved(url: url, depths: depths, photos: photos, bytes: bytes, failure: failure)
            DispatchQueue.main.async { MainActor.assumeIsolated { done(saved) } }
        }
    }

    func cancelRecording() {
        queue.async { self.recorder.cancel(); self.home.cancel() }
    }

    // MARK: ARSessionDelegate (called on `queue`)

    /// Tracking must have been normal, with the world map at least extending, for this long
    /// before keyframes count. On real scans ARKit reported "normal" while the first 3 s of
    /// poses slid 1.35 m and then snapped back: those frames smeared the start of the twin.
    static let warmup: TimeInterval = 1.5
    private var stableSince: TimeInterval?
    private var warmedUp = false

    func session(_ session: ARSession, didUpdate frame: ARFrame) {
        overlay?.show(frame)
        let camera = frame.camera
        let mapping = frame.worldMappingStatus
        guard case .normal = camera.trackingState else {
            stableSince = nil
            recordLimited(frame)
            return
        }
        if !warmedUp {
            guard mapping == .extending || mapping == .mapped else { stableSince = nil; return }
            let since = stableSince ?? frame.timestamp
            stableSince = since
            guard frame.timestamp - since >= Self.warmup else { return }
            warmedUp = true
            let onTracking = self.onTracking
            DispatchQueue.main.async { MainActor.assumeIsolated { onTracking("Tracking", true) } }
            // The camera has settled on the light of this room. From here on the tint stays, so that the
            // same wall has the same colour in every photo.
            Self.holdTint(true)
        }
        recordHome(frame)
        func due(_ last: simd_float4x4?, _ t: TimeInterval) -> Bool {
            frame.timestamp - t >= Self.interval
                && (last.map { Self.moved(from: $0, to: camera.transform) } ?? true)
        }
        let fuse = due(lastPose, lastTime) && store.hasRoom
        let record = recorder.isRecording && due(recLastPose, recLastTime)
        guard fuse || record else { return }
        let smoothed = frame.smoothedSceneDepth
        guard let depth = smoothed ?? frame.sceneDepth,
              let packed = Self.pack(frame, depth: depth) else { return }
        if record {
            recLastPose = camera.transform
            recLastTime = frame.timestamp
            let light = frame.lightEstimate
            recorder.append(packed: packed.bytes, meta: packed.meta, extra: .init(
                tracking: "normal",
                depth_kind: smoothed != nil ? "smoothed" : "raw",
                ambient_lux: light.map { Float($0.ambientIntensity) },
                color_temperature_k: light.map { Float($0.ambientColorTemperature) },
                exposure_s: camera.exposureDuration,
                exposure_offset: camera.exposureOffset,
                fused: fuse))
            recordPhoto(frame)
        }
        guard fuse,
              let json = try? String(decoding: JSONEncoder().encode(packed.meta), as: UTF8.self),
              let id = store.insert(packed.bytes)
        else { return }
        lastPose = camera.transform
        lastTime = frame.timestamp
        let onFrame = self.onFrame
        DispatchQueue.main.async { MainActor.assumeIsolated { onFrame(id, json) } }
        // Colour copy for object identification after Finish (see Classifier.swift).
        if let jpeg = KeyframeImages.jpeg(from: frame.capturedImage) { images.insert(jpeg, for: id) }
    }

    // MARK: The recording for the home copy

    /// Every frame comes through here, sixty a second. Little is kept.
    private func recordHome(_ frame: ARFrame) {
        guard home.isRecording else { return }
        let camera = frame.camera, pose = camera.transform, t = frame.timestamp
        let thermal = ProcessInfo.processInfo.thermalState
        let hot = thermal == .serious || thermal == .critical
        depthPace.every = thermal == .critical ? 0.4 : hot ? 0.2 : 0.1
        calmest.every = thermal == .critical ? 2 : hot ? 1 : 1.0 / 3
        if let stops = light.hear(offset: camera.exposureOffset) { ScanModel.setExposureBias(stops) }

        let blur = previous.map {
            ScanPace.blur(from: $0.pose, to: pose, seconds: t - $0.time, focal: camera.intrinsics.columns.0.x,
                          exposure: camera.exposureDuration, distance: 1.5)
        } ?? .infinity
        if let p = previous, t > p.time {
            speed = (ScanPace.angle(p.pose, pose) + simd_distance(ScanPace.position(p.pose), ScanPace.position(pose)) / 1.5) / Float(t - p.time)
        }
        previous = (pose, t)
        if depthPace.due(pose, at: t) { keepDepth(frame, speed: speed) }
        // One frame is held back at a time. ARKit only minds when an app holds many.
        guard let best = calmest.offer(frame, blur: blur, at: t) else { return }
        keepPhoto(best.frame, blur: best.blur)
        let word = coach.hear(blur: best.blur, distance: Self.middleDistance(frame), fields: Self.fields(frame), pose: pose, at: t)
        if t - counted >= max(1, 30 * counting) {  // a whole home has more to count than a room
            counted = t
            let began = CACurrentMediaTime(), places = map.summary().places
            left = (places.count, map.next(places, from: pose))
            counting = CACurrentMediaTime() - began
        }
        let news = Coaching(word: word?.rawValue ?? here, photos: home.photos, loopMatters: coach.loopMatters,
                            loopClosed: coach.loopClosed, failure: home.failure, open: left.open, next: left.next)
        let onCoach = self.onCoach
        DispatchQueue.main.async { MainActor.assumeIsolated { onCoach(news) } }
    }

    private static func fields(_ frame: ARFrame) -> Int {
        let p = frame.capturedImage
        guard CVPixelBufferGetPlaneCount(p) == 2, CVPixelBufferLockBaseAddress(p, .readOnly) == kCVReturnSuccess else { return 48 }
        defer { CVPixelBufferUnlockBaseAddress(p, .readOnly) }
        guard let base = CVPixelBufferGetBaseAddressOfPlane(p, 0) else { return 48 }
        return BareView.fields(luma: base.assumingMemoryBound(to: UInt8.self), rowBytes: CVPixelBufferGetBytesPerRowOfPlane(p, 0),
                               width: CVPixelBufferGetWidthOfPlane(p, 0), height: CVPixelBufferGetHeightOfPlane(p, 0))
    }

    private func keepPhoto(_ frame: ARFrame, blur: Float) {
        // With its own depth, taken in the same moment.
        keepDepth(frame, speed: 0, blur: blur)
        let image = frame.capturedImage
        guard let jpeg = photoContext.jpegRepresentation(
            of: CIImage(cvPixelBuffer: image),
            colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!,
            options: [CIImageRepresentationOption(rawValue: kCGImageDestinationLossyCompressionQuality as String): 0.9]
        ) else { return }
        var shot = Self.shot(frame, width: CVPixelBufferGetWidth(image), height: CVPixelBufferGetHeight(image))
        shot.blur_px = blur
        home.add(photo: jpeg, shot: shot)
    }

    private var speed: Float = 0
    /// What the surface in the middle of the picture needs, in words.
    private var here: String?

    /// `blur`: of the photo that was taken with it.
    private func keepDepth(_ frame: ARFrame, speed: Float, blur: Float? = nil) {
        guard let depth = frame.sceneDepth ?? frame.smoothedSceneDepth, let trust = depth.confidenceMap,
              CVPixelBufferGetPixelFormatType(depth.depthMap) == kCVPixelFormatType_DepthFloat32,
              CVPixelBufferGetPixelFormatType(trust) == kCVPixelFormatType_OneComponent8 else { return }
        let w = CVPixelBufferGetWidth(depth.depthMap), h = CVPixelBufferGetHeight(depth.depthMap)
        guard CVPixelBufferGetWidth(trust) == w, CVPixelBufferGetHeight(trust) == h else { return }
        var metres = [Float](repeating: 0, count: w * h), sure = [UInt8](repeating: 0, count: w * h)
        let ok = metres.withUnsafeMutableBytes { m in
            sure.withUnsafeMutableBytes { s in
                Self.copyRows(depth.depthMap, rowBytes: w * 4, height: h, into: m.baseAddress!)
                    && Self.copyRows(trust, rowBytes: w, height: h, into: s.baseAddress!)
            }
        }
        guard ok else { return }
        var shot = Self.shot(frame, width: w, height: h)
        shot.depth_kind = frame.sceneDepth != nil ? "raw" : "smoothed"
        metres.withUnsafeBufferPointer { m in
            sure.withUnsafeBufferPointer { s in
                home.add(depth: m, trust: s, shot: shot)
                let look = CoverageMap.Look(pose: frame.camera.transform, lens: SIMD4(shot.lens[0], shot.lens[1], shot.lens[2], shot.lens[3]),
                                            width: w, height: h, speed: speed,
                                            photo: blur.map { ($0, frame.camera.intrinsics.columns.0.x) })
                map.add(depth: m, trust: s, look: look)
                if frame.timestamp - tidied >= 0.5 {
                    tidied = frame.timestamp
                    map.clearAir(depth: m, trust: s, look: look)
                    map.seeAir(depth: m, trust: s, look: look)
                    here = switch map.needInFront(depth: m, look: look) {
                    case .closer: "Go closer here"
                    case .calmer: "Once more here, slowly"
                    default: nil
                    }
                }
            }
        }
        overlay?.update(map, around: ScanPace.position(frame.camera.transform))
    }

    /// Place, lens and light of a frame, with the lens scaled to a picture of this size.
    private static func shot(_ frame: ARFrame, width: Int, height: Int) -> HomeRecorder.Shot {
        let camera = frame.camera, k = camera.intrinsics, t = camera.transform
        let sx = Float(width) / Float(camera.imageResolution.width), sy = Float(height) / Float(camera.imageResolution.height)
        let iso = (frame.exifData["ISOSpeedRatings"] as? [NSNumber])?.first?.floatValue
        let mapping = switch frame.worldMappingStatus {
        case .mapped: "mapped"
        case .extending: "extending"
        case .limited: "limited"
        default: "none"
        }
        return HomeRecorder.Shot(
            time: frame.timestamp,
            pose: [t.columns.0, t.columns.1, t.columns.2, t.columns.3].flatMap { [$0.x, $0.y, $0.z, $0.w] },
            lens: [k.columns.0.x * sx, k.columns.1.y * sy, k.columns.2.x * sx, k.columns.2.y * sy],
            width: width, height: height,
            exposure_s: camera.exposureDuration, exposure_offset: camera.exposureOffset,
            iso: iso, mapping: mapping)
    }

    /// How far away the middle of the picture is, in metres; 0 if the sensor doesn't know.
    private static func middleDistance(_ frame: ARFrame) -> Float {
        guard let map = (frame.sceneDepth ?? frame.smoothedSceneDepth)?.depthMap,
              CVPixelBufferGetPixelFormatType(map) == kCVPixelFormatType_DepthFloat32 else { return 0 }
        CVPixelBufferLockBaseAddress(map, .readOnly)
        defer { CVPixelBufferUnlockBaseAddress(map, .readOnly) }
        guard let base = CVPixelBufferGetBaseAddress(map) else { return 0 }
        let w = CVPixelBufferGetWidth(map), h = CVPixelBufferGetHeight(map), stride = CVPixelBufferGetBytesPerRow(map)
        var d: [Float] = []
        for v in Swift.stride(from: h / 4, to: 3 * h / 4, by: 8) {
            let row = (base + v * stride).assumingMemoryBound(to: Float.self)
            for u in Swift.stride(from: w / 4, to: 3 * w / 4, by: 8) where row[u].isFinite && row[u] > 0 { d.append(row[u]) }
        }
        d.sort()
        return d.isEmpty ? 0 : d[d.count / 2]
    }

    /// Holds the camera's tint, or lets it follow the light again.
    static func holdTint(_ on: Bool) {
        guard let device = ARWorldTrackingConfiguration.configurableCaptureDeviceForPrimaryCamera else { return }
        let mode: AVCaptureDevice.WhiteBalanceMode = on ? .locked : .continuousAutoWhiteBalance
        guard device.isWhiteBalanceModeSupported(mode), (try? device.lockForConfiguration()) != nil else { return }
        device.whiteBalanceMode = mode
        device.unlockForConfiguration()
    }

    /// The keyframe just recorded, as a full-resolution JPEG (GPU-encoded).
    private func recordPhoto(_ frame: ARFrame) {
        let thermal = ProcessInfo.processInfo.thermalState
        guard frame.timestamp - photoLastTime >= Self.photoInterval,
              thermal != .serious, thermal != .critical else { return }
        let image = frame.capturedImage
        let w = CVPixelBufferGetWidth(image), h = CVPixelBufferGetHeight(image)
        guard let jpeg = photoContext.jpegRepresentation(
            of: CIImage(cvPixelBuffer: image),
            colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!,
            options: [CIImageRepresentationOption(rawValue: kCGImageDestinationLossyCompressionQuality as String): 0.85]
        ) else { return }
        photoLastTime = frame.timestamp
        recorder.appendPhoto(jpeg, width: w, height: h)
    }

    func session(_ session: ARSession, cameraDidChangeTrackingState camera: ARCamera) {
        var (text, ok) = Self.describe(camera.trackingState)
        if ok && !warmedUp { (text, ok) = ("Getting ready — look around slowly", false) }
        let onTracking = self.onTracking
        DispatchQueue.main.async { MainActor.assumeIsolated { onTracking(text, ok) } }
    }

    func session(_ session: ARSession, didFailWithError error: any Error) {
        let message = "AR session failed: \(error.localizedDescription)"
        let onError = self.onError
        DispatchQueue.main.async { MainActor.assumeIsolated { onError(message) } }
    }

    // MARK: Keyframe selection

    static func moved(from a: simd_float4x4, to b: simd_float4x4) -> Bool {
        let ta = SIMD3(a.columns.3.x, a.columns.3.y, a.columns.3.z)
        let tb = SIMD3(b.columns.3.x, b.columns.3.y, b.columns.3.z)
        if simd_distance(ta, tb) > minTranslation { return true }
        // cos(angle of Ra^T Rb) = (trace - 1) / 2
        func c(_ v: SIMD4<Float>) -> SIMD3<Float> { SIMD3(v.x, v.y, v.z) }
        let trace = simd_dot(c(a.columns.0), c(b.columns.0))
            + simd_dot(c(a.columns.1), c(b.columns.1))
            + simd_dot(c(a.columns.2), c(b.columns.2))
        return (trace - 1) / 2 < minRotationCos
    }

    static func describe(_ state: ARCamera.TrackingState) -> (String, Bool) {
        switch state {
        case .normal: return ("Tracking", true)
        case .notAvailable: return ("Tracking unavailable", false)
        case .limited(.initializing): return ("Initializing — move slowly", false)
        case .limited(.excessiveMotion): return ("Slow down", false)
        case .limited(.insufficientFeatures): return ("Too few features — add light or texture", false)
        case .limited(.relocalizing): return ("Relocalizing", false)
        case .limited: return ("Tracking limited", false)
        }
    }

    // MARK: Frame packing

    /// Depth f32 | confidence u8 at depth resolution | rgb u8 at `colorScale`× depth resolution, plus metadata.
    /// The confidence block is present only when `hasConfidence` is true (web/scan.js reads it that way).
    /// ARKit always supplies a confidence map with LiDAR depth, so in practice it is always there.
    static func pack(_ frame: ARFrame, depth: ARDepthData) -> (bytes: Data, meta: FrameMeta)? {
        let depthMap = depth.depthMap
        guard CVPixelBufferGetPixelFormatType(depthMap) == kCVPixelFormatType_DepthFloat32 else { return nil }
        let w = CVPixelBufferGetWidth(depthMap), h = CVPixelBufferGetHeight(depthMap)
        guard w > 0, h > 0, w % 2 == 0, h % 2 == 0 else { return nil }
        let n = w * h

        let confidence = depth.confidenceMap.flatMap { conf in
            CVPixelBufferGetPixelFormatType(conf) == kCVPixelFormatType_OneComponent8
                && CVPixelBufferGetWidth(conf) == w && CVPixelBufferGetHeight(conf) == h ? conf : nil
        }
        let hasConfidence = confidence != nil
        let (cw, ch) = colorSize(depthWidth: w, depthHeight: h, image: frame.capturedImage)
        let rgbOffset = n * 4 + (hasConfidence ? n : 0)
        var bytes = Data(count: rgbOffset + cw * ch * 3)
        let ok = bytes.withUnsafeMutableBytes { raw -> Bool in
            guard let base = raw.baseAddress,
                  copyRows(depthMap, rowBytes: w * 4, height: h, into: base) else { return false }
            if let confidence, !copyRows(confidence, rowBytes: w, height: h, into: base + n * 4) { return false }
            return downsampleRGB(frame.capturedImage, width: cw, height: ch, into: base + rgbOffset)
        }
        guard ok else { return nil }
        // People move: whoever walks through the scan would be fused as a ghost. ARKit's person
        // segmentation (when running) marks them; their depth becomes "no measurement".
        if let seg = frame.segmentationBuffer {
            bytes.withUnsafeMutableBytes { raw in
                if let base = raw.baseAddress { maskPeople(seg, depth: base.assumingMemoryBound(to: Float.self), width: w, height: h) }
            }
        }

        let camera = frame.camera
        let k = camera.intrinsics
        let sx = Float(w) / Float(camera.imageResolution.width)
        let sy = Float(h) / Float(camera.imageResolution.height)
        let t = camera.transform
        let pose = [t.columns.0, t.columns.1, t.columns.2, t.columns.3].flatMap { [$0.x, $0.y, $0.z, $0.w] }
        let meta = FrameMeta(
            width: w, height: h,
            colorWidth: cw, colorHeight: ch,
            intrinsics: [k.columns.0.x * sx, k.columns.1.y * sy, k.columns.2.x * sx, k.columns.2.y * sy],
            pose: pose,
            timestamp: frame.timestamp,
            hasConfidence: hasConfidence,
            exposureOffset: camera.exposureOffset)
        return (bytes: bytes, meta: meta)
    }

    /// Zeroes depth where the segmentation buffer (any resolution) marks a person, but only for
    /// regions shaped like one: touching the frame edge (your own feet, someone walking in) or
    /// covering ≥ 8 % of it. On the first real scan, ARKit's person mask also lit up on clothes,
    /// bags and a laundry bag in the middle of the view: exactly the socks and clutter Bonk is
    /// meant to keep.
    static func maskPeople(_ seg: CVPixelBuffer, depth: UnsafeMutablePointer<Float>, width w: Int, height h: Int) {
        guard CVPixelBufferGetPixelFormatType(seg) == kCVPixelFormatType_OneComponent8 else { return }
        CVPixelBufferLockBaseAddress(seg, .readOnly)
        defer { CVPixelBufferUnlockBaseAddress(seg, .readOnly) }
        guard let base = CVPixelBufferGetBaseAddress(seg) else { return }
        let sw = CVPixelBufferGetWidth(seg), sh = CVPixelBufferGetHeight(seg)
        let stride = CVPixelBufferGetBytesPerRow(seg)
        let px = base.assumingMemoryBound(to: UInt8.self)
        var person = [Bool](repeating: false, count: w * h)
        var any = false
        for v in 0..<h {
            let sv = min(sh - 1, v * sh / h)
            for u in 0..<w where px[sv * stride + min(sw - 1, u * sw / w)] != 0 {
                person[v * w + u] = true
                any = true
            }
        }
        guard any else { return }
        var seen = [Bool](repeating: false, count: w * h)
        var stack: [Int] = []
        var region: [Int] = []
        for start in 0..<(w * h) where person[start] && !seen[start] {
            region.removeAll(keepingCapacity: true)
            var touchesEdge = false
            stack.append(start)
            seen[start] = true
            while let i = stack.popLast() {
                region.append(i)
                let u = i % w, v = i / w
                if u == 0 || v == 0 || u == w - 1 || v == h - 1 { touchesEdge = true }
                for (du, dv) in [(1, 0), (-1, 0), (0, 1), (0, -1)] {
                    let nu = u + du, nv = v + dv
                    guard nu >= 0, nv >= 0, nu < w, nv < h else { continue }
                    let j = nv * w + nu
                    if person[j] && !seen[j] { seen[j] = true; stack.append(j) }
                }
            }
            if touchesEdge || region.count * 100 >= w * h * 8 {
                for i in region { depth[i] = 0 }
            }
        }
    }

    /// `colorScale`× the depth size, capped at the camera image size; both even. Depth and
    /// capturedImage share aspect and field of view, so the colour does too.
    static func colorSize(depthWidth w: Int, depthHeight h: Int, image: CVPixelBuffer) -> (Int, Int) {
        let iw = CVPixelBufferGetWidth(image), ih = CVPixelBufferGetHeight(image)
        let s = max(1, min(colorScale, iw / w, ih / h))
        return (w * s, h * s)
    }

    /// Copies a single-plane buffer row by row, dropping any row padding.
    static func copyRows(_ buffer: CVPixelBuffer, rowBytes: Int, height: Int, into dst: UnsafeMutableRawPointer) -> Bool {
        CVPixelBufferLockBaseAddress(buffer, .readOnly)
        defer { CVPixelBufferUnlockBaseAddress(buffer, .readOnly) }
        guard let src = CVPixelBufferGetBaseAddress(buffer) else { return false }
        let stride = CVPixelBufferGetBytesPerRow(buffer)
        guard stride >= rowBytes else { return false }
        for row in 0..<height {
            (dst + row * rowBytes).copyMemory(from: src + row * stride, byteCount: rowBytes)
        }
        return true
    }

    /// YCbCr 4:2:0 bi-planar camera image -> RGB8 at width x height (vImage Lanczos resampling).
    static func downsampleRGB(_ image: CVPixelBuffer, width w: Int, height h: Int, into dst: UnsafeMutableRawPointer) -> Bool {
        let argbData = UnsafeMutableRawPointer.allocate(byteCount: w * h * 4, alignment: 64)
        defer { argbData.deallocate() }
        guard downsampleARGB(image, width: w, height: h, into: argbData) else { return false }
        var argb = vImage_Buffer(data: argbData, height: vImagePixelCount(h), width: vImagePixelCount(w), rowBytes: w * 4)
        var rgb = vImage_Buffer(data: dst, height: vImagePixelCount(h), width: vImagePixelCount(w), rowBytes: w * 3)
        return vImageConvert_ARGB8888toRGB888(&argb, &rgb, vImage_Flags(kvImageNoFlags)) == kvImageNoError
    }

    /// YCbCr 4:2:0 bi-planar camera image -> ARGB8888 (alpha 255) at width x height; both even.
    static func downsampleARGB(_ image: CVPixelBuffer, width w: Int, height h: Int, into dst: UnsafeMutableRawPointer) -> Bool {
        guard w > 0, h > 0, w % 2 == 0, h % 2 == 0 else { return false }
        var range: vImage_YpCbCrPixelRange
        switch CVPixelBufferGetPixelFormatType(image) {
        case kCVPixelFormatType_420YpCbCr8BiPlanarFullRange:
            range = vImage_YpCbCrPixelRange(Yp_bias: 0, CbCr_bias: 128, YpRangeMax: 255, CbCrRangeMax: 255,
                                            YpMax: 255, YpMin: 0, CbCrMax: 255, CbCrMin: 0)
        case kCVPixelFormatType_420YpCbCr8BiPlanarVideoRange:
            range = vImage_YpCbCrPixelRange(Yp_bias: 16, CbCr_bias: 128, YpRangeMax: 235, CbCrRangeMax: 240,
                                            YpMax: 235, YpMin: 16, CbCrMax: 240, CbCrMin: 16)
        default:
            return false
        }
        guard CVPixelBufferGetPlaneCount(image) == 2 else { return false }

        // ITU-R BT.601, as used for ARKit's captured image.
        var matrix = vImage_YpCbCrToARGBMatrix(Yp: 1, Cr_R: 1.402, Cr_G: -0.714136, Cb_G: -0.344136, Cb_B: 1.772)
        var info = vImage_YpCbCrToARGB()
        guard vImageConvert_YpCbCrToARGB_GenerateConversion(
            &matrix, &range, &info, kvImage420Yp8_CbCr8, kvImageARGB8888, vImage_Flags(kvImageNoFlags)) == kvImageNoError
        else { return false }

        CVPixelBufferLockBaseAddress(image, .readOnly)
        defer { CVPixelBufferUnlockBaseAddress(image, .readOnly) }
        func plane(_ i: Int) -> vImage_Buffer? {
            guard let p = CVPixelBufferGetBaseAddressOfPlane(image, i) else { return nil }
            return vImage_Buffer(data: p,
                                 height: vImagePixelCount(CVPixelBufferGetHeightOfPlane(image, i)),
                                 width: vImagePixelCount(CVPixelBufferGetWidthOfPlane(image, i)),
                                 rowBytes: CVPixelBufferGetBytesPerRowOfPlane(image, i))
        }
        guard var srcY = plane(0), var srcC = plane(1) else { return false }

        let n = w * h
        let scratch = UnsafeMutableRawPointer.allocate(byteCount: n + n / 2, alignment: 64)
        defer { scratch.deallocate() }
        var y = vImage_Buffer(data: scratch, height: vImagePixelCount(h), width: vImagePixelCount(w), rowBytes: w)
        var c = vImage_Buffer(data: scratch + n, height: vImagePixelCount(h / 2), width: vImagePixelCount(w / 2), rowBytes: w)
        var argb = vImage_Buffer(data: dst, height: vImagePixelCount(h), width: vImagePixelCount(w), rowBytes: w * 4)
        let flags = vImage_Flags(kvImageNoFlags)
        return vImageScale_Planar8(&srcY, &y, nil, flags) == kvImageNoError
            && vImageScale_CbCr8(&srcC, &c, nil, flags) == kvImageNoError
            && vImageConvert_420Yp8_CbCr8ToARGB8888(&y, &c, &argb, &info, nil, 255, flags) == kvImageNoError
    }
}
