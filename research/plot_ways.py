#!/usr/bin/env python3
"""Draw reports/ways.svg from what_each_way_buys.py. Standard library only."""
import html
import pathlib

from what_each_way_buys import comparisons

HERE = pathlib.Path(__file__).parent
W, L, R, T, ROW = 380, 12, 14, 62, 37
C = {"makers": "a", "outside": "b"}
ASIDE = {"Practise on the real robot": "14 to 18% success at rivals"}


def x(v):
    return L + (W - L - R) * v


def svg():
    rows = sorted(comparisons(), key=lambda r: -r["share"])
    H = T + ROW * len(rows) + 40
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
        'aria-label="Fourteen before-and-after tests on real robots: share of failures that each change removed, with 95% ranges.">',
        """<style>
.g{--bg:#ffffff;--ink:#191919;--soft:#666666;--grid:#e4e4e4;--a:#257de0;--b:#f47230}
@media (prefers-color-scheme:dark){.g{--bg:#191919;--ink:#efefef;--soft:#9c9c9c;--grid:#333333;--a:#338ced;--b:#e76624}}
.g text{font:12px system-ui,-apple-system,"Segoe UI",sans-serif;fill:var(--soft)}
.g .i{fill:var(--ink)}
.g .m{stroke:var(--bg);stroke-width:2}
</style><g class="g">""",
        f'<rect class="bg" width="{W}" height="{H}" fill="var(--bg)"/>',
        f'<circle cx="17" cy="16" r="5" fill="var(--a)"/><text class="i" x="28" y="20">Tested by its makers</text>',
        f'<circle cx="190" cy="16" r="5" fill="var(--b)"/><text class="i" x="201" y="20">Tested by outsiders</text>',
        f'<text x="{L}" y="46">Share of failures removed →</text>',
    ]
    bottom = T + ROW * len(rows)
    for v in (0, 0.25, 0.5, 0.75, 1):
        a = "start" if v == 0 else "end" if v == 1 else "middle"
        o.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{T-4}" y2="{bottom+4}" stroke="var(--grid)"/>'
                 f'<text x="{x(v):.1f}" y="{bottom+20}" text-anchor="{a}">{v:.0%}</text>')
    for i, r in enumerate(rows):
        c, y = C[r["tester"]], T + ROW * i + 25
        rng = f'95% range {r["lo"]:.0%} to {r["hi"]:.0%}' if r["lo"] is not None else "no range, counts not published"
        tip = f'{r["way"]}: {r["p0"]:.1%} to {r["p1"]:.1%} success, {r["share"]:.0%} of failures removed, {rng}. {r["change"]}'
        o.append(f'<g data-tip="{html.escape(tip)}"><title>{html.escape(tip)}</title>'
                 f'<rect x="0" y="{y-24}" width="{W}" height="{ROW}" fill="var(--bg)" fill-opacity="0"/>'
                 f'<text class="i" x="{L}" y="{y-10}" style="paint-order:stroke;stroke:var(--bg);stroke-width:4px">{html.escape(r["way"].replace("45 900", "45,900"))}'
                 + (f'<tspan dx="8" style="fill:var(--soft)">{html.escape(ASIDE[r["way"]])}</tspan>' if r["way"] in ASIDE else "") + "</text>")
        if r["lo"] is not None:
            o.append(f'<line x1="{x(max(0, r["lo"])):.1f}" x2="{x(r["hi"]):.1f}" y1="{y}" y2="{y}" stroke="var(--{c})" stroke-width="2" stroke-linecap="round"/>')
        o.append(f'<circle class="m" cx="{x(r["share"]):.1f}" cy="{y}" r="6" fill="var(--{c})"/></g>')
    return "\n".join(o) + "\n</g></svg>\n"


if __name__ == "__main__":
    (HERE / "reports" / "ways.svg").write_text(svg(), encoding="utf-8")
