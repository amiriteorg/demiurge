import Foundation
import simd

/// Decides what is worth recording, from how the phone moves. No ARKit in here, so it can be tested on a Mac.
///
/// The camera's shutter is open for about 1/60 s indoors. Turning the phone at 20 degrees a second, which is
/// ordinary scanning, smears a photo by 8 pixels in that time. So a photo isn't taken at a fixed moment: out of
/// each third of a second the calmest frame is kept.
struct ScanPace {
    /// Pixels by which the picture moves while the shutter is open.
    static func blur(from a: simd_float4x4, to b: simd_float4x4, seconds dt: Double,
                     focal: Float, exposure: Double, distance: Float) -> Float {
        guard dt > 0, dt < 0.2 else { return .infinity }
        let turn = angle(a, b)
        let slide = simd_distance(position(a), position(b)) / max(distance, 0.3)
        return (turn + slide) * focal * Float(exposure / dt)
    }

    static func position(_ m: simd_float4x4) -> SIMD3<Float> { SIMD3(m.columns.3.x, m.columns.3.y, m.columns.3.z) }

    /// The angle between two poses, in radians. From the sine for small angles, where the cosine has no digits left.
    static func angle(_ a: simd_float4x4, _ b: simd_float4x4) -> Float {
        func r(_ m: simd_float4x4) -> simd_float3x3 {
            func c(_ v: SIMD4<Float>) -> SIMD3<Float> { SIMD3(v.x, v.y, v.z) }
            return simd_float3x3(c(m.columns.0), c(m.columns.1), c(m.columns.2))
        }
        let d = r(a).transpose * r(b)
        let s = SIMD3(d.columns.1.z - d.columns.2.y, d.columns.2.x - d.columns.0.z, d.columns.0.y - d.columns.1.x) / 2
        let c = (d.columns.0.x + d.columns.1.y + d.columns.2.z - 1) / 2
        return atan2(simd_length(s), c)
    }
}

/// Keeps the calmest frame of each stretch of time.
struct CalmestFrame<Frame> {
    var every: Double
    private var opened: Double?
    private var best: (frame: Frame, blur: Float)?

    init(every: Double) { self.every = every }

    /// Offers a frame. When a stretch is over, returns its calmest one.
    mutating func offer(_ frame: Frame, blur: Float, at time: Double) -> (frame: Frame, blur: Float)? {
        var out: (frame: Frame, blur: Float)?
        if let start = opened, time - start >= every - 0.004 {
            out = best
            best = nil
            // Keep the beat, so that three a second stay three a second. After a gap, start anew.
            opened = time - start < 2 * every ? start + every : time
        } else if opened == nil {
            opened = time
        }
        if blur.isFinite, best == nil || blur < best!.blur { best = (frame, blur) }
        return out
    }

    /// The best frame of a stretch that never ended.
    mutating func flush() -> (frame: Frame, blur: Float)? {
        defer { best = nil; opened = nil }
        return best
    }
}

/// When the next depth frame is due: at most ten a second, and only if the phone has moved a little.
struct DepthPace {
    var every: Double = 0.1
    var metres: Float = 0.01
    var radians: Float = 1 * .pi / 180
    /// Standing still: one a second is enough.
    var idle: Double = 1
    private var last: (pose: simd_float4x4, time: Double)?

    mutating func due(_ pose: simd_float4x4, at time: Double) -> Bool {
        guard let last else { self.last = (pose, time); return true }
        let dt = time - last.time
        guard dt >= every - 0.004 else { return false }
        let moved = simd_distance(ScanPace.position(last.pose), ScanPace.position(pose)) > metres
            || ScanPace.angle(last.pose, pose) > radians
        guard moved || dt >= idle else { return false }
        self.last = (pose, time)
        return true
    }
}

/// How bright the photos should be. One stop brighter helps in a dark room, where the camera can't reach its target
/// and doubts more of its depth. In a lit room it only turns white walls and sheets into blank paper:
/// measured in one, every tenth photo lost more than a quarter of its dots that way.
struct LightChoice {
    private(set) var stops: Float = 0
    private var mean: Float = 0
    private var heard = 0

    /// `offset`: how far the camera is from its own target, in stops. Returns a new choice, when there is one.
    mutating func hear(offset: Float) -> Float? {
        mean += (offset - mean) * (heard < 60 ? 1 / Float(heard + 1) : 1 / 60)
        heard += 1
        guard heard >= 60 else { return nil }
        // The target moves along with the choice, so a dark room reads one stop lower once `stops` is 1.
        let dark = mean + stops < -0.7, lit = mean + stops > -0.2
        guard stops == 0 ? dark : lit else { return nil }
        stops = stops == 0 ? 1 : 0
        heard = 0
        mean = 0
        return stops
    }
}

/// Whether the camera sees anything that the phone can hold on to. In front of bare wall it loses its place without
/// noticing: measured in one room, three times in nine minutes, by up to 13 cm, and each time it called its tracking normal.
enum BareView {
    /// How many of the 48 fields of a picture (8 across, 6 down) hold a corner of something. An edge alone doesn't
    /// count, because the picture can slide along it. `luma`: brightness, one byte per dot.
    static func fields(luma: UnsafePointer<UInt8>, rowBytes: Int, width: Int, height: Int) -> Int {
        let step = max(1, width / 480), cell = 12, across = 40, down = 30
        guard width >= across * cell * step, height >= down * cell * step else { return 48 }
        var found = [Bool](repeating: false, count: 48)
        for cy in 0..<down {
            for cx in 0..<across where !found[cy / 5 * 8 + cx / 5] {
                var xx: Float = 0, yy: Float = 0, xy: Float = 0
                for y in max(1, cy * cell)..<min(down * cell - 1, (cy + 1) * cell) {
                    let row = luma + y * step * rowBytes, up = row - step * rowBytes, low = row + step * rowBytes
                    for x in max(1, cx * cell)..<min(across * cell - 1, (cx + 1) * cell) {
                        let i = x * step
                        let gx = (Float(row[i + step]) - Float(row[i - step])) / 2, gy = (Float(low[i]) - Float(up[i])) / 2
                        xx += gx * gx
                        yy += gy * gy
                        xy += gx * gy
                    }
                }
                let n = Float(cell * cell), half = (xx - yy) / 2
                let weaker = ((xx + yy) / 2 - (half * half + xy * xy).squareRoot()) / n
                found[cy / 5 * 8 + cx / 5] = weaker > 2
            }
        }
        return found.count { $0 }
    }

    /// In the same room: with so few, all three times were warned of, and a twentieth of the scan in all.
    static let few = 6
}

/// What to tell the person who scans. The most useful word at the moment, or nothing.
struct ScanCoach {
    enum Word: String { case bare = "Only bare wall: keep an edge or a thing in view", slower = "Slower: a full turn takes 20 seconds", closer = "Go closer, under 2.5 m", back = "Step back a little" }

    /// Pixels of blur in the calmest photo that are too many: turning about 20 degrees a second. In six public
    /// recordings by trained people the calmest one would have heard "slower" a tenth of the time, the four
    /// fast ones more than eight tenths. The calmest one also gave the best sizes.
    static let tooBlurred: Float = 8

    private var blurred = 0
    private var far = 0, near = 0, bare = 0
    private var first: simd_float4x4?
    private var began = 0.0
    /// Whether the scan has come back to where it began. That closes the loop, and takes the drift out.
    private(set) var loopClosed = false
    /// Whether it is long enough for that to matter.
    private(set) var loopMatters = false

    /// Once per photo: the blur of the calmest frame, how far away the middle of the picture is, and how many
    /// fields of it hold some detail, see `BareView`.
    mutating func hear(blur: Float, distance: Float, fields: Int = 48, pose: simd_float4x4, at time: Double) -> Word? {
        bare = fields <= BareView.few ? bare + 1 : 0
        blurred = blur > Self.tooBlurred ? min(blurred + 1, 6) : max(blurred - 1, 0)
        far = distance > 3 ? min(far + 1, 12) : 0
        near = distance > 0 && distance < 0.3 ? min(near + 1, 12) : 0
        if let first {
            loopMatters = time - began > 25
            // A second look at the start counts only after having been somewhere else.
            let back = simd_distance(ScanPace.position(first), ScanPace.position(pose)) < 0.8 && ScanPace.angle(first, pose) < 35 * .pi / 180
            if loopMatters { loopClosed = back || loopClosed && time - closedAt < 20 }
            if back { closedAt = time }
        } else {
            first = pose
            began = time
        }
        if bare >= 2 { return .bare }
        if blurred >= 3 { return .slower }
        if near >= 4 { return .back }
        if far >= 9 { return .closer }
        return nil
    }
    private var closedAt = -Double.infinity
}
