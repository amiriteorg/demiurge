#include <metal_stdlib>
using namespace metal;

// Draws over the camera picture what still has to be scanned. See CoverageMap.swift and CoverageOverlay.swift.

struct CoverageLook {
    float4x4 pose;      // camera to world
    float4 lens;        // fx, fy, cx, cy in pixels of the depth picture
    float4 window;      // metres that the 3D texture spans along x, y, z
    // From the screen (0 to 1) to the camera picture (0 to 1): x' = a x + c y + e.
    float4 turn;        // a, b, c, d
    float2 shift;       // e, f
    float dots;         // dots per point on this screen
    float strength;     // 0 to 1, to fade everything in
};

// How good the recording is at each dot of the depth picture. r: quality; g: 1 where the sensor saw anything.
kernel void coverage_lookup(texture2d<float, access::read> depth [[texture(0)]],
                            texture3d<float, access::sample> map [[texture(1)]],
                            texture2d<float, access::write> out [[texture(2)]],
                            constant CoverageLook &look [[buffer(0)]],
                            uint2 at [[thread_position_in_grid]]) {
    constexpr sampler s(filter::linear, address::repeat);
    float d = depth.read(at).r;
    if (!(d > 0.05) || d > 20) { out.write(float4(0, 0, 0, 1), at); return; }
    float2 p = (float2(at) + 0.5 - look.lens.zw) / look.lens.xy * d;
    float3 world = (look.pose * float4(p.x, -p.y, -d, 1)).xyz;
    float2 v = map.sample(s, world / look.window.xyz).rg;
    // Beyond six metres the window wraps around and would show some other place.
    float q = v.g > 0.02 && d < 6 ? v.r / v.g : 0;
    out.write(float4(q, 1, 0, 1), at);
}

// A smooth reading between the dots: four bilinear samples make a cubic B-spline.
static float2 smooth_read(texture2d<float, access::sample> t, float2 uv) {
    constexpr sampler s(filter::linear, address::clamp_to_edge);
    float2 size = float2(t.get_width(), t.get_height()), p = uv * size - 0.5, i = floor(p), f = p - i;
    float2 w0 = (1 - f) * (1 - f) * (1 - f) / 6, w1 = (4 - 6 * f * f + 3 * f * f * f) / 6;
    float2 w3 = f * f * f / 6, w2 = 1 - w0 - w1 - w3;
    float2 a = w0 + w1, b = w2 + w3, pa = (i - 0.5 + w1 / a) / size, pb = (i + 1.5 + w3 / b) / size;
    return a.y * (a.x * t.sample(s, pa).rg + b.x * t.sample(s, float2(pb.x, pa.y)).rg)
         + b.y * (a.x * t.sample(s, float2(pa.x, pb.y)).rg + b.x * t.sample(s, pb).rg);
}

kernel void coverage_draw(texture2d<float, access::read> picture [[texture(0)]],
                          texture2d<float, access::sample> state [[texture(1)]],
                          texture2d<float, access::write> out [[texture(2)]],
                          constant CoverageLook &look [[buffer(0)]],
                          uint2 at [[thread_position_in_grid]]) {
    if (at.x >= out.get_width() || at.y >= out.get_height()) return;
    float4 c = picture.read(at);
    float2 screen = (float2(at) + 0.5) / float2(out.get_width(), out.get_height());
    float2 uv = float2(look.turn.x * screen.x + look.turn.z * screen.y, look.turn.y * screen.x + look.turn.w * screen.y) + look.shift;
    float q = smooth_read(state, uv).r;

    // How much q changes over one point of the screen, so that borders are equally fine everywhere.
    constexpr sampler near(filter::linear, address::clamp_to_edge);
    float2 step = 1 / float2(state.get_width(), state.get_height());
    float2 slope = float2(state.sample(near, uv + float2(step.x, 0)).r - state.sample(near, uv - float2(step.x, 0)).r,
                          state.sample(near, uv + float2(0, step.y)).r - state.sample(near, uv - float2(0, step.y)).r) / 2;
    float points = float(out.get_height()) / look.dots / float(max(state.get_width(), state.get_height()));
    float change = max(length(slope) / points, 1e-4);

    // Three states: missing, weak, good.
    float missing = 1 - smoothstep(-1.0, 1.0, (q - 0.16) / change);
    float weak = (1 - smoothstep(0.52, 0.70, q)) * (1 - missing);
    float grey = dot(c.rgb, float3(0.2126, 0.7152, 0.0722));

    // Missing: darker, paler, with diagonal stripes that stand still on the screen.
    float2 pt = float2(at) / look.dots;
    float across = fract((pt.x + pt.y) / 11.0), line = smoothstep(0.50, 0.56, across) * (1 - smoothstep(0.94, 1.0, across));
    float3 veil = mix(float3(grey), c.rgb, 0.25) * 0.42;
    veil = mix(veil, veil + float3(0.11, 0.13, 0.15), line);

    // Weak: amber that keeps light and shade, so that the room stays visible under it.
    float3 tint = mix(c.rgb, float3(1.0, 0.50, 0.06) * (0.06 + 1.05 * grey), 0.72);

    // A bright line where "missing" ends: that is where to go on.
    float edge = 1 - smoothstep(0.6, 1.6, abs(q - 0.16) / change);

    float3 o = mix(c.rgb, veil, missing);
    o = mix(o, tint, weak);
    o = mix(o, float3(0.95), 0.7 * edge);

    // Where RealityKit puts the camera picture in later, this one is see-through. Then the same as a tinted pane.
    float pane = max(0.58 * missing, max(0.5 * weak, 0.7 * edge));
    float3 glass = mix(float3(0.19, 0.22, 0.26) * line, float3(1.0, 0.50, 0.06), weak);
    glass = mix(glass, float3(0.95), edge);
    o = mix(c.rgb * (1 - pane) + glass * pane, o, c.a < 0.5 ? 0.0 : 1.0);
    out.write(float4(mix(c.rgb, o, look.strength), max(c.a, pane * look.strength)), at);
}
