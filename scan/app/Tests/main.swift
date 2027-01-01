// Runs on a Mac, without a phone: test.sh compiles it together with ScanPace.swift and HomeRecorder.swift.
// It writes a small .scan file for test_scan.py, and checks which moments the app would pick.
import Foundation
import simd

func pose(_ x: Float, _ y: Float, _ z: Float, turn: Float) -> simd_float4x4 {
    var m = simd_float4x4(simd_quatf(angle: turn, axis: [0, 1, 0]))
    m.columns.3 = [x, y, z, 1]
    return m
}
func check(_ ok: Bool, _ what: String) {
    print(ok ? "  ok   \(what)" : "  FAIL \(what)")
    if !ok { exit(1) }
}

// Blur: 20 degrees a second, 1/60 s, a lens of 1450 pixels: 8.4 pixels.
let a = pose(0, 0, 0, turn: 0), b = pose(0, 0, 0, turn: 20 * .pi / 180 / 60)
let px = ScanPace.blur(from: a, to: b, seconds: 1.0 / 60, focal: 1450, exposure: 1.0 / 60, distance: 1.5)
check(abs(px - 8.44) < 0.05, "turning 20 degrees a second blurs by \(px) pixels")
check(ScanPace.angle(a, a) == 0, "no turn is no blur")

// The calmest frame of each third of a second, and three a second.
var calm = CalmestFrame<Int>(every: 1.0 / 3)
var picked: [(Int, Float)] = []
for i in 0..<600 {
    let blur = 5 + 4 * sin(Float(i) * 0.9)
    if let p = calm.offer(i, blur: blur, at: Double(i) / 60) { picked.append((p.frame, p.blur)) }
}
if let p = calm.flush() { picked.append((p.frame, p.blur)) }
check(picked.count == 30, "\(picked.count) photos in 10 seconds")
check(picked.allSatisfy { $0.1 < 1.5 }, "each is the calmest of its stretch, at most \(picked.map(\.1).max()!) px where the average is 5")
check(zip(picked, picked.dropFirst()).allSatisfy { $0.0.0 < $0.1.0 }, "in order, none twice")

// Depth: ten a second while moving, one a second while standing still.
var pace = DepthPace()
let moving = (0..<600).filter { pace.due(pose(Float($0) * 0.005, 0, 0, turn: 0), at: Double($0) / 60) }.count
pace = DepthPace()
let still = (0..<600).filter { pace.due(a, at: Double($0) / 60) }.count
check((98...101).contains(moving), "\(moving) depth pictures in 10 moving seconds")
check((10...11).contains(still), "\(still) in 10 seconds of standing still")

// Brightness: lit rooms stay as they are, dark ones get one stop more, and it doesn't flicker.
var light = LightChoice()
check((0..<600).allSatisfy { _ in light.hear(offset: 0.1) == nil } && light.stops == 0, "a lit room gets no extra light")
var changes = (0..<600).compactMap { _ in light.hear(offset: -1.6 - light.stops) }
check(changes == [1], "a dark room gets one stop more, once")
changes = (0..<600).compactMap { _ in light.hear(offset: -0.4 - light.stops) }
check(changes.isEmpty, "a room in between changes nothing")
changes = (0..<600).compactMap { _ in light.hear(offset: 0 - light.stops * 0.1) }
check(changes == [0], "back in the light: back to normal")

// The coach.
var coach = ScanCoach()
var words: [ScanCoach.Word?] = []
for i in 0..<9 { words.append(coach.hear(blur: 10, distance: 1.5, pose: a, at: Double(i) / 3)) }
check(words[0] == nil && words.last! == .slower, "one blurred photo is nothing, several say: slower")
for i in 9..<20 { words.append(coach.hear(blur: 6, distance: 1.5, pose: a, at: Double(i) / 3)) }
check(words.last! == nil, "calm again: silent again")
check(!coach.loopMatters, "no word about the loop in the first seconds")
_ = coach.hear(blur: 0.5, distance: 1.5, pose: pose(3, 0, 0, turn: 1), at: 60)
check(coach.loopMatters && !coach.loopClosed, "far from the start: end where you began")
_ = coach.hear(blur: 0.5, distance: 1.5, pose: pose(0.2, 0, 0.1, turn: 0.1), at: 90)
check(coach.loopClosed, "back at the start")

// Bare wall. Pictures of 1920 x 1440: a soft shade, one long edge (14 dots wide, a lens is never sharper), and a wall with something on it.
func fields(_ paint: (Int, Int) -> Int) -> Int {
    let p = (0..<1440 * 1920).map { UInt8(clamping: paint($0 % 1920, $0 / 1920)) }
    return p.withUnsafeBufferPointer { BareView.fields(luma: $0.baseAddress!, rowBytes: 1920, width: 1920, height: 1440) }
}
let shade = fields { x, y in 180 - x / 40 - y / 60 }, edge = fields { x, y in 120 + min(70, max(0, (10 * y - 5000 - x) / 2)) }
let things = fields { x, y in x > 960 && (x / 100 + y / 100) % 2 == 0 ? 60 : 180 }
check(shade == 0 && edge <= BareView.few, "a bare wall and one long edge give nothing to hold on to: \(shade) and \(edge) fields of 48")
check(things >= 20, "a wall with things on half of it does: \(things)")
coach = ScanCoach()
check(coach.hear(blur: 1, distance: 1.5, fields: 0, pose: a, at: 0) == nil && coach.hear(blur: 1, distance: 1.5, fields: 2, pose: a, at: 0.33) == .bare, "the second bare picture in a row: keep an edge in view")
check(coach.hear(blur: 1, distance: 1.5, fields: 20, pose: a, at: 0.67) == nil, "and silent as soon as there is one")

// What is recorded well enough, and what needs another pass. A wall, seen by a made-up sensor of 256 x 192 dots, like the real one.
func wall(_ map: CoverageMap, at metres: Float, times: Int, blur: Float = 2, speed: Float = 0, sure: UInt8 = 2, from p: simd_float4x4 = pose(0, 0, 0, turn: 0)) {
    let d = [Float](repeating: metres, count: 256 * 192), t = [UInt8](repeating: sure, count: 256 * 192)
    for i in 0..<times {
        let look = CoverageMap.Look(pose: p, lens: [212, 212, 128, 96], width: 256, height: 192, speed: speed, photo: i % 3 == 0 ? (blur, 1450) : nil)
        d.withUnsafeBufferPointer { d in t.withUnsafeBufferPointer { map.add(depth: d, trust: $0, look: look) } }
    }
}
func middle(_ map: CoverageMap, _ z: Float) -> CoverageMap.Spot { map.spot(at: [0.02, 0.02, z]) ?? .init() }
var map = CoverageMap()
wall(map, at: 1.51, times: 1)
check(CoverageMap.need(middle(map, -1.51)) != .nothing, "one look isn't enough")
wall(map, at: 1.51, times: 11)
check(CoverageMap.need(middle(map, -1.51)) == .nothing, "twelve calm looks from 1.5 m are")
check(map.summary().places.isEmpty, "and then nothing is left to do there")
map = CoverageMap()
wall(map, at: 1.51, times: 30, blur: 25)
check(CoverageMap.need(middle(map, -1.51)) == .calmer, "thirty smeared ones aren't: once more, slowly")
map = CoverageMap()
wall(map, at: 3.31, times: 60)
check(CoverageMap.need(middle(map, -3.31)) == .closer, "from 3.3 m: go closer")
check(map.summary().places.first?.need == .closer, "and it is on the list of places")
map = CoverageMap()
wall(map, at: 1.51, times: 30, sure: 0)
check(CoverageMap.need(middle(map, -1.51)) == .nothing, "where the sensor never gets sure, the app stops asking")

// Somebody walked through the picture, and is gone.
map = CoverageMap()
wall(map, at: 1.01, times: 2)
let behind = [Float](repeating: 2.5, count: 256 * 192), sure = [UInt8](repeating: 2, count: 256 * 192)
let straight = CoverageMap.Look(pose: pose(0, 0, 0, turn: 0), lens: [212, 212, 128, 96], width: 256, height: 192, speed: 0)
for _ in 0..<12 { behind.withUnsafeBufferPointer { d in sure.withUnsafeBufferPointer { map.add(depth: d, trust: $0, look: straight); map.clearAir(depth: d, trust: $0, look: straight) } } }
check(map.spot(at: [0.02, 0.02, -1.01])?.known != true, "what later pictures look through is forgotten")

// The arrow: to a place behind the back, and not for ever.
map = CoverageMap()
let open = [CoverageMap.Place(at: [0, 0, 2], spots: 100, need: .more)], turned = pose(0, 0, 0, turn: .pi)
check(map.next(open, from: pose(0, 0, 0, turn: 0))?.at == [0, 0, 2], "a place behind the back gets an arrow")
check((0..<8).allSatisfy { _ in map.next(open, from: turned) == nil }, "none while it is on the screen")
wall(map, at: 2.01, times: 2, blur: 25, from: turned)
check(map.summary().places.isEmpty, "after eight seconds of trying, the app gives up on it")

// The window that the graphics chip sees wraps around. Walking 13 m must bring back the right spots.
map = CoverageMap()
wall(map, at: 1.51, times: 12)
var chip: [SIMD3<Int32>: Int] = [:]
func upload(_ x: Float) { map.upload(around: [x, 0, 0]) { slot, bytes in chip[slot] = bytes.reduce(0) { $0 + Int($1) } } }
upload(0)
let full = chip.filter { $0.value > 0 }
upload(13)
check(!full.isEmpty && chip.allSatisfy { $0.value == 0 }, "13 m further the window is empty")
upload(0)
check(chip.filter { $0.value > 0 } == full, "and back again it shows the same")

// A file that load.py must read. Twice: once complete, once cut off.
let folder = URL(fileURLWithPath: CommandLine.arguments[1])
let rec = HomeRecorder()
rec.start(in: folder, name: "made-up", device: "test")
let w = 4, h = 3
let jpeg = try! Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[2]))
for i in 0..<3 {
    let depth = (0..<w * h).map { Float($0) * 0.1 + 0.5 + Float(i) }, trust = [UInt8](repeating: 2, count: w * h)
    let p = pose(1, 2, 3 + Float(i), turn: 0)
    let shot = HomeRecorder.Shot(time: Double(i) / 10, pose: [p.columns.0, p.columns.1, p.columns.2, p.columns.3].flatMap { [$0.x, $0.y, $0.z, $0.w] },
                                 lens: [5, 5, 2, 1.5], width: w, height: h, exposure_s: 1.0 / 60, exposure_offset: -1, depth_kind: "raw")
    depth.withUnsafeBufferPointer { d in trust.withUnsafeBufferPointer { rec.add(depth: d, trust: $0, shot: shot) } }
    if i == 1 {
        var s = shot
        s.blur_px = 1.25
        rec.add(photo: jpeg, shot: s)
    }
}
let url = rec.finish()!
check(url.lastPathComponent == "made-up.scan" && rec.depths == 3 && rec.photos == 1, "wrote \(url.lastPathComponent), \(rec.bytes) bytes")
let all = try! Data(contentsOf: url)
check(all.count == Int(rec.bytes), "its size is what the app says")
try! all.prefix(all.count * 2 / 3).write(to: folder.appendingPathComponent("cut.scan"))
