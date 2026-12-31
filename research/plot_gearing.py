#!/usr/bin/env python3
"""Draw reports/gearing.svg from joint_sizing.py's catalogue. Standard library only."""
import html
import math
import pathlib

from joint_sizing import catalogue

HERE = pathlib.Path(__file__).parent
W, H = 380, 400
L, R, T, B = 50, 12, 64, 46
X0, X1, Y0, Y1 = 0.2, 700, 4e-4, 0.6
LABELS = {  # name: (text, dx, dy, anchor)
    "AK80-64": ("64:1, 0.85 kg", 9, 14, "start"),
    "AKH70-16 V1.0": ("16:1, 0.88 kg", -9, -4, "end"),
    "AKE90-8": ("8:1, 1.4 kg", -9, 12, "end"),
    "AKE40-6": ("6:1, 0.14 kg", 4, 17, "end"),
}


def x(v):
    return L + (W - L - R) * math.log(v / X0) / math.log(X1 / X0)


def y(v):
    return H - B - (H - T - B) * math.log(v / Y0) / math.log(Y1 / Y0)


def svg():
    rows = list(catalogue(HERE / "data" / "cubemars_actuators.csv"))
    prod = [r["heat10"] * r["felt"] for r in rows]
    lo, hi = min(prod), max(prod)
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="25 geared motors: heat for holding 10 newton-metres against felt inertia. All lie in one diagonal band.">',
        """<style>
.g{--bg:#ffffff;--ink:#191919;--soft:#666666;--grid:#e4e4e4;--band:#eeeeee;--a:#257de0;--b:#f47230}
@media (prefers-color-scheme:dark){.g{--bg:#191919;--ink:#efefef;--soft:#9c9c9c;--grid:#333333;--band:#282828;--a:#338ced;--b:#e76624}}
.g text{font:12px system-ui,-apple-system,"Segoe UI",sans-serif;fill:var(--soft)}
.g .i{fill:var(--ink)}
.g .m{stroke:var(--bg);stroke-width:2}
</style><g class="g">""",
        f'<rect class="bg" width="{W}" height="{H}" fill="var(--bg)"/>',
        f'<clipPath id="p"><rect x="{L}" y="{T}" width="{W-L-R}" height="{H-T-B}"/></clipPath>',
    ]
    band = [(X0, hi / X0), (X1, hi / X1), (X1, lo / X1), (X0, lo / X0)]
    o.append('<polygon clip-path="url(#p)" fill="var(--band)" points="' + " ".join(f"{x(a):.1f},{y(b):.1f}" for a, b in band) + '"/>')
    for v, t in ((1, "1 W"), (10, "10 W"), (100, "100 W")):
        o.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{T}" y2="{H-B}" stroke="var(--grid)"/><text x="{x(v):.1f}" y="{H-B+16}" text-anchor="middle">{t}</text>')
    for v in (0.001, 0.01, 0.1):
        o.append(f'<line x1="{L}" x2="{W-R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="var(--grid)"/><text x="{L-6}" y="{y(v)+4:.1f}" text-anchor="end">{v:g}</text>')
    o.append(f'<text x="{(L+W-R)/2:.0f}" y="{H-10}" text-anchor="middle">Heat to hold 10 N·m still →</text>')
    o.append(f'<text x="4" y="{T-10}">↑ Felt inertia, kg·m²</text>')
    for cx, c, t in ((10, "a", "Low ratio, 6:1 to 10:1"), (190, "b", "Higher, 16:1 to 64:1")):
        o.append(f'<circle cx="{cx}" cy="18" r="5" fill="var(--{c})"/><text class="i" x="{cx+11}" y="22">{t}</text>')
    for r in sorted(rows, key=lambda r: r["n"]):
        c = "a" if r["n"] <= 10 else "b"
        tip = f'{r["name"]}, {r["n"]:.0f}:1, {float(r["grams"])/1000:.2f} kg: {r["heat10"]:.1f} W, {r["felt"]:.4f} kg·m²'
        o.append(f'<circle class="m" cx="{x(r["heat10"]):.1f}" cy="{y(r["felt"]):.1f}" r="6" fill="var(--{c})" data-tip="{html.escape(tip)}"><title>{html.escape(tip)}</title></circle>')
    for r in rows:
        if r["name"] in LABELS:
            t, dx, dy, a = LABELS[r["name"]]
            o.append(f'<text class="i" x="{x(r["heat10"])+dx:.1f}" y="{y(r["felt"])+dy:.1f}" text-anchor="{a}">{t}</text>')
    return "\n".join(o) + "\n</g></svg>\n"


if __name__ == "__main__":
    (HERE / "reports" / "gearing.svg").write_text(svg())
