"""The head and the two ruler blocks: shapes for a 3D printer, and the checks that go with them.

    uv run --python 3.13 --with build123d==0.15.0 python surveyor/cad.py        writes surveyor/cad/*.step and prints the checks

First shapes, never printed. The camera, lens, servo and laser meter are stand-ins with sizes from their data sheets, and the lens is an estimate. Millimetres.
x along the tilt axis, y towards the house, z up. The tilt axis is the origin.
"""

import math
from datetime import datetime
from pathlib import Path

from build123d import Align, Axis, Box, Color, Compound, Cylinder, Pos, Rot, chamfer, export_step, fillet

OUT = Path(__file__).resolve().parent / "cad"
WHEN = datetime(2027, 1, 1)
LOW, MID = Align.MIN, Align.CENTER
PETG, GRAM = 1.27e-3, 0.45  # g/mm3, and the share that a print with four walls and little filling weighs

INNER = 168       # between the pillars: camera 120, a plug 30, play
PILLAR = (26, 62) # wide, deep
FLOOR = -72       # top of the beam below the axis
ROOF = 76         # underside of the lintel
LINTEL = (30, 18) # deep, high
SHOW = dict(pillar=Color(.93, .93, .93), dark=Color(.06, .06, .07), cyan=Color(0, .722, .812), metal=Color(.7, .7, .72), glass=Color(.02, .02, .03))

across = Rot(0, 90, 0)  # a cylinder along x
ahead = Rot(-90, 0, 0)  # a cylinder along y


# --- bought, as stand-ins -----------------------------------------------------------------------------------------------------------------------
def camera():
    """Sony a6400: 120 x 67 x 60 mm, 403 g. Lens 17 mm: about 62 mm across and 56 long, 248 g. The lens lies on the tilt axis' height, the mount near the axis."""
    body = Pos(0, -22, 0) * Box(120, 34, 67)
    grip = Pos(46, 2, -3) * Box(26, 18, 58)
    eye = Pos(-44, -42, 24) * Box(28, 8, 18)
    lens = Pos(0, 23, 0) * ahead * Cylinder(31, 56)
    return fillet(body.edges().filter_by(Axis.Z), 5) + grip + eye, lens


def servo():
    """Feetech STS3215: 45.2 x 24.7 x 35 mm, 55 g. Its horn is on the tilt axis."""
    return Box(35, 24.7, 45.2, align=(MID, MID, MID))


# --- printed ------------------------------------------------------------------------------------------------------------------------------------
def frame():
    """One piece: beam, two pillars, and a socket for the 16 mm spigot that light stands have."""
    w, d = PILLAR
    beam = Pos(0, 0, FLOOR - 24) * Box(INNER + 2 * w, d, 24, align=(MID, MID, LOW))
    f = beam
    for side in (1, -1):
        f += Pos(side * (INNER + w) / 2, 0, FLOOR - 1) * Box(w, d, ROOF - FLOOR - 20, align=(MID, MID, LOW))
    f = chamfer(f.edges().filter_by(Axis.Z), 3)
    f += Pos(0, 0, FLOOR - 24) * Cylinder(19, 40, align=(MID, MID, Align.MAX))
    f -= Pos(0, 0, FLOOR - 66) * Cylinder(8.1, 46, align=(MID, MID, LOW))                # spigot
    f -= Pos(0, 0, FLOOR - 46) * ahead * Cylinder(3.3, 60)                                # M6 clamping screw
    f -= Pos(INNER / 2 + w / 2 + 4, 0, -10) * Box(w, 25.3, 45.8)                          # servo, pushed in from outside, its horn towards the camera
    f -= Pos(INNER / 2, 0, 0) * across * Cylinder(13.5, 30)                               # horn
    f -= Pos(-INNER / 2 - 1, 0, 0) * across * Cylinder(11.1, 16)                          # bearing 608
    f -= Pos(-INNER / 2 - w / 2, 0, 0) * across * Cylinder(6, 60)                         # cable through the axis
    f -= Pos(-INNER / 2 - w + 8, 0, FLOOR + 8) * Box(20, 44, 46, align=(MID, MID, LOW))   # board, under a lid
    return f


def cradle():
    """Carries the camera below the lens. A slot lets the camera slide until it balances. The level sits on the same plate, so that it turns with the camera."""
    plate = Pos(0, -14, -33.5 - 6) * Box(INNER - 10, 46, 6, align=(MID, MID, LOW))
    c = plate
    for side in (1, -1):
        c += Pos(side * (INNER / 2 - 8), -8, -39.5) * Box(6, 34, 54, align=(MID, MID, LOW))
    c += Pos(-INNER / 2 + 2, 0, 0) * across * Cylinder(3.95, 18)                           # journal in the bearing
    c -= Pos(INNER / 2 - 8, 0, 0) * across * Cylinder(2, 20)
    for a in range(4):                                                                     # horn screws
        y, z = 7 * math.cos(a * math.pi / 2), 7 * math.sin(a * math.pi / 2)
        c -= Pos(INNER / 2 - 8, y, z) * across * Cylinder(1.1, 20)
    for x in range(-15, 16, 5):                                                            # slot for the 1/4 inch screw
        c -= Pos(x, -22, -36) * Cylinder(3.3, 20)
    c -= Pos(-INNER / 2 + 24, -14, -36) * Cylinder(1.3, 20)
    return c


def lintel():
    """Handle, bumper, and the one light. It is so narrow that the camera never sees it: see the check."""
    d, h = LINTEL
    bar = Pos(0, 0, ROOF) * Box(INNER + 2 * PILLAR[0], d, h, align=(MID, MID, LOW))
    bar = chamfer(bar.edges().filter_by(Axis.X), 3)
    return bar


def posts():
    p = None
    for side in (1, -1):
        q = Pos(side * (INNER + PILLAR[0]) / 2, 0, ROOF - 21) * Box(12, 22, 21, align=(MID, MID, LOW))
        p = q if p is None else p + q
    return p


def block(target):
    """One end of the 20 m ruler. Its front shows a marker of 80 mm. target: a plate to hit. Otherwise a bed for the laser meter, whose back touches the wall of the bed."""
    b = Box(100, 12, 130, align=(MID, MID, LOW))                                           # marker face, towards the camera
    b += Pos(0, -45, 0) * Box(100, 90, 10, align=(MID, MID, LOW))                          # foot, stands on the pavement or a stool
    if target:
        b += Pos(44, -45, 0) * Box(8, 90, 90, align=(MID, MID, LOW))
    else:
        b += Pos(0, -45, 10) * (Box(100, 56, 22, align=(MID, MID, LOW)) - Pos(6, 0, 6) * Box(100, 45, 30, align=(MID, MID, LOW)))
    return b


# --- checks ---------------------------------------------------------------------------------------------------------------------------------------
def overlap(a, b):
    c = a & b
    return 0 if c is None else sum(s.volume for s in c.solids()) if hasattr(c, "solids") else 0


def main():
    OUT.mkdir(exist_ok=True)
    body, lens = camera()
    parts = dict(frame=frame(), cradle=cradle(), lintel=lintel() + posts(), **{"ruler-block-meter": block(False), "ruler-block-plate": block(True)})
    weight = {}
    for name, p in parts.items():
        box = p.bounding_box().size
        weight[name] = p.volume * PETG * GRAM
        ok = max(box.X, box.Y, box.Z) <= 256
        print(f"{name:20s} {box.X:5.0f} x {box.Y:4.0f} x {box.Z:4.0f} mm  about {weight[name]:4.0f} g  one piece: {len(p.solids()) == 1}  fits 256 mm: {ok}")
        export_step(p, str(OUT / f"{name}.step"), timestamp=WHEN)

    moving = parts["cradle"], body, lens
    still = parts["frame"], parts["lintel"]
    worst = {}
    for t in range(-20, 201, 10):  # -20 to 200 degrees, the camera over the top
        for m, n in zip(moving, ("cradle", "camera", "lens")):
            v = sum(overlap(Rot(t, 0, 0) * m, s) for s in still)
            worst[n] = max(worst.get(n, (0, 0)), (round(v, 1), t))
    print("largest overlap with the frame over the whole swing, mm3 (and the angle):", worst)
    reach = max([math.hypot(v.Y, v.Z) for m in moving for v in m.vertices()] + [math.hypot(51, 31)])  # the lens is round: its front edge has no corner
    print(f"swing radius {reach:.0f} mm, room {min(-FLOOR, ROOF)} mm")

    # does the camera see the lintel or the pillars?
    eye = 10  # the lens looks out from about 10 mm in front of the axis
    half_up, half_side = math.degrees(math.atan(7.8 / 17)), math.degrees(math.atan(11.7 / 17))
    lintel_from = math.degrees(math.atan2(ROOF, LINTEL[0] / 2))
    print(f"the lintel begins at {lintel_from:.0f} degrees up; the top edge of the picture may go to that, so the camera may nod to {lintel_from - half_up:.0f}")
    to_pillar = math.degrees(math.atan2(INNER / 2, PILLAR[1] / 2 - eye))
    print(f"the pillars begin {to_pillar:.0f} degrees to the side; the picture's corner is at {math.degrees(math.atan(math.hypot(7.8, 11.7) / 17)):.0f}")

    # balance and load of the servo
    g = [(403, -18, 0), (248, 23, 0), (weight["cradle"], -10, -30), (30, -14, -45)]
    m = sum(w for w, *_ in g)
    y, z = sum(w * a for w, a, _ in g) / m, sum(w * b for w, _, b in g) / m
    print(f"moving {m:.0f} g, its middle {math.hypot(y, z):.0f} mm off the axis: {m / 1000 * 9.81 * math.hypot(y, z) / 1000:.3f} N m at most")
    head = m + weight["frame"] + weight["lintel"] + 55 + 40 + 220
    print(f"whole head with a 220 g power bank: {head / 1000:.2f} kg")

    # wind: the head at 2.8 m on a stand with a foot of 1 m across, three legs
    edge = .5 * math.cos(math.radians(60))  # from the middle to the line between two feet
    for extra in (0, 4):
        hold = (head / 1000 + 1.5 + extra) * 9.81 * edge
        for v in (6, 8, 10, 12, 14):
            push = .5 * 1.25 * v * v * 1.2 * (.05 * 2.8 + .03 * 2.8 * 1.4)
            if push > hold:
                break
        print(f"with a {extra} kg bag on the foot the stand tips at about {math.sqrt(hold / (.5 * 1.25 * 1.2 * (.05 * 2.8 + .03 * 2.8 * 1.4))):.0f} m/s of wind")

    colours = [("frame", parts["frame"], "pillar"), ("lintel", lintel(), "cyan"), ("posts", posts(), "dark"), ("cradle", Rot(35, 0, 0) * parts["cradle"], "dark"),
               ("camera", Rot(35, 0, 0) * body, "dark"), ("lens", Rot(35, 0, 0) * lens, "glass"), ("servo", Pos(INNER / 2 + 13, 0, -10) * servo(), "dark")]
    shown = []
    for label, p, c in colours:
        p.label, p.color = label, SHOW[c]
        shown.append(p)
    export_step(Compound(label="surveyor head", children=shown), str(OUT / "head.step"), timestamp=WHEN)
    return shown


if __name__ == "__main__":
    main()
