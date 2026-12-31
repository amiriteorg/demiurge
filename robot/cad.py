"""Shapes as STEP files: the whole robot, and every kind of part that a web shop cuts or a printer makes. Needs build123d (tested with 0.15.0).

    python robot/cad.py        writes robot/cad/*.step and checks that every printed part fits a 256 mm printer

First shapes, not ready to order: bolt patterns of the motors, bends, tolerances and cable holes are missing. The whole robot shows the simulated shapes
(boxes and cylinders) in the folded posture, with the real tubes and plates only in the part files. Millimetres.
"""

from datetime import datetime
from pathlib import Path

import mujoco
import numpy as np
from build123d import Align, Axis, Box, Color, Compound, Cylinder, Plane, Polyline, Pos, Rot, chamfer, export_step, extrude, fillet, make_face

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
        p = drilled(p, grid([1000 * C["x"] - 55, 1000 * C["x"] + 55], [o * (1000 * C["y"] - 15), o * (1000 * C["y"] + 15)]), 5.5)
        p -= Pos(1000 * C["x"] + 68, o * (1000 * C["y"] - 3), 0) * Box(56, 54, 50)  # the slide dips into the base when a hand goes to the floor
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
    """Upright on the two blocks HGH15CA. Seen from the front, z up; y = 0 is the rail."""
    half, a = 1000 * (D.RAIL["blocks"] + D.RAIL["block"]) / 2, 1000 * D.RAIL["blocks"] / 2
    p = Pos(-half, -3, 0) * Box(half + 1000 * D.RAISE - 26, 46, 8, align=(Align.MIN, Align.CENTER, Align.MIN))
    for x in (-a, a):
        p = drilled(p, grid((x - 13, x + 13), (-13, 13)), 4.5)
    return drilled(p, [(x, 15) for x in (90, 115, 135)], 5.5)


def carriage_rib():
    return drilled(Box(64, 124, 10, align=MIN), [(-25, -50), (-25, 0), (-25, 50), (25, 30)], 5.5)


def carriage_shelf():
    """Carries the shoulder's housing, 59 mm further out than the rail."""
    p = Box(64, 97, 10, align=MIN) + Pos(32, 11, 0) * Cylinder(44, 10, align=MIN)
    return drilled(p - hole(32, 11, 30), [(-25, -35), (-25, 0), (-25, 35)], 5.5)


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


def top_beam():
    """Between the two columns, behind the printed skin."""
    return tube(75, 40, 3, 2000 * D.COLUMN["y"] - 1000 * D.COLUMN["wide"])


def lintel_post():
    return drilled(Box(150, 20, 10, align=MIN), [(-65, 0), (-50, 0), (65, 0), (50, 0)], 4.5)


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


def jaw_with_ports():
    """Finger a of the right hand: 14 mm thick, with a pocket for a cup of 12 mm in the tip and one in the edge, and a channel for each hose. The hand's x is x here."""
    T, x0 = 1000 * D.PORTS["thick"], 147
    MID = (Align.MIN, Align.MIN, Align.CENTER)
    p = Box(25, T, 22, align=MID) + Pos(25, 0, 0) * Box(53, T, 20, align=MID)
    p -= Pos(12, 6, 0) * Rot(90, 0, 0) * Cylinder(5.1, 40)
    for k, deep in (("tip", 12), ("edge", 9)):
        at, F = D.port_frame(k)
        out = Plane(origin=tuple(1000 * at - (x0, 0, 0) - 5 * F[:, 0]), z_dir=tuple(-F[:, 0]))
        p -= out.location * Cylinder(5.7, deep, align=MIN)
    for y, z, end in ((4.5, 6.5, 66), (9.5, 6.5, 57)):
        p -= Pos(18, y, z) * Rot(0, 90, 0) * Cylinder(1.6, end - 18, align=MIN)
    return p


def steer_gear(teeth, wide=15, module=2.0, bore=8):
    """A printed gear with straight-sided teeth. A first shape: the real one needs involutes."""
    r, step = module * teeth / 2, 2 * np.pi / teeth
    pts = []
    for i in range(teeth):
        for f, q in ((-.36, r - 1.2 * module), (-.13, r + module), (.13, r + module), (.36, r - 1.2 * module)):
            pts.append((q * np.cos((i + f) * step), q * np.sin((i + f) * step)))
    return drilled(extrude(make_face(Polyline(*pts, close=True)), wide), [(0, 0)], bore)


def worm_housing():
    p = fillet(Box(73, 68, 50).edges().filter_by(Axis.Z), 5)
    p -= Rot(90, 0, 0) * Cylinder(25.5, 24)
    p -= Pos(-35.5 + 20, 0, 0) * Cylinder(13, 100)
    return p


def wrist_housing():
    p = Cylinder(34, 52) - Cylinder(23.3, 47)
    return p - Pos(-30, 0, 0) * Box(40, 56.5, 36.5)


def duct_piece(stops=False):
    """One of the seven pieces of a duct: skin of 0.8 mm (two lines of a 0.4 mm nozzle), open towards the column, with a flange above and below. stops: the one piece that
    carries both emergency stops."""
    W = D.WALL
    deep, wide, high, s = 1000 * (W["front"] - W["back"]), 1000 * (W["outer"] - W["inner"]), 1000 * W["piece"], 1000 * W["skin"]
    MID = (Align.CENTER, Align.MIN, Align.MIN)  # x: to the front; y: from the doorway to the column
    p = Box(deep, wide, high, align=MID) - Pos(0, s, -1) * Box(deep - 2 * s, wide, high + 2, align=MID)
    ring = Box(deep, wide, 1.2, align=MID) - Pos(0, 6, -1) * Box(deep - 12, wide, 4, align=MID)
    p += ring + Pos(0, 0, high - 1.2) * ring
    for x in (-1, 1):
        p += Pos(x * (deep / 2 - 2.4), 25, 0) * Box(4.8, s, high, align=MID)  # a rib up the narrow sides
        p += Pos(x * (deep / 2 - 4), wide - s, 0) * Box(8, s, high, align=MID)  # stiff edge at the slit
    for x in (-13, 13):  # two ribs up the side towards the doorway
        p += Pos(x, 2.4, 0) * Box(s, 4.8, high, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for name, S in D.STOPS.items() if stops else ():
        z, y = (1000 * (S["z"] - W["low"])) % high, 1000 * (S["y"] - W["inner"])
        o, side = 1 if name == "front" else -1, Rot(0, 90, 0)
        p -= Pos(o * (deep / 2 - 3.4), 25, z) * Box(5, 6, 44)  # room for the button's body
        p += Pos(o * (deep / 2 - 1.5), y, z) * side * Cylinder(18, 3)
        p -= Pos(o * deep / 2, y, z) * side * Cylinder(11.3, 12)
    return drilled(p, [(-34, 12), (34, 12), (-34, 40), (34, 40)], 3.2)


def vault():
    """Half a circle seen from the side, 0.8 mm thick, open below and where it meets the pillar."""
    V, s = D.VAULT, 1000 * D.WALL["skin"]
    r, long, up = 1000 * V["radius"], 1000 * (V["outer"] - D.WALL["inner"]), 1000 * (V["z"] - D.BASE["high"])
    low = (Align.CENTER, Align.MIN, Align.MIN)
    solid = lambda q, l: Box(2 * q, l, up, align=low) + Pos(0, l / 2, up) * Rot(90, 0, 0) * Cylinder(q, l)
    p = solid(r, long) - Pos(0, s, 0) * solid(r - s, long - 2 * s) - Pos(0, s, -1) * Box(2 * (r - s), long - 2 * s, 5, align=low)
    for y in (6, long - 6 - s):  # two ribs
        p += (Pos(0, y, 0) * solid(r, s)) - (Pos(0, y - 1, 0) * solid(r - 6, s + 2))
    return p - Pos(1000 * (D.WALL["back"] - V["x"]), -1, -1) * Box(50, long + 2, 300, align=(Align.MIN, Align.MIN, Align.MIN))


def hull(wide, deep, high, s=0.8):
    """Half of a hollow beam, cut in the middle of its width: skin, two ribs round it, a flange at the cut."""
    low = (Align.MIN, Align.CENTER, Align.CENTER)
    p = Box(wide / 2, deep, high, align=low) - Pos(-1, 0, 0) * Box(wide / 2 + 1 - s, deep - 2 * s, high - 2 * s, align=low)
    for x, t in ((0, 1.6), (wide / 6, s), (wide / 3, s)):
        p += Pos(x, 0, 0) * (Box(t, deep, high, align=low) - Box(t, deep - 10, high - 10, align=low))
    return p


def lintel_half():
    """The free beam. The camera, the light and the posts are screwed to its underside."""
    p = hull(2000 * D.MARK["half"], 1000 * (D.WALL["front"] - D.WALL["back"]), 1000 * D.MARK["beam"])
    return p - Pos(95, 5, -50) * Box(12, 22, 100)


def beam_skin():
    """In one piece over the tube between the two ducts, open behind."""
    W, K = D.WALL, D.MARK
    wide, deep, high, s = 2000 * K["opening"], 1000 * (W["front"] - W["back"]), 1000 * K["beam"], 0.8
    p = Box(wide, deep, high) - Pos(0, s, 0) * Box(wide - 2 * s, deep, high - 2 * s) - Box(wide + 2, 42, 77)
    return p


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
    """Under the lintel: holds the camera level, looking 30 degrees down."""
    p = Box(60, 40, 3, align=MIN) + Pos(0, -18, 0) * Rot(30, 0, 0) * Box(60, 3, 26, align=MIN)
    return drilled(p, [(-20, 10), (20, 10)], 4.5)


CUT = {
    "base-plate-lower": (lambda: base_plate(4, True), 1), "base-plate-upper": (lambda: base_plate(3, False), 1), "column": (column, 2), "carriage-plate": (carriage_plate, 2), "carriage-rib": (carriage_rib, 2), "carriage-shelf": (carriage_shelf, 2),
    "upper-arm": (lambda: link(1000 * D.UPPER, 52), 2), "forearm": (lambda: link(1000 * D.FORE, 42), 2), "end-plate-shoulder": (lambda: end_plate(86, 52, 110, 60), 4), "end-plate-elbow": (lambda: end_plate(80, 42, 100, 60), 8),
    "end-plate-wrist": (lambda: end_plate(64, 37, 90, 60), 4), "wheel-fork": (fork, 4), "yoke-plate": (yoke_plate, 4), "hand-plate": (hand_plate, 4), "top-beam": (top_beam, 1), "lintel-post": (lintel_post, 2),
}
PRINTED = {
    "palm": (palm, 2), "jaw": (jaw, 3), "jaw-with-ports": (jaw_with_ports, 1), "worm-housing": (worm_housing, 2), "wrist-housing": (wrist_housing, 2), "balancer-foot": (balancer_foot, 2), "base-cover-quarter": (base_cover, 4), "camera-bracket": (camera_bracket, 1),
    "duct-piece": (duct_piece, 13), "duct-piece-with-stops": (lambda: duct_piece(True), 1), "vault": (vault, 2),  # the mirror picture for the other side
    "beam-skin": (beam_skin, 1), "lintel-half": (lintel_half, 2), "steer-gear-18": (lambda: steer_gear(18), 4), "steer-gear-36": (lambda: steer_gear(36, bore=30), 4),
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
        shape.color = Color(*map(float, m.geom_rgba[g] if m.geom_matid[g] < 0 else m.mat_rgba[m.geom_matid[g]]))
        name = m.body(m.geom_bodyid[g]).name
        shape.label = f"{name}-{len(bodies.setdefault(name, []))}"
        bodies[name].append(shape)
    return Compound(label="demiurge-robot", children=[Compound(label=k, children=v) for k, v in bodies.items()])


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.step"):
        if old.stem not in (*CUT, *PRINTED, "robot"):
            old.unlink()  # a part that isn't in the design any more
    bad = []
    for kind, parts in (("cut", CUT), ("printed", PRINTED)):
        for name, (make, many) in parts.items():
            p = make()
            size = p.bounding_box().size
            fits = kind == "cut" or max(size) <= 256
            bad += [] if fits and p.is_valid and p.volume > 0 else [name]
            kg = p.volume / 1e9 * (2700 if kind == "cut" else 1270)
            print(f"{kind:8}{name:22}x{many}  {size.X:6.0f} x {size.Y:4.0f} x {size.Z:4.0f} mm  {kg:6.3f} kg each{'' if fits else '  TOO BIG for the printer'}")
            p.label = name
            export_step(p, str(OUT / f"{name}.step"), timestamp=WHEN)
    robot = whole()
    size = robot.bounding_box().size
    print(f"whole robot, folded: {size.X:.0f} x {size.Y:.0f} x {size.Z:.0f} mm, {len(robot.solids())} solids")
    export_step(robot, str(OUT / "robot.step"), timestamp=WHEN)
    print("wrong: " + ", ".join(bad) if bad else "all parts are valid solids, and every printed one fits a 256 mm cube")


if __name__ == "__main__":
    main()
