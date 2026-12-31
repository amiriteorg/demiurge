"""Shapes as STEP files: the whole robot, and every kind of part that a web shop cuts or a printer makes. Needs build123d (tested with 0.15.0).

    python robot/cad.py        writes robot/cad/*.step and checks that every printed part fits a 256 mm printer

First shapes, not ready to order: bolt patterns of the motors, bends, tolerances and cable holes are missing. The whole robot shows the simulated shapes
(boxes and cylinders) in the folded posture, with the real tubes and plates only in the part files. Millimetres.
"""

from datetime import datetime
from pathlib import Path

import mujoco
import numpy as np
from build123d import Align, Axis, Box, Color, Compound, Cylinder, Location, Plane, Pos, Rot, chamfer, export_step, fillet

import design as D

OUT = Path(__file__).resolve().parent / "cad"
WHEN = datetime(2026, 12, 31)  # written into the files, always the same, so that a part file only changes when its shape does
MIN = (Align.CENTER, Align.CENTER, Align.MIN)
hole = lambda x, y, d, h=100: Pos(x, y, 0) * Cylinder(d / 2, h)
grid = lambda xs, ys: [(x, y) for x in xs for y in ys]


def drilled(body, places, d):
    for x, y in places:
        body -= hole(x, y, d)
    return body


def tube(wide, high, wall, long):
    """Along x, from 0."""
    along = (Align.MIN, Align.CENTER, Align.CENTER)
    return Box(long, wide, high, align=along) - Box(long, wide - 2 * wall, high - 2 * wall, align=along)


# --- cut ---------------------------------------------------------------------------------------------------------------------------------------------
def base_plate(thick, battery):
    side, corner = 2000 * D.BASE["half"], 1000 * D.BASE["corner"]
    p = Box(side, side, thick, align=MIN)
    p = chamfer(p.edges().filter_by(Axis.Z), corner)
    C = D.COLUMN
    for o in (1, -1):  # the columns stand through it
        p -= Pos(1000 * C["x"], o * 1000 * C["y"], 0) * Box(1000 * C["deep"] + .6, 1000 * C["wide"] + .6, 50)
        p = drilled(p, grid([1000 * C["x"] - 55, 1000 * C["x"] + 55], [o * 185, o * 215]), 5.5)
        p -= Pos(-12, o * 200, 0) * Box(48, 100, 50)  # the slide dips into the base when a hand goes to the floor
    at = 1000 * D.WHEEL["at"]
    for sx, sy in grid((1, -1), (1, -1)):  # steering bearings 61806
        p -= hole(sx * at, sy * at, 42 if battery else 47)
    if battery:
        p -= Pos(-90, 0, 0) * Box(210, 250, 50)
    return p


def column():
    C = D.COLUMN
    p = tube(1000 * C["wide"], 1000 * C["deep"], 1000 * C["wall"], 1000 * (C["high"] - C["low"]))
    for i in range(29):  # the rail's screws, every 60 mm
        p -= Pos(50 + 60 * i, 0, 38) * Cylinder(2.25, 20)
    return p


def carriage_plate():
    p = Box(180, 90, 8, align=MIN)
    for x in (-50, 50):  # two blocks HGH15CA, 26 x 26 mm, 100 mm apart
        p = drilled(p, grid((x - 13, x + 13), (-13, 13)), 4.5)
    return drilled(p, grid((-80, 80), (-35, 35)), 5.5)


def carriage_rib():
    p = Box(64, 60, 10, align=MIN)
    return drilled(p, [(-25, -20), (-25, 20), (25, 0)], 5.5)


def end_plate(ring, bore, long, wide):
    """Round a bearing and along the tube, one above and one below it."""
    p = Cylinder(ring / 2, 3, align=MIN) + Pos(long / 2, 0, 0) * Box(long, wide, 3, align=MIN)
    p -= hole(0, 0, bore)
    return drilled(p, grid((long - 40, long - 15), (-wide / 2 + 10, wide / 2 - 10)), 4.2)


def link(long, bore):
    p = tube(60, 40, 2, long)
    p -= Pos(0, 0, 0) * Cylinder(bore / 2, 100)
    return p - Pos(long, 0, 0) * Cylinder(bore / 2, 100)


def fork():
    """Flat, before bending: two legs of 95 mm and a bridge."""
    p = Box(95 + 95 + 56, 60, 4, align=MIN)
    p -= hole(0, 0, 30)
    return drilled(p, [(-108, 0), (108, 0)], 12.2)


def yoke_plate():
    p = Box(76, 52, 3, align=MIN)
    p -= hole(20, 8, 22)
    return drilled(p, [(-20, 8), (-30, -18), (30, -18)], 5.5)


def hand_plate():
    p = Box(76, 32, 6, align=MIN)
    p -= hole(-26, 0, 10)
    return drilled(p, [(30, -10), (30, 10)], 4.2)


def ballast():
    return drilled(Box(340, 240, 5, align=MIN), grid((-155, 155), (-105, 105)), 6.5)


def top_beam():
    w = 2000 * D.COLUMN["y"] - 1000 * D.COLUMN["wide"]
    p = tube(75, 40, 3, w)
    return p


# --- printed -----------------------------------------------------------------------------------------------------------------------------------------
def palm():
    p = fillet(Box(35, 140, 36).edges().filter_by(Axis.X), 6)
    p -= Box(20, 130, 24)
    p -= Rot(0, 90, 0) * Cylinder(12, 200)
    return p - Rot(90, 0, 0) * Cylinder(4.2, 200)


def jaw():
    p = Box(25, 12, 22, align=(Align.MIN, Align.MIN, Align.CENTER)) + Pos(25, 0, 0) * Box(53, 9, 20, align=(Align.MIN, Align.MIN, Align.CENTER))
    p -= Pos(12, 6, 0) * Rot(90, 0, 0) * Cylinder(5.1, 40)
    return p


def worm_housing():
    p = fillet(Box(73, 68, 50).edges().filter_by(Axis.Z), 5)
    p -= Rot(90, 0, 0) * Cylinder(25.5, 24)
    p -= Pos(-35.5 + 20, 0, 0) * Cylinder(13, 100)
    return p


def wrist_housing():
    p = Cylinder(34, 52) - Cylinder(23.3, 47)
    return p - Pos(-30, 0, 0) * Box(40, 56.5, 36.5)


def wall_piece():
    """One of the seven pieces of a wall: skin of 0.8 mm (two lines of a 0.4 mm nozzle), open towards the column, with a flange above and below."""
    W = D.WALL
    deep, wide, high, s = 1000 * (W["front"] - W["back"]), 1000 * (W["outer"] - W["inner"]), 1000 * W["piece"], 1000 * W["skin"]
    MID = (Align.CENTER, Align.MIN, Align.MIN)  # y from the slot to the column
    p = Box(deep, wide, high, align=MID) - Pos(0, s, -1) * Box(deep - 2 * s, wide, high + 2, align=MID)
    ring = Box(deep, wide, 1.2, align=MID) - Pos(0, 6, -1) * Box(deep - 12, wide, 4, align=MID)
    p += ring + Pos(0, 0, high - 1.2) * ring
    for x in (-1, 1):
        for y in (50, 104):  # ribs up the two broad sides
            p += Pos(x * (deep / 2 - 2.4), y, 0) * Box(4.8, s, high, align=MID)
        p += Pos(x * (deep / 2 - 4), wide - s, 0) * Box(8, s, high, align=MID)  # stiff edge at the slit
    p += Pos(0, 2.4, 0) * Box(s, 4.8, high, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return drilled(p, [(-34, 25), (34, 25), (-34, 133), (34, 133)], 3.2)


def vault_half():
    """Half a circle seen from the side, 0.8 mm thick, open below, towards the slot and where it meets the slab."""
    V, s = D.VAULT, 1000 * D.WALL["skin"]
    r, long, up = 1000 * V["radius"], 1000 * (V["outer"] - D.WALL["inner"]), 1000 * (V["z"] - D.BASE["high"])
    low = (Align.CENTER, Align.MIN, Align.MIN)
    solid = lambda q, l: Box(2 * q, l, up, align=low) + Pos(0, l / 2, up) * Rot(90, 0, 0) * Cylinder(q, l)
    p = solid(r, long) - Pos(0, -1, 0) * solid(r - s, long - s + 1) - Pos(0, -1, -1) * Box(2 * (r - s), long - s + 1, 5, align=low)
    for y in (0, long / 2, long - 6):  # three ribs
        p += (Pos(0, y, 0) * solid(r, s)) - (Pos(0, y - 1, 0) * solid(r - 6, s + 2))
    return p - Pos(1000 * (D.WALL["back"] - V["x"]), -1, -1) * Box(50, long + 2, 300, align=(Align.MIN, Align.MIN, Align.MIN))


def balancer_foot():
    p = Box(100, 60, 8, align=MIN) + Pos(0, 0, 8) * (Box(60, 50, 60, align=MIN) - Box(44, 54, 60, align=MIN))
    return drilled(p, grid((-42, 42), (-22, 22)), 5.5)


def base_cover():
    """A quarter of the shell: 3 mm thick, 115 mm high."""
    h, c = 1000 * D.BASE["half"], 1000 * D.BASE["corner"]
    whole = chamfer(Box(2 * h, 2 * h, 115, align=MIN).edges().filter_by(Axis.Z), c)
    inner = Pos(0, 0, -1) * chamfer(Box(2 * h - 6, 2 * h - 6, 113, align=MIN).edges().filter_by(Axis.Z), c - 1)
    piece = (whole - inner) & Pos(h - 125, h - 125, 0) * Box(250, 250, 115, align=MIN)
    return piece


def camera_bracket():
    """Holds the upright camera in the slot, looking 30 degrees down."""
    p = Box(27, 60, 3, align=MIN) + Pos(0, -28.5, 0) * Rot(30, 0, 0) * Box(27, 3, 40, align=MIN)
    return drilled(p, [(0, 20)], 4.5)


CUT = {
    "base-plate-lower": (lambda: base_plate(4, True), 1), "base-plate-upper": (lambda: base_plate(3, False), 1), "column": (column, 2), "carriage-plate": (carriage_plate, 2), "carriage-rib": (carriage_rib, 4),
    "upper-arm": (lambda: link(1000 * D.UPPER, 52), 2), "forearm": (lambda: link(1000 * D.FORE, 42), 2), "end-plate-shoulder": (lambda: end_plate(86, 52, 110, 60), 4), "end-plate-elbow": (lambda: end_plate(80, 42, 100, 60), 8),
    "end-plate-wrist": (lambda: end_plate(64, 37, 90, 60), 4), "wheel-fork": (fork, 4), "yoke-plate": (yoke_plate, 4), "hand-plate": (hand_plate, 4), "ballast": (ballast, 1), "top-beam": (top_beam, 1),
}
PRINTED = {
    "palm": (palm, 2), "jaw": (jaw, 4), "worm-housing": (worm_housing, 2), "wrist-housing": (wrist_housing, 2), "balancer-foot": (balancer_foot, 2), "base-cover-quarter": (base_cover, 4), "camera-bracket": (camera_bracket, 1),
    "wall-piece": (wall_piece, 14), "vault-half": (vault_half, 2),  # the mirror picture for the other side
}


def whole():
    """The simulated robot, folded, shape by shape."""
    m = mujoco.MjModel.from_xml_string(D.text(floor=False))
    d = mujoco.MjData(m)
    for s, (lift, q) in D.FOLDED.items():
        d.qpos[m.joint(f"{s}-lift").qposadr[0]] = lift - D.LIFT["low"]
        for k, v in zip(D.JOINTS, q):
            d.qpos[m.joint(f"{s}-{k}").qposadr[0]] = v
    mujoco.mj_kinematics(m, d)
    bodies = {}
    for g in range(m.ngeom):
        s, R, p = 1000 * m.geom_size[g], d.geom_xmat[g].reshape(3, 3), 1000 * d.geom_xpos[g]
        shape = Box(*(2 * s)) if m.geom_type[g] == mujoco.mjtGeom.mjGEOM_BOX else Cylinder(s[0], 2 * s[1])
        shape = Plane(origin=tuple(p), x_dir=tuple(R[:, 0]), z_dir=tuple(R[:, 2])).location * shape
        shape.color = Color(*map(float, m.geom_rgba[g]))
        name = m.body(m.geom_bodyid[g]).name
        shape.label = f"{name}-{len(bodies.setdefault(name, []))}"
        bodies[name].append(shape)
    return Compound(label="demiurge-robot", children=[Compound(label=k, children=v) for k, v in bodies.items()])


def main():
    OUT.mkdir(exist_ok=True)
    bad = []
    for kind, parts in (("cut", CUT), ("printed", PRINTED)):
        for name, (make, many) in parts.items():
            p = make()
            size = p.bounding_box().size
            fits = kind == "cut" or max(size) <= 256
            bad += [] if fits and p.is_valid and p.volume > 0 else [name]
            kg = p.volume / 1e9 * (7850 if name == "ballast" else 2700 if kind == "cut" else 1270)
            print(f"{kind:8}{name:22}x{many}  {size.X:6.0f} x {size.Y:4.0f} x {size.Z:4.0f} mm  {kg:5.2f} kg each{'' if fits else '  TOO BIG for the printer'}")
            p.label = name
            export_step(p, str(OUT / f"{name}.step"), timestamp=WHEN)
    robot = whole()
    size = robot.bounding_box().size
    print(f"whole robot, folded: {size.X:.0f} x {size.Y:.0f} x {size.Z:.0f} mm, {len(robot.solids())} solids")
    export_step(robot, str(OUT / "robot.step"), timestamp=WHEN)
    print("wrong: " + ", ".join(bad) if bad else "all parts are valid solids, and every printed one fits a 256 mm cube")


if __name__ == "__main__":
    main()
