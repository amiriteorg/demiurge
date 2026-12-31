#!/usr/bin/env python3
"""Draw reports/loads.svg: household things against what an SO-101 arm can lift. Standard library only."""
import html
import pathlib

HERE = pathlib.Path(__file__).parent
# 12 V arm, 30 cm from its base axis, gripper level, in grams: computed by so101_payload.py
HOLDS, LIFTS = 236, 424
THINGS = [                                                                    # grams, where the weight comes from
    ("Fork", 34, "Calli and others 2015"),
    ("T-shirt, dry", 105, "Calli and others 2015"),
    ("Ceramic mug", 351, "Matheus and Dollar 2010"),
    ("Drinking glass", 402, "Matheus and Dollar 2010"),
    ("Bath towel, dry", 750, "Samsung"),
    ("Dinner plate", 770, "IKEA"),
    ("Frying pan", 1050, "IKEA"),
    ("5-litre pot, empty", 1300, "IKEA"),
]
W, L, R, T, ROW, TOP = 380, 128, 10, 60, 28, 1300


def x(grams):
    return L + (W - L - R - 48) * grams / TOP


def svg():
    bottom = T + ROW * len(THINGS)
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {bottom + 12}" role="img" aria-label="Weights of eight '
        'household things against what an SO-101 arm can hold and lift 30 cm out.">',
        """<style>
.g{--bg:#ffffff;--ink:#191919;--soft:#666666;--line:#191919;--a:#257de0;--off:#c9c9c9}
@media (prefers-color-scheme:dark){.g{--bg:#191919;--ink:#efefef;--soft:#9c9c9c;--line:#efefef;--a:#338ced;--off:#555555}}
.g text{font:12px system-ui,-apple-system,"Segoe UI",sans-serif;fill:var(--soft)}
.g .i{fill:var(--ink)}
</style><g class="g">""",
        f'<rect width="{W}" height="{bottom + 12}" fill="var(--bg)"/>',
        f'<rect x="12" y="7" width="12" height="12" rx="2" fill="var(--a)"/><text class="i" x="30" y="17">Light enough to lift</text>',
        f'<rect x="170" y="7" width="12" height="12" rx="2" fill="var(--off)"/><text class="i" x="188" y="17">Too heavy</text>',
        f'<text x="{x(HOLDS) - 4:.1f}" y="44" text-anchor="end">Holds {HOLDS} g</text>',
        f'<text x="{x(LIFTS) + 4:.1f}" y="44">Lifts {LIFTS} g briefly</text>',
    ]
    halo = 'style="paint-order:stroke;stroke:var(--bg);stroke-width:5px"'
    tips = [html.escape(f"{name}: {grams:,} g ({source})") for name, grams, source in THINGS]
    for i, (name, grams, _) in enumerate(THINGS):
        y = T + ROW * i
        o.append(f'<path data-tip="{tips[i]}" d="M{L} {y}H{x(grams) - 4:.1f}q4 0 4 4v8q0 4 -4 4H{L}z" fill="var(--{"a" if grams <= LIFTS else "off"})"/>')
    for grams, dash in ((HOLDS, ' stroke-dasharray="3 3"'), (LIFTS, "")):
        o.append(f'<line x1="{x(grams):.1f}" x2="{x(grams):.1f}" y1="34" y2="{bottom}" stroke="var(--line)" stroke-width="1"{dash}/>')
    for i, (name, grams, _) in enumerate(THINGS):
        y = T + ROW * i + 12
        o.append(f'<text class="i" x="12" y="{y}">{name}<title>{tips[i]}</title></text><text x="{x(grams) + 6:.1f}" y="{y}" {halo}>{grams:,} g</text>')
    return "\n".join(o) + "\n</g></svg>\n"


if __name__ == "__main__":
    (HERE / "reports" / "loads.svg").write_text(svg(), encoding="utf-8")
