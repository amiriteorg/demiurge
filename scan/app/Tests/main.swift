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
