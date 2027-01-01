import Foundation
import simd

/// Records what the home copy is made of (`scan/scan.py`): the sensor's own depth, up to ten a second, and
/// the calmest photo out of each third of a second, each with its own place and lens.
///
/// It is a file of its own, `<name>.scan`, next to the `.bonkcap`. That one keeps ARKit's smoothed depth, five
/// a second, for the twin on the phone, and stays exactly as it was.
///
/// The file is a chain of records, written as they come. If the app is stopped in the middle, everything up to
/// there can still be read:
///
///     "DEMISCAN" | record | record | ...
///     record = kind, 4 letters | u32 length of the JSON | u32 length of the data | JSON | data    (little endian)
///
/// | kind | data |
/// |---|---|
/// | HEAD | none. Device, format, what the numbers mean |
/// | DPTH | raw DEFLATE of depth u16 in mm (0 = nothing measured), then trust u8 (0 to 2), row by row |
/// | PHOT | JPEG, as the sensor lies: landscape |
/// | DONE | none. How many of each |
///
/// Not thread-safe: only touched on the capture queue.
final class HomeRecorder {
    struct Head: Encodable {
        let format = "demiurge-scan/1"
        let device: String
        let world = "metres, y up, gravity along -y; camera looks along -z with y up (ARKit)"
        let started: String
    }

    /// Where a frame was taken, and how. `lens` is fx, fy, cx, cy in pixels of the data in the same record.
    struct Shot: Encodable {
        let time: Double
        let pose: [Float]  // camera to world, column by column
        let lens: [Float]
        let width: Int
        let height: Int
        let exposure_s: Double
        let exposure_offset: Float
        var iso: Float?
        /// Pixels that the full photo moved by while the shutter was open.
        var blur_px: Float?
        /// `raw` or `smoothed`.
        var depth_kind: String?
        var mapping: String?
    }

    private struct Done: Encodable { let depth: Int; let photos: Int }

    private var file: FileHandle?
    private(set) var url: URL?
    private(set) var depths = 0
    private(set) var photos = 0
    private(set) var bytes: UInt64 = 0
    /// Set when writing failed, for example because the phone is full.
    private(set) var failure: String?

    var isRecording: Bool { file != nil }

    /// Starts `<folder>/<name>.scan.part`.
    func start(in folder: URL, name: String, device: String) {
        cancel()
        failure = nil
        depths = 0; photos = 0; bytes = 0
        try? FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        let url = folder.appendingPathComponent("\(name).scan.part")
        guard FileManager.default.createFile(atPath: url.path, contents: nil), let file = try? FileHandle(forWritingTo: url) else {
            failure = "The scan file could not be made"
            return
        }
        self.url = url
        self.file = file
        write(Data("DEMISCAN".utf8))
        let now = ISO8601DateFormatter().string(from: Date())
        add("HEAD", Head(device: device, started: now), Data())
    }

    /// `depth` in metres, `trust` 0 to 2; both width x height.
    func add(depth: UnsafeBufferPointer<Float>, trust: UnsafeBufferPointer<UInt8>, shot: Shot) {
        let n = shot.width * shot.height
        guard isRecording, depth.count == n, trust.count == n else { return }
        var raw = Data(count: n * 3)
        raw.withUnsafeMutableBytes { b in
            guard let p = b.baseAddress else { return }
            let mm = p.assumingMemoryBound(to: UInt16.self)
            for i in 0..<n {
                let d = depth[i]
                mm[i] = d.isFinite && d > 0 ? UInt16(min(65535, (d * 1000).rounded())).littleEndian : 0
            }
            if let t = trust.baseAddress { (p + n * 2).copyMemory(from: t, byteCount: n) }
        }
        // NSData's .zlib is raw DEFLATE (RFC 1951), without a header.
        guard let packed = try? (raw as NSData).compressed(using: .zlib) as Data else { return }
        add("DPTH", shot, packed)
        depths += 1
    }

    func add(photo jpeg: Data, shot: Shot) {
        guard isRecording else { return }
        add("PHOT", shot, jpeg)
        photos += 1
    }

    /// Closes the file and gives it its name. Nothing if nothing was recorded.
    func finish() -> URL? {
        guard let url, depths > 0 else { cancel(); return nil }
        add("DONE", Done(depth: depths, photos: photos), Data())  // after a failure this does nothing
        try? file?.close()
        file = nil
        let final = url.deletingPathExtension()
        try? FileManager.default.removeItem(at: final)
        do { try FileManager.default.moveItem(at: url, to: final) } catch { return url }
        self.url = final
        return final
    }

    /// Drops the recording in progress.
    func cancel() {
        guard isRecording else { return }
        try? file?.close()
        file = nil
        if let url { try? FileManager.default.removeItem(at: url) }
        url = nil
    }

    private func add(_ kind: String, _ json: some Encodable, _ data: Data) {
        guard isRecording, let json = try? JSONEncoder().encode(json) else { return }
        var record = Data(kind.utf8)
        for n in [json.count, data.count] { withUnsafeBytes(of: UInt32(n).littleEndian) { record.append(contentsOf: $0) } }
        record.append(json)
        record.append(data)
        write(record)
    }

    private func write(_ data: Data) {
        do {
            try file?.write(contentsOf: data)
            bytes += UInt64(data.count)
        } catch {
            // What was written stays and can be read.
            failure = "Recording stopped: \(error.localizedDescription)"
            try? file?.close()
            file = nil
        }
    }
}
