// Runs on a Mac: plays a recording through CoverageMap.swift and Coverage.metal, and writes what the person who scanned
// would have seen. So the guidance can be judged, and changed, without walking around with a phone.
//
//   ./replay.sh RECORDING.scan OUT_FOLDER [EVERY]        one picture out of every EVERY photos (default 30)
//
// spots.bin gets the map at the end, seven f32 for each 5 cm: x, y, z, quality, looks, nearest, smear. To compare with a laser.
import AppKit
import Foundation
import Metal
import simd

struct Shot: Decodable {
    let time: Double, pose: [Float], lens: [Float], width: Int, height: Int
    var blur_px: Float?
}
let args = CommandLine.arguments, out = URL(fileURLWithPath: args[2]), every = args.count > 3 ? Int(args[3])! : 30
try! FileManager.default.createDirectory(at: out, withIntermediateDirectories: true)
let file = try! Data(contentsOf: URL(fileURLWithPath: args[1]), options: .mappedIfSafe)

// The chip, with the same program as on the phone.
let gpu = MTLCreateSystemDefaultDevice()!, queue = gpu.makeCommandQueue()!
let shader = URL(fileURLWithPath: #filePath).deletingLastPathComponent().appendingPathComponent("../BonkScan/Coverage.metal")
let library = try! gpu.makeLibrary(source: String(contentsOf: shader, encoding: .utf8), options: nil)
let painter = try! CoveragePainter(device: gpu, library: library)

func texture(_ format: MTLPixelFormat, _ w: Int, _ h: Int) -> MTLTexture {
    let d = MTLTextureDescriptor.texture2DDescriptor(pixelFormat: format, width: w, height: h, mipmapped: false)
    d.usage = [.shaderRead, .shaderWrite]
    d.storageMode = .shared
    return gpu.makeTexture(descriptor: d)!
}

/// The photo turned upright and cut to the shape of a phone's screen, and how to get from that screen to the photo.
func upright(_ jpeg: Data, _ w: Int, _ h: Int) -> MTLTexture {
    let image = NSBitmapImageRep(data: jpeg)!.cgImage!
    let c = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                      space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    // Held upright, the phone's camera lies on its side: its right is down.
    let tall = CGFloat(h), wide = tall * CGFloat(image.height) / CGFloat(image.width)
    c.translateBy(x: CGFloat(w) / 2, y: tall / 2)
    c.rotate(by: -.pi / 2)
    c.draw(image, in: CGRect(x: -tall / 2, y: -wide / 2, width: tall, height: wide))
    let t = texture(.rgba8Unorm_srgb, w, h)
    t.replace(region: MTLRegionMake2D(0, 0, w, h), mipmapLevel: 0, withBytes: c.data!, bytesPerRow: w * 4)
    return t
}
func save(_ t: MTLTexture, _ url: URL) {
    var raw = [UInt8](repeating: 0, count: t.width * t.height * 4)
    t.getBytes(&raw, bytesPerRow: t.width * 4, from: MTLRegionMake2D(0, 0, t.width, t.height), mipmapLevel: 0)
    let c = CGContext(data: &raw, width: t.width, height: t.height, bitsPerComponent: 8, bytesPerRow: t.width * 4,
                      space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
    try! NSBitmapImageRep(cgImage: c.makeImage()!).representation(using: .jpeg, properties: [.compressionFactor: 0.9])!.write(to: url)
}

let map = CoverageMap()
var at = 8, photos = 0, n = 0, lastPose: (simd_float4x4, Double)?, speed: Float = 0, t0: Double?
var depth: [Float] = [], trust: [UInt8] = [], look: CoverageMap.Look?, spent = 0.0, summaries = 0.0, slowest = 0.0, pictures = 0
let (W, H) = (660, 1434)  // half a phone screen
func number(_ i: Int) -> Int { Int(file.subdata(in: i..<i + 4).withUnsafeBytes { $0.loadUnaligned(as: UInt32.self) }) }
while at + 12 <= file.count {
    let kind = String(decoding: file[at..<at + 4], as: UTF8.self), a = number(at + 4), b = number(at + 8)
    guard at + 12 + a + b <= file.count else { break }
    let json = file.subdata(in: at + 12..<at + 12 + a), data = file.subdata(in: at + 12 + a..<at + 12 + a + b)
    at += 12 + a + b
    guard kind == "DPTH" || kind == "PHOT" else { continue }
    let s = try! JSONDecoder().decode(Shot.self, from: json)
    let pose = simd_float4x4(SIMD4(s.pose[0..<4]), SIMD4(s.pose[4..<8]), SIMD4(s.pose[8..<12]), SIMD4(s.pose[12..<16]))
    t0 = t0 ?? s.time
    if kind == "DPTH" {
        let raw = try! (data as NSData).decompressed(using: .zlib) as Data
        let count = s.width * s.height
        depth = raw.withUnsafeBytes { r in (0..<count).map { Float(r.loadUnaligned(fromByteOffset: 2 * $0, as: UInt16.self)) / 1000 } }
        trust = [UInt8](raw[(raw.startIndex + 2 * count)...])
        if let (p, t) = lastPose, s.time > t {
            speed = (ScanPace.angle(p, pose) + simd_distance(ScanPace.position(p), ScanPace.position(pose)) / 1.5) / Float(s.time - t)
        }
        if lastPose == nil || s.time > lastPose!.1 { lastPose = (pose, s.time) }
        look = CoverageMap.Look(pose: pose, lens: SIMD4(s.lens[0], s.lens[1], s.lens[2], s.lens[3]), width: s.width, height: s.height, speed: speed)
        let c = Date()
        depth.withUnsafeBufferPointer { d in trust.withUnsafeBufferPointer { map.add(depth: d, trust: $0, look: look!) } }
        spent += Date().timeIntervalSince(c)
        n += 1
        if n % 5 == 0 {
            let c = Date()
            depth.withUnsafeBufferPointer { d in trust.withUnsafeBufferPointer { map.clearAir(depth: d, trust: $0, look: look!); map.seeAir(depth: d, trust: $0, look: look!) } }
            summaries += Date().timeIntervalSince(c)
        }
        continue
    }
    // A photo comes right after the depth of the same moment.
    guard var l = look else { continue }
    photos += 1
    let show = photos % every == 1 || every == 1
    let before = show ? upright(data, W, H) : nil
    if show {
        painter.update(map, around: ScanPace.position(pose))
        let d = texture(.r32Float, s.width > 0 ? l.width : 0, l.height)
        d.replace(region: MTLRegionMake2D(0, 0, l.width, l.height), mipmapLevel: 0, withBytes: depth, bytesPerRow: l.width * 4)
        // Screen (x right, y down) to photo: its x runs down the screen, its y to the left.
        let share = Float(W) / (Float(H) * Float(s.height) / Float(s.width))
        let target = texture(.rgba8Unorm, W, H), commands = queue.makeCommandBuffer()!
        painter.draw(commands, picture: before!, depth: d, target: target.makeTextureView(pixelFormat: .rgba8Unorm)!,
                     look: .init(pose: l.pose, lens: l.lens, window: CoveragePainter.metres,
                                 turn: SIMD4(0, -share, 1, 0), shift: SIMD2(0, 0.5 + share / 2), dots: 1.5, strength: 1))
        commands.commit()
        commands.waitUntilCompleted()
        pictures += 1
        let c = Date(), sum = map.summary()
        slowest = max(slowest, Date().timeIntervalSince(c))
        let need = depth.withUnsafeBufferPointer { map.needInFront(depth: $0, look: l) }
        save(target, out.appendingPathComponent(String(format: "%03d.jpg", photos)))
        print(String(format: "%5.1f s  photo %3d  blur %4.1f px  done %3.0f %%  %5.1f m2  places %d  %@  here: %@", s.time - t0!, photos, s.blur_px ?? -1,
                     100 * sum.done, sum.squareMetres, sum.places.count, sum.places.prefix(4).map { "\($0.spots) \($0.need)" }.joined(separator: ", "), "\(need)"))
    }
    l.photo = (s.blur_px ?? 4, s.lens[0])
    depth.withUnsafeBufferPointer { d in trust.withUnsafeBufferPointer { map.add(depth: d, trust: $0, look: l) } }
}
print(String(format: "%d depth pictures, %.2f ms each; looking through the air %.1f ms, twice a second; the list of places up to %.1f ms",
             n, 1000 * spent / Double(n), 1000 * summaries / Double(n / 5), 1000 * slowest))
let end = map.summary()
print(String(format: "at the end: %.0f %% done of %.1f m2, %d places left", 100 * end.done, end.squareMetres, end.places.count))
for p in end.places { print(String(format: "  place %4d %@ %.2f %.2f %.2f", p.spots, "\(p.need)", p.at.x, p.at.y, p.at.z)) }
var spots: [Float] = []
for (key, brick) in map.bricks {
    for (at, s) in brick.spots.enumerated() where s.known {
        let p = (SIMD3<Float>(key) * 16 + SIMD3(Float(at & 15), Float((at >> 4) & 15), Float(at >> 8)) + 0.5) * CoverageMap.cell
        spots += [p.x, p.y, p.z, CoverageMap.quality(s), s.looks, s.near, s.smear.y]
    }
}
try! spots.withUnsafeBytes { Data($0) }.write(to: out.appendingPathComponent("spots.bin"))
