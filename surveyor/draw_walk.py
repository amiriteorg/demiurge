"""The drawing of the walk: python3 surveyor/draw_walk.py        writes surveyor/walk.svg. Standard library only. To scale: 1 m is 22 px."""
import math
from pathlib import Path

M, INK, GREY, CYAN, TEXT = 22, "#111", "#8a8f94", "#00B8CF", "#006875"
out = []
add = out.append
line = lambda x1, y1, x2, y2, c=INK, w=1.5, extra="": add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {extra}/>')
text = lambda x, y, s, size=13, c=INK, anchor="start", weight=400: add(
    f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}" font-family="Inter, Helvetica, Arial, sans-serif">{s}</text>')

# --- from above: 24 m of front, 12 m away
X0, Y0 = 30, 78
add(f'<rect x="{X0}" y="{Y0 - 26}" width="{24 * M}" height="26" fill="#f0f0f0"/>')
line(X0, Y0, X0 + 24 * M, Y0, w=3)
for i in range(8):
    add(f'<rect x="{X0 + (1 + 3 * i) * M:.1f}" y="{Y0 - 4}" width="{1.1 * M:.1f}" height="6" fill="#fff" stroke="{INK}"/>')
text(X0, Y0 - 36, "From above", 15, weight=600)
text(X0 + 24 * M, Y0 - 9, "the house", 12, GREY, "end")
for x in (2, 22):
    add(f'<rect x="{X0 + x * M - 5:.1f}" y="{Y0 + 9}" width="10" height="10" fill="{CYAN}"/>')
line(X0 + 2 * M + 8, Y0 + 14, X0 + 22 * M - 8, Y0 + 14, CYAN, 1.6, 'stroke-dasharray="5 4"')
text(X0 + 12 * M, Y0 + 32, "two blocks and a laser meter: a ruler of 20 m", 12.5, TEXT, "middle")
Y1 = Y0 + 12 * M
for i in range(16):
    x = X0 + (.6 + 1.5 * i) * M
    up = i % 2 == 0
    add(f'<circle cx="{x:.1f}" cy="{Y1}" r="7" fill="{"#fff" if up else INK}" stroke="{INK}" stroke-width="1.5"/>')
    line(x, Y1 - 9 if up else Y1 + 9, x, Y1 - 19 if up else Y1 + 19, INK, 1.3)
    if i in (5, 10):
        for s in (-1, 1):
            a = math.radians(34.5)
            line(x, Y1 - 9, x + s * math.sin(a) * 250 / math.cos(a) * .9, Y1 - 9 - 225, GREY, .8, 'stroke-dasharray="2 4"')
text(X0, Y1 + 38, "16 stops, 1.5 m apart, then back again with the camera up high.", 13)
add(f'<circle cx="{X0 + 7}" cy="{Y1 + 55}" r="6" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
text(X0 + 20, Y1 + 59, "mark towards the house", 12.5)
add(f'<circle cx="{X0 + 187}" cy="{Y1 + 55}" r="6" fill="{INK}"/>')
text(X0 + 200, Y1 + 59, "turned half round: the camera looks over the top", 12.5)

# --- from the side
SX, G = 640, Y1 + 6
H = 15.2
line(SX - 10, G, SX + 14.5 * M, G, w=2)
text(SX - 10, Y0 - 36, "From the side", 15, weight=600)
wall = SX + 13 * M
add(f'<rect x="{wall:.1f}" y="{G - H * M:.1f}" width="30" height="{H * M:.1f}" fill="#f0f0f0"/>')
line(wall, G, wall, G - H * M, w=3)
for f in range(5):
    z = 1.3 + 2.8 * f
    add(f'<rect x="{wall - 1:.1f}" y="{G - (z + 1.8) * M:.1f}" width="7" height="{1.8 * M:.1f}" fill="#fff" stroke="{INK}"/>')
    add(f'<rect x="{wall - 6:.1f}" y="{G - z * M:.1f}" width="12" height="3" fill="{INK}"/>')
px = SX + 1 * M
for eye, c in ((1.8, GREY), (2.8, INK)):
    y = G - eye * M
    add(f'<rect x="{px - 9:.1f}" y="{y - 7:.1f}" width="18" height="14" fill="#fff" stroke="{c}" stroke-width="1.5"/>')
line(px, G - 2.8 * M + 7, px, G - .5 * M, w=2)
line(px, G - .8 * M, px - .5 * M, G, w=1.5)
line(px, G - .8 * M, px + .5 * M, G, w=1.5)
line(px - 9, G - 2.8 * M - 11, px + 9, G - 2.8 * M - 11, CYAN, 4)
zt = 1.3 + 2.8 * 4
top = (wall - px) / M
hid = .2 * (zt - 2.8) / (top - .2)
line(px + 9, G - 2.8 * M, wall - 6, G - zt * M, CYAN, 1.2)
line(px + 9, G - 2.8 * M, wall, G - H * M, GREY, .8, 'stroke-dasharray="2 4"')
line(px + 9, G - 2.8 * M, wall, G - .2 * M, GREY, .8, 'stroke-dasharray="2 4"')
text(px + 18, G - 1.0 * M, "there at 1.8 m, back at 2.8 m", 12.5)
text(SX - 10, Y0 - 12, "From the ground a sill hides", 12.5, TEXT)
text(SX - 10, Y0 + 4, f"about {round(hid * 100 / 5) * 5:.0f} cm of the top window", 12.5, TEXT)
W_, H_ = SX + int(14.5 * M) + 20, Y1 + 78
Path(__file__).with_name("walk.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_} {H_}" role="img" aria-label="The walk, from above and from the side"><rect width="100%" height="100%" fill="#fff"/>{"".join(out)}</svg>\n')
print(W_, H_, f"hidden {hid:.2f} m")
