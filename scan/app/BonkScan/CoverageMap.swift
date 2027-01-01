import Foundation
import simd

/// Remembers, for every 5 cm of surface, how well it has been recorded so far. No ARKit in here, so it can be
/// tested on a Mac with a real recording (`Tests/replay.swift`).
///
/// "Done" means what the Mac needs for a good copy (`scan/fuse.py`, `scan/texture.py`): enough sure depth readings,
/// from near by, with the phone held calmly, and two photos in which the spot is sharp.
///
/// Not thread-safe: only touched on the capture queue.
final class CoverageMap {
    /// One picture's place and lens. `lens` is fx, fy, cx, cy in pixels of the depth picture.
    struct Look {
        var pose: simd_float4x4  // camera to world, ARKit's way: looking along -z, y up
        var lens: SIMD4<Float>
        var width: Int
        var height: Int
        /// How fast the picture turns, in radians a second, walking included.
        var speed: Float
        /// Pixels by which the full photo is smeared, if there is a photo of this moment. And its lens.
        var photo: (blur: Float, focal: Float)?
    }

    struct Spot {
        /// Sure readings, each counted by how near, how square-on and how calm it was.
        var looks: Float = 0
        /// The two best photos: how many millimetres of the surface one smeared dot covers.
        var smear = SIMD2<Float>(repeating: 99)
        /// From how near it was seen.
        var near: Float = 99
        /// Calm looks from near by at which the sensor still wasn't sure: black cloth, glass, mirrors.
        var tries: UInt8 = 0
        /// Times that the sensor was sure to see something here, from any distance.
        var seen: UInt8 = 0
        /// Times that something further away was seen through it.
        var through: UInt8 = 0
        var stamp: UInt16 = 0
        var known = false
    }

    /// `look`: nobody has looked there at all.
    enum Need { case nothing, closer, calmer, more, look }

    static let cell: Float = 0.05
    static let side = 16  // spots along one edge of a brick
    /// The Mac uses nothing further away.
    static let reach: Float = 3.5
    /// Further away, a surface isn't even remembered as something to do.
    static let horizon: Float = 4.5
    static let enoughLooks: Float = 4
    /// Millimetres of surface under one smeared dot: sharp enough, and useless.
    static let sharp: Float = 6, useless: Float = 16
    /// After so many calm tries from near by, the sensor won't get any surer.
    static let enoughTries: UInt8 = 15
    static let doneAt: Float = 0.7

    final class Brick {
        var spots = [Spot](repeating: Spot(), count: side * side * side)
        var changed = true
    }

    private(set) var bricks: [SIMD3<Int32>: Brick] = [:]
    private var stamp: UInt16 = 0
    /// Cells of 10 cm that the sensor has looked through: surely empty.
    private var air: Set<SIMD3<Int32>> = []
    static let airCell: Float = 0.1
    /// Places that stayed open although somebody pointed the phone at them for a while. They aren't asked for again.
    private var given: [SIMD3<Float>] = []
    private var asked: (at: SIMD3<Float>, seconds: Int)?

    func clear() { bricks = [:]; stamp = 0; air = []; given = []; asked = nil }

    /// 0: nothing useful yet. 1: as good as it needs to be.
    static func quality(_ s: Spot) -> Float {
        if s.tries >= enoughTries { return 1 }
        let depth = min(1, s.looks / enoughLooks)
        let photo = min(1, max(0, (useless - s.smear.y) / (useless - sharp)))
        // From across the room the sensor's dots are 1.5 cm apart and its noise grows, however often it looks.
        let close = 1 - 0.5 * min(1, max(0, (s.near - 2.4) / 0.6))
        // Depth alone is worth something: the shape is there, only the picture of it is missing.
        return depth * close * (0.35 + 0.65 * photo)
    }

    static func need(_ s: Spot) -> Need {
        if quality(s) >= doneAt { return .nothing }
        if s.near > 2.6 { return .closer }
        return s.smear.y > (sharp + useless) / 2 && s.looks > 1 ? .calmer : .more
    }

    private static func key(_ p: SIMD3<Float>) -> SIMD3<Int32> {
        let q = (p / cell).rounded(.down)
        return SIMD3(Int32(q.x), Int32(q.y), Int32(q.z))
    }
    private static func split(_ k: SIMD3<Int32>) -> (brick: SIMD3<Int32>, at: Int) {
        let b = SIMD3(k.x >> 4, k.y >> 4, k.z >> 4), r = k &- b &* 16
        return (b, Int(r.x) + 16 * (Int(r.y) + 16 * Int(r.z)))
    }

    /// Adds a depth picture, in metres, with the sensor's own trust (0 to 2).
    func add(depth: UnsafeBufferPointer<Float>, trust: UnsafeBufferPointer<UInt8>, look: Look) {
        let w = look.width, h = look.height
        guard depth.count == w * h, trust.count == w * h else { return }
        stamp = stamp == .max ? 1 : stamp + 1
        let m = look.pose, k = look.lens, calm = 1 / (1 + pow(look.speed / 0.33, 2))
        var lastKey = SIMD3<Int32>(repeating: .max), brick: Brick?
        for v in stride(from: 3, to: h - 3, by: 2) {
            for u in stride(from: 3, to: w - 3, by: 2) {
                let i = v * w + u, d = depth[i]
                guard d > 0.2, d < Self.horizon else { continue }
                // Along edges a reading is a mix of near and far, and lies in the air between them.
                let l = depth[i - 2], r = depth[i + 2], a = depth[i - 2 * w], b = depth[i + 2 * w]
                let jump = max(max(l, r), max(a, b)) - min(min(l, r), min(a, b))
                guard l > 0, r > 0, a > 0, b > 0, jump < 0.05 + 0.1 * d else { continue }
                let gx = (r - l) / 4 * k.x / d, gy = (b - a) / 4 * k.y / d
                let slant = 1 / (1 + gx * gx + gy * gy).squareRoot()
                let ray = SIMD4((Float(u) + 0.5 - k.z) / k.x * d, -(Float(v) + 0.5 - k.w) / k.y * d, -d, 1)
                let p = m * ray, (key, at) = Self.split(Self.key(SIMD3(p.x, p.y, p.z)))
                if key != lastKey {
                    lastKey = key
                    brick = bricks[key]
                    if brick == nil { brick = Brick(); bricks[key] = brick }
                    brick!.changed = true
                }
                brick!.spots.withUnsafeMutableBufferPointer { spots in
                    guard spots[at].stamp != stamp else { return }
                    spots[at].stamp = stamp
                    spots[at].known = true
                    if trust[i] >= 2, spots[at].seen < 255 { spots[at].seen += 1 }
                    spots[at].through = 0
                    if trust[i] >= 2, d < Self.reach {
                        spots[at].looks += calm * slant * min(1.5, pow(1.5 / d, 2))
                        spots[at].near = min(spots[at].near, d)
                        if let photo = look.photo {
                            let mm = 1000 * d / photo.focal * max(1, photo.blur) / max(slant, 0.2)
                            if mm < spots[at].smear.x {
                                spots[at].smear = SIMD2(mm, spots[at].smear.x)
                            } else if mm < spots[at].smear.y {
                                spots[at].smear.y = mm
                            }
                        }
                    } else if trust[i] < 2, d < 2, calm > 0.5, spots[at].tries < 255 {
                        spots[at].tries += 1
                    }
                }
            }
        }
    }

    /// Forgets spots that turned out to be nothing: later pictures look straight through them.
    func clearAir(depth: UnsafeBufferPointer<Float>, trust: UnsafeBufferPointer<UInt8>, look: Look) {
        let w = look.width, h = look.height, back = look.pose.inverse, k = look.lens
        let eye = SIMD3(look.pose.columns.3.x, look.pose.columns.3.y, look.pose.columns.3.z)
        for (key, brick) in bricks {
            let middle = (SIMD3<Float>(key) + 0.5) * 16 * Self.cell
            guard simd_distance(middle, eye) < Self.horizon + 0.7 else { continue }
            let c = back * SIMD4(middle, 1)
            guard c.z < 0.7 else { continue }
            var touched = false
            brick.spots.withUnsafeMutableBufferPointer { spots in
                for at in 0..<spots.count where spots[at].known && spots[at].stamp != stamp {
                    let r = SIMD3<Float>(Float(at & 15), Float((at >> 4) & 15), Float(at >> 8)) + 0.5
                    let q = back * SIMD4((SIMD3<Float>(key) * 16 + r) * Self.cell, 1), d = -q.z
                    guard d > 0.3, d < Self.horizon else { continue }
                    let u = Int(q.x / d * k.x + k.z), v = Int(-q.y / d * k.y + k.w)
                    guard u >= 3, v >= 3, u < w - 3, v < h - 3 else { continue }
                    let i = v * w + u
                    guard trust[i] >= 2, depth[i] > d + 0.12 + 0.03 * d,
                          depth[i - 2] > d + 0.1, depth[i + 2] > d + 0.1,
                          depth[i - 2 * w] > d + 0.1, depth[i + 2 * w] > d + 0.1 else { continue }
                    spots[at].through += 1
                    // What was surely there needs more evidence to go: somebody may have moved it, or the edge is near.
                    if Float(spots[at].through) > 3 + min(spots[at].looks, 20) {
                        spots[at] = Spot()
                        touched = true
                    }
                }
            }
            if touched { brick.changed = true }
        }
    }

    /// Notes where the air is, out to 3 m.
    func seeAir(depth: UnsafeBufferPointer<Float>, trust: UnsafeBufferPointer<UInt8>, look: Look) {
        let w = look.width, h = look.height, back = look.pose.inverse, k = look.lens, reach: Float = 3, c = Self.airCell
        let eye = SIMD3(look.pose.columns.3.x, look.pose.columns.3.y, look.pose.columns.3.z)
        var lo = eye, hi = eye
        for (u, v) in [(Float(0), Float(0)), (Float(w), 0), (0, Float(h)), (Float(w), Float(h))] {
            let p = look.pose * SIMD4((u - k.z) / k.x * reach, -(v - k.w) / k.y * reach, -reach, 1)
            lo = simd_min(lo, SIMD3(p.x, p.y, p.z)); hi = simd_max(hi, SIMD3(p.x, p.y, p.z))
        }
        let a = (lo / c).rounded(.down), b = (hi / c).rounded(.down), here = (eye / c).rounded(.down)
        // Where the phone and its owner are, is air too.
        for x in Int32(-2)...2 { for y in Int32(-3)...2 { for z in Int32(-2)...2 {
            air.insert(SIMD3(Int32(here.x) + x, Int32(here.y) + y, Int32(here.z) + z))
        } } }
        for x in Int32(a.x)...Int32(b.x) {
            for y in Int32(a.y)...Int32(b.y) {
                for z in Int32(a.z)...Int32(b.z) {
                    let q = back * SIMD4((SIMD3(Float(x), Float(y), Float(z)) + 0.5) * c, 1), d = -q.z
                    guard d > 0.15, d < reach else { continue }
                    let u = Int(q.x / d * k.x + k.z), v = Int(-q.y / d * k.y + k.w)
                    guard u >= 0, v >= 0, u < w, v < h, trust[v * w + u] >= 1, depth[v * w + u] > d + 0.1 else { continue }
                    air.insert(SIMD3(x, y, z))
                }
            }
        }
    }

    /// Cells that border on air and that nobody has seen: no surface in or around them.
    private func unseen() -> [SIMD3<Float>] {
        var full: Set<SIMD3<Int32>> = []
        for (key, brick) in bricks {
            brick.spots.withUnsafeBufferPointer { spots in
                for at in 0..<spots.count where spots[at].known {
                    let k = key &* 16 &+ SIMD3(Int32(at & 15), Int32((at >> 4) & 15), Int32(at >> 8))
                    full.insert(SIMD3(k.x >> 1, k.y >> 1, k.z >> 1))
                }
            }
        }
        var out: Set<SIMD3<Int32>> = []
        for cell in air {
            for side in Self.around {
                let k = cell &+ side
                guard !air.contains(k), !full.contains(k), !out.contains(k) else { continue }
                var bare = true
                search: for x in Int32(-1)...1 { for y in Int32(-1)...1 { for z in Int32(-1)...1 where full.contains(k &+ SIMD3(x, y, z)) {
                    bare = false
                    break search
                } } }
                // An unseen bit of air in the middle of the room hides nothing. It matters beside a surface.
                if bare, Self.around.contains(where: { full.contains(k &+ $0 &* 2) || full.contains(k &+ $0 &* 3) }) { out.insert(k) }
            }
        }
        return out.map { (SIMD3<Float>($0) + 0.5) * Self.airCell }
    }

    // MARK: What is left to do

    struct Place: Sendable {
        var at: SIMD3<Float>
        var spots: Int
        var need: Need
    }
    struct Summary: Sendable {
        /// Share of everything seen so far that is done, 0 to 1.
        var done: Float = 0
        var squareMetres: Float = 0
        /// Places that still need a visit, the largest first.
        var places: [Place] = []
    }

    func spot(at p: SIMD3<Float>) -> Spot? { spot(Self.key(p)) }
    private func spot(_ k: SIMD3<Int32>) -> Spot? {
        let (key, at) = Self.split(k)
        return bricks[key]?.spots[at]
    }
    private static let around: [SIMD3<Int32>] = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]

    /// Where open spots are closest together is a place to go to, then the same again without the ones around it.
    /// Less than `least` open spots (40 are two hands) is not worth a walk.
    func summary(least: Int = 40, most: Int = 12) -> Summary {
        struct Bin { var n = 0; var sum = SIMD3<Float>.zero; var closer = 0, calmer = 0 }
        var bins: [SIMD3<Int32>: Bin] = [:], known = 0, done = 0
        for (key, brick) in bricks {
            brick.spots.withUnsafeBufferPointer { spots in
                for at in 0..<spots.count where spots[at].known {
                    // What the sensor was never sure of may be a reflection, or the garden behind a window.
                    guard spots[at].seen >= 3 || spots[at].tries >= Self.enoughTries else { continue }
                    let need = Self.need(spots[at])
                    if need == .nothing { known += 1; done += 1; continue }
                    // A wall fills one layer of spots. What sticks out of it to either side is the sensor's noise.
                    let k = key &* 16 &+ SIMD3(Int32(at & 15), Int32((at >> 4) & 15), Int32(at >> 8))
                    if Self.around.contains(where: { spot(k &+ $0).map { $0.known && Self.need($0) == .nothing } ?? false }) { continue }
                    known += 1
                    let p = (SIMD3<Float>(k) + 0.5) * Self.cell, q = (p / 0.25).rounded(.down)
                    var b = bins[SIMD3(Int32(q.x), Int32(q.y), Int32(q.z))] ?? Bin()
                    b.n += 1
                    b.sum += p
                    if need == .closer { b.closer += 1 }
                    if need == .calmer { b.calmer += 1 }
                    bins[SIMD3(Int32(q.x), Int32(q.y), Int32(q.z))] = b
                }
            }
        }
        var places = Self.gather(bins.values.map { (at: $0.sum / Float($0.n), n: $0.n, closer: $0.closer, calmer: $0.calmer) }, least: least, most: most)
        var dark: [SIMD3<Int32>: Bin] = [:]
        for p in unseen() {
            let q = (p / 0.25).rounded(.down)
            var b = dark[SIMD3(Int32(q.x), Int32(q.y), Int32(q.z))] ?? Bin()
            b.n += 1
            b.sum += p
            dark[SIMD3(Int32(q.x), Int32(q.y), Int32(q.z))] = b
        }
        // One cell of air is as large as four spots.
        places += Self.gather(dark.values.map { (at: $0.sum / Float($0.n), n: 4 * $0.n, closer: 0, calmer: 0) }, least: 2 * least, most: most)
            .map { Place(at: $0.at, spots: $0.spots, need: .look) }
        places.removeAll { p in given.contains { simd_distance($0, p.at) < 0.6 } }
        places.sort { $0.spots > $1.spots }
        return Summary(done: known > 0 ? Float(done) / Float(known) : 0,
                       squareMetres: Float(known) * Self.cell * Self.cell, places: places)
    }

    /// Once a second: the place to go to next, the nearest large one. Nothing while one of them is on the screen anyway.
    func next(_ places: [Place], from pose: simd_float4x4) -> Place? {
        let eye = SIMD3(pose.columns.3.x, pose.columns.3.y, pose.columns.3.z), way = -SIMD3(pose.columns.2.x, pose.columns.2.y, pose.columns.2.z)
        func away(_ p: Place) -> Float { simd_distance(p.at, eye) }
        func ahead(_ p: Place) -> Bool { simd_dot(simd_normalize(p.at - eye), way) > cos(20 * .pi / 180) && away(p) < 3 }
        if let here = places.filter(ahead).min(by: { away($0) < away($1) }) {
            // Somebody is on it. If it stays open all the same, then the sensor can't do it, and it isn't asked for again.
            if let a = asked, simd_distance(a.at, here.at) < 0.6 {
                asked = (here.at, a.seconds + 1)
                if a.seconds + 1 >= 8 { given.append(here.at); asked = nil }
            } else {
                asked = (here.at, 1)
            }
            return nil
        }
        return places.min { away($0) / Float($0.spots).squareRoot() < away($1) / Float($1.spots).squareRoot() }
    }

    private static func gather(_ bins: [(at: SIMD3<Float>, n: Int, closer: Int, calmer: Int)], least: Int, most: Int) -> [Place] {
        var left = bins.sorted { $0.n > $1.n }, places: [Place] = []
        while let first = left.first, places.count < most {
            let near = left.filter { simd_distance($0.at, first.at) < 0.6 }
            left.removeAll { simd_distance($0.at, first.at) < 0.6 }
            let n = near.reduce(0) { $0 + $1.n }, closer = near.reduce(0) { $0 + $1.closer }, calmer = near.reduce(0) { $0 + $1.calmer }
            if n >= least { places.append(Place(at: first.at, spots: n, need: closer * 2 > n ? .closer : calmer * 2 > n ? .calmer : .more)) }
        }
        return places
    }

    /// What the surface in the middle of the picture needs, if most of it needs the same.
    func needInFront(depth: UnsafeBufferPointer<Float>, look: Look) -> Need {
        let w = look.width, h = look.height, k = look.lens
        var n = 0, closer = 0, calmer = 0
        for v in stride(from: h / 3, to: 2 * h / 3, by: 6) {
            for u in stride(from: w / 3, to: 2 * w / 3, by: 6) {
                let d = depth[v * w + u]
                guard d > 0.2, d < Self.horizon else { continue }
                let p = look.pose * SIMD4((Float(u) + 0.5 - k.z) / k.x * d, -(Float(v) + 0.5 - k.w) / k.y * d, -d, 1)
                let (key, at) = Self.split(Self.key(SIMD3(p.x, p.y, p.z)))
                n += 1
                guard let s = bricks[key]?.spots[at], s.known else { continue }
                switch Self.need(s) {
                case .closer: closer += 1
                case .calmer: calmer += 1
                default: break
                }
            }
        }
        guard n > 40 else { return .nothing }
        return closer * 2 > n ? .closer : calmer * 2 > n ? .calmer : .nothing
    }

    // MARK: For the graphics chip

    /// The window of space that the picture on the screen looks up, in bricks. It wraps around: a spot's address is its
    /// place modulo the window, so walking on never moves anything. Wider than twice the sensor's reach.
    static let window = SIMD3<Int32>(16, 6, 16)
    private var owner: [SIMD3<Int32>: SIMD3<Int32>] = [:]

    private static func slot(_ k: SIMD3<Int32>) -> SIMD3<Int32> {
        func wrap(_ a: Int32, _ n: Int32) -> Int32 { (a % n + n) % n }
        return SIMD3(wrap(k.x, window.x), wrap(k.y, window.y), wrap(k.z, window.z))
    }

    /// Hands over every brick near `eye` that changed or came into the window: where it goes, and its bytes
    /// (two for each spot: quality times weight, weight).
    func upload(around eye: SIMD3<Float>, put: (_ slot: SIMD3<Int32>, _ bytes: [UInt8]) -> Void) {
        let size = 16 * Self.cell, here = (eye / size).rounded(.down)
        let middle = SIMD3<Int32>(Int32(here.x), Int32(here.y), Int32(here.z)), half = Self.window / 2
        func inside(_ k: SIMD3<Int32>) -> Bool {
            let d = k &- middle
            return d.x >= -half.x && d.x < half.x && d.y >= -half.y && d.y < half.y && d.z >= -half.z && d.z < half.z
        }
        for (slot, key) in owner where !inside(key) || bricks[key] == nil {
            owner[slot] = nil
            put(slot, [UInt8](repeating: 0, count: 2 * 4096))
        }
        for (key, brick) in bricks where inside(key) {
            let slot = Self.slot(key)
            guard brick.changed || owner[slot] != key else { continue }
            owner[slot] = key
            brick.changed = false
            put(slot, Self.bytes(brick))
        }
    }

    static func bytes(_ brick: Brick) -> [UInt8] {
        var out = [UInt8](repeating: 0, count: 2 * 4096)
        brick.spots.withUnsafeBufferPointer { spots in
            for i in 0..<4096 where spots[i].known {
                // A stray reading beside a wall weighs little against the wall.
                let weight = min(1, max(0.06, max(spots[i].looks / enoughLooks, Float(spots[i].tries) / Float(enoughTries))))
                out[2 * i] = UInt8(255 * weight * quality(spots[i]))
                out[2 * i + 1] = UInt8(255 * weight)
            }
        }
        return out
    }
}
