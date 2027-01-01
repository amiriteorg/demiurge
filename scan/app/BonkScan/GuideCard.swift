import SwiftUI

/// What the scan screen shows about the recording, three times a second.
struct Coaching: Sendable {
    let word: String?
    let photos: Int
    let loopMatters: Bool
    let loopClosed: Bool
    let failure: String?
    /// How many places still need a visit, and the one to go to next if none is on the screen.
    let open: Int
    let next: CoverageMap.Place?
}

/// The card at the top of the scan screen: what to do now, what the colours mean, and how far the scan is.
struct GuideCard: View {
    let hint: String
    let guide: Bool
    let coaching: Coaching?
    var warnings: [(String, String)] = []
    var error: String?

    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            // Overlapping in a ZStack so the old and new hint cross-fade without a layout jump.
            ZStack(alignment: .leading) {
                Text(hint)
                    .font(.headline)
                    .lineLimit(2)
                    .minimumScaleFactor(0.85)
                    .id(hint)
                    .transition(.push(from: .bottom))
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .clipped()
            if guide {
                HStack(spacing: 14) {
                    key("Missing") { Stripes() }
                    key("Again, slowly") { RoundedRectangle(cornerRadius: 3).fill(Color.coverageWeak) }
                    key("Done") { RoundedRectangle(cornerRadius: 3).strokeBorder(.white.opacity(0.7), lineWidth: 1) }
                }
                .font(.caption)
            }
            if let c = coaching {
                HStack(spacing: 14) {
                    Label("\(c.photos)", systemImage: "camera").accessibilityLabel("\(c.photos) photos")
                    if c.photos > 30 {
                        Label(c.open == 0 ? "Nothing missed so far" : c.open == 1 ? "1 place left" : "\(c.open) places left",
                              systemImage: c.open == 0 ? "checkmark.circle.fill" : "mappin.and.ellipse")
                            .foregroundStyle(c.open == 0 ? .green : .white)
                    }
                    if c.loopMatters {
                        Label(c.loopClosed ? "Back at the start" : "End where you began",
                              systemImage: c.loopClosed ? "checkmark.circle.fill" : "arrow.triangle.capsulepath")
                            .foregroundStyle(c.loopClosed ? .green : .white)
                    }
                }
                .font(.caption.monospacedDigit())
                .lineLimit(1)
                .minimumScaleFactor(0.8)
            }
            ForEach(warnings, id: \.0) {
                Label($0.0, systemImage: $0.1)
                    .font(.caption)
                    .foregroundStyle(.orange)
            }
            if let error {
                Text(error).font(.caption).foregroundStyle(.red).lineLimit(3)
            }
        }
        .padding(.horizontal, 14)
        .padding(.vertical, 11)
        .frame(maxWidth: 520)
        .background(.ultraThinMaterial, in: RoundedRectangle(cornerRadius: 20, style: .continuous))
        .animation(.snappy(duration: 0.35), value: hint)
    }

    private func key(_ word: String, @ViewBuilder sample: () -> some View) -> some View {
        HStack(spacing: 5) {
            sample().frame(width: 22, height: 14)
            Text(word)
        }
    }
}

/// Points at the next place to go to, while none is on the screen. `angle` is clockwise from "up".
struct PlaceArrow: View {
    let angle: Double
    let metres: Float
    let need: CoverageMap.Need

    private var word: String {
        switch need {
        case .closer: "Go closer there"
        case .calmer: "Once more, slowly"
        case .look: "Not seen yet"
        default: "Look there again"
        }
    }

    var body: some View {
        HStack(spacing: 10) {
            Image(systemName: "arrow.up.circle.fill")
                .font(.system(size: 34))
                .foregroundStyle(.black, .white)
                .rotationEffect(.radians(angle))
            VStack(alignment: .leading, spacing: 0) {
                Text(word).font(.subheadline.weight(.semibold))
                Text(metres.formatted(.number.precision(.fractionLength(1))) + " m away").font(.caption).foregroundStyle(.secondary)
            }
        }
        .padding(.leading, 8)
        .padding(.trailing, 16)
        .padding(.vertical, 6)
        .background(.ultraThinMaterial, in: Capsule())
        .accessibilityElement(children: .combine)
    }
}

/// The amber of Coverage.metal.
extension Color {
    static let coverageWeak = Color(red: 1.0, green: 0.60, blue: 0.18)
}

/// A sample of what "missing" looks like in the camera picture.
struct Stripes: View {
    var body: some View {
        Canvas { context, size in
            context.fill(Path(CGRect(origin: .zero, size: size)), with: .color(Color(white: 0.2)))
            var lines = Path()
            for x in stride(from: -size.height, to: size.width + size.height, by: 6) {
                lines.move(to: CGPoint(x: x, y: size.height))
                lines.addLine(to: CGPoint(x: x + size.height, y: 0))
            }
            context.stroke(lines, with: .color(Color(white: 0.62)), lineWidth: 2)
        }
        .clipShape(RoundedRectangle(cornerRadius: 3))
        .accessibilityHidden(true)
    }
}
