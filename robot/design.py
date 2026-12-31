"""Demiurge's household robot: every size, mass and motor in one place, and the MuJoCo model made from them. Not built. All computed.

    python robot/design.py            writes robot/robot.xml and prints what it weighs
    from design import text, IK, ...  what the tests, the reach check, the pictures and the CAD use

A low base on four steered wheels, two columns, and on each column a lift of its own with a flat arm: shoulder and elbow turn about upright axes, so
weight goes into bearings. What does carry weight locks by itself: a brake at the lift, a worm gear at the wrist, a screw in the jaws.
Seen from outside it is two upright slabs with a narrow slot between them, on a low block. One light stands in the slot.

Metres, kilograms, newtons, radians. x forward, y to its left, z up, the origin on the floor in the middle.
"""

import sys
from math import acos, atan2, cos, pi, sin
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- motors: RobStride's manuals of 2026 -----------------------------------------------------------------------------------------------------------
# N·m without a time limit turning, and standing still; N·m for a second; kg; friction when limp (no-load current x torque constant, computed)
MOTORS = {
    "EL05": dict(turning=1.8, still=1.1, peak=6.0, kg=0.242, drag=0.13, size=(0.046, 0.044)),
    "RS00": dict(turning=5.0, still=3.6, peak=14.0, kg=0.310, drag=0.74, size=(0.057, 0.051)),
    "RS02": dict(turning=6.0, still=6.0, peak=17.0, kg=0.405, drag=0.61, size=(0.0785, 0.0415)),
    "RS03": dict(turning=20.0, still=13.0, peak=60.0, kg=0.880, drag=1.42, size=(0.106, 0.055)),
    "RS04": dict(turning=35.0, still=28.5, peak=120.0, kg=1.420, drag=4.20, size=(0.120, 0.056)),
    "RS06": dict(turning=11.0, still=8.0, peak=36.0, kg=0.621, drag=1.07, size=(0.088, 0.049)),
}

# --- the body --------------------------------------------------------------------------------------------------------------------------------------
BASE = dict(half=0.26, corner=0.04, low=0.04, high=0.19)
WHEEL = dict(radius=0.0625, width=0.035, at=0.195, speed=0.6)  # at: the pivots, forward and aside of the middle
COLUMN = dict(x=-0.075, y=0.20, deep=0.080, wide=0.040, wall=0.003, low=0.05, high=1.84)
RAIL = dict(high=0.015, wide=0.015, total=0.028, blocks=0.10, block=0.0614)  # HGR15: rail, rail with block, distance of the two blocks, length of one
LIFT = dict(low=0.29, high=1.905, speed=0.35, pulley=0.0159, press=120.0, drag=8.0)  # of the middle of the upper arm; press: N, the most the motor adds; drag: guess
BALANCE = 7.5 * 9.81  # N, what the bought spring balancer pulls up with: the arm and half of 3 kg
BRAKE = 2.0 / LIFT["pulley"]  # N at the belt: a 2 N·m brake that holds when it has no current
SHOULDER = dict(x=0.05, y=0.20)
# the covers: printed skins with ribs. A wall beside each column makes one slab with it; the vault behind it hides the balancers
WALL = dict(back=-0.115, front=-0.035, inner=0.014, outer=0.172, low=0.193, piece=0.235, pieces=7, skin=0.0008)
VAULT = dict(x=-0.183, z=0.295, radius=0.075, outer=0.220, balancer=0.165)  # half a circle seen from the side; balancer: how far aside its middle is
LIGHT = dict(low=0.95, high=1.70, wide=0.006, deep=0.006, sunk=0.014)  # the only display, seen from in front and from behind; sunk: how far inside the slot
STOP = dict(y=0.118, z=1.10)  # the emergency stop, on the back of the left slab, away from the arms
RAISE = 0.155  # the middle of the two blocks is so far below the middle of the upper arm

# --- an arm ----------------------------------------------------------------------------------------------------------------------------------------
UPPER, FORE = 0.40, 0.35  # shoulder to elbow, elbow to wrist
DROP = 0.07  # the wrist's bending axis lies so far below the middle of the upper arm; the forearm passes above the upper arm
GRIP = 0.21  # from that axis to the middle of the grip
OPEN = 0.055  # how far each jaw goes from the middle
JAW_SPEED = 0.03  # m/s, each jaw: a Tr8 x 2 screw at 900 turns a minute
WORM = dict(ratio=30, good=0.36, wheel=0.045, worm=0.025)  # good: share of the motor's work that arrives (computed in structure.py for a friction of 0.10, a guess)

# joint: motor, range, stiffness and damping of the position loop, armature (guess), what the joint gives for seconds
JOINTS = {
    "shoulder": dict(motor="RS06", range=(-2.35, 2.35), kp=900, kv=60, armature=0.020, most=30.0),
    "elbow": dict(motor="RS06", range=(-2.80, 2.80), kp=600, kv=35, armature=0.020, most=30.0),
    "yaw": dict(motor="EL05", range=(-3.00, 3.00), kp=120, kv=5, armature=0.005, most=5.0),
    "bend": dict(motor="EL05", range=(-1.75, 0.70), kp=900, kv=40, armature=0.050, most=20.0),  # through the worm gear; 0 is level, up is positive
    "roll": dict(motor="EL05", range=(-3.10, 3.10), kp=80, kv=3, armature=0.005, most=5.0),
}
SPEED = dict(shoulder=1.5, elbow=1.8, yaw=2.5, bend=1.3, roll=2.5, lift=LIFT["speed"])  # rad/s, m/s
SIDES = {"left": 1, "right": -1}

# --- what it weighs: (part, kg, how many, where the number comes from) -----------------------------------------------------------------------------
MASS = {
    "base": [
        ("frame: two cut plates 4.0, posts 0.4, printed shell 1.8", 6.2, 1, "computed by cad.py, posts a guess"),
        ("battery 48 V 20 Ah, LiFePO4", 9.5, 1, "guess: packs on sale give 6 to 16 kg"),
        ("computer, power board, wiring, stop button", 2.5, 1, "guess"),
        ("lift motor", 0.242, 2, "maker"),
        ("brake, pulley, shaft", 0.55, 2, "guess"),
        ("steel plate, 5 mm", 3.2, 1, "chosen, for doors"),
    ],
    "balancer": [("spring balancer 6 to 8 kg", 2.28, 2, "shop")],
    "column": [
        ("aluminium tube 80 x 40 x 3", 3.30, 2, "computed, 1.79 m"),
        ("rail HGR15", 2.60, 2, "computed, 1.45 kg a metre"),
        ("belt, idler, cable chain", 0.45, 2, "guess"),
    ],
    "covers": [
        ("wall beside a column, 7 pieces", 0.80, 2, "0.76 computed by cad.py, the rest screws"),
        ("half of the vault", 0.12, 2, "0.09 computed by cad.py, the rest screws"),
        ("black web in the slot, light", 0.12, 1, "guess"),
    ],
    "top": [("cross beam, camera, laser scanner's cable", 0.90, 1, "guess")],
    "wheel module": [
        ("drive motor RS00", 0.310, 4, "maker"),
        ("steering motor EL05", 0.242, 4, "maker"),
        ("fork, bearing", 0.30, 4, "guess"),
        ("wheel and tyre", 0.25, 4, "guess"),
    ],
    "carriage": [
        ("shoulder motor RS06", 0.621, 2, "maker"),
        ("2 blocks, plate, bracket, bearings", 1.18, 2, "computed from cut plates; bearings from lists"),
    ],
    "upper": [("tube 60 x 40 x 2, end plates with bearing seats", 0.77, 2, "computed")],
    "fore": [
        ("elbow motor RS06", 0.621, 2, "maker"),
        ("wrist motor EL05", 0.242, 2, "maker"),
        ("tube 60 x 40 x 2, end plates, bearings, wires", 0.86, 2, "computed"),
    ],
    "yoke": [("bending motor EL05", 0.242, 2, "maker"), ("worm 0.12, worm wheel 0.22, plates, bearings", 0.55, 2, "gears from the maker, rest guess")],
    "hand": [("fork, turning motor EL05, collar", 0.352, 2, "maker, rest guess")],
    "palm": [("screw, rods, gear motor, printed housing", 0.47, 2, "guess")],
    "finger": [("jaw with soft pad", 0.055, 4, "guess")],
}
one = lambda k: sum(kg for _, kg, _, _ in MASS[k])
every = lambda k: sum(kg * n for _, kg, n, _ in MASS[k])
ON_LIFT = one("carriage") + one("upper") + one("fore") + one("yoke") + one("hand") + one("palm") + 2 * one("finger")  # what hangs on one lift
HAND_KG = one("hand") + one("palm") + 2 * one("finger")  # beyond the bending axis
HAND_AT = (0.07 * 0.030 + 0.282 * 0.088 + one("palm") * 0.130 + 2 * one("finger") * 0.180) / HAND_KG  # and how far beyond

# chalk and concrete: printed or painted, matt. Black moves. Metal is bare where something slides. Ochre only where a hand touches
CHALK, CONCRETE, METAL, RUBBER = "0.90 0.885 0.85 1", "0.60 0.585 0.555 1", "0.66 0.67 0.68 1", "0.06 0.06 0.06 1"
BLACK, SOOT, OCHRE, SEAM = "0.085 0.085 0.09 1", "0.135 0.135 0.14 1", "0.76 0.55 0.20 1", "0.66 0.645 0.61 1"
RED, YELLOW, WARM = "0.78 0.07 0.05 1", "0.97 0.80 0.08 1", "1 0.62 0.36 1"
ASSETS = f'<material name="own-light" rgba="{WARM}" emission="0.8" specular="0"/>'
n = lambda *v: " ".join(f"{x:.5g}" for x in np.ravel(v))


# --- where things are ------------------------------------------------------------------------------------------------------------------------------
def FK(s, lift, q):
    """The middle of the grip and the way the hand points, in the robot's frame. q: shoulder, elbow, yaw, bend, roll."""
    q1, q2, q3, bend = q[:4]
    a, b, c = q1, q1 + q2, q1 + q2 + q3
    w = np.array([SHOULDER["x"] + UPPER * cos(a) + FORE * cos(b), SIDES[s] * SHOULDER["y"] + UPPER * sin(a) + FORE * sin(b), lift - DROP])
    d = np.array([cos(bend) * cos(c), cos(bend) * sin(c), sin(bend)])
    return w + GRIP * d, d


wrap = lambda a: atan2(sin(a), cos(a))


def IK(s, p, heading, bend, roll=0.0):
    """Every way to bring the middle of the grip to p with the hand pointing along `heading` (about the upright axis) and up by `bend`: [(lift, q)]. Exact."""
    x, y, z = p
    wx, wy = x - GRIP * cos(bend) * cos(heading) - SHOULDER["x"], y - GRIP * cos(bend) * sin(heading) - SIDES[s] * SHOULDER["y"]
    lift = z - GRIP * sin(bend) + DROP
    c = (wx * wx + wy * wy - UPPER**2 - FORE**2) / (2 * UPPER * FORE)
    if abs(c) > 1 or not LIFT["low"] <= lift <= LIFT["high"]:
        return []
    out = []
    for q2 in (acos(c), -acos(c)):
        q1 = wrap(atan2(wy, wx) - atan2(FORE * sin(q2), UPPER + FORE * cos(q2)))
        q3 = wrap(heading - q1 - q2)
        q = np.array([q1, q2, q3, bend, roll])
        if all(lo <= v <= hi for v, (lo, hi) in zip(q, (j["range"] for j in JOINTS.values()))):
            out.append((lift, q))
    return out


def wheels(v, u, w, now):
    """How far each fork turns and how fast each wheel rolls for the base to go v forward, u to its left and turn by w. Front left, front right, rear left, rear right."""
    turn, roll = np.array(now, float), np.zeros(4)
    for k, (sx, sy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
        a, b = v - w * sy * WHEEL["at"], u + w * sx * WHEEL["at"]
        if a * a + b * b < 1e-8:
            continue
        t = atan2(b, a) + pi * np.arange(-3, 4)
        t = t[np.abs(t) <= 3.5]
        best = t[np.abs(t - now[k]).argmin()]
        turn[k], roll[k] = best, (a * cos(best) + b * sin(best)) / WHEEL["radius"] * max(0.0, cos(best - now[k])) ** 2
    return turn, roll


FOLDED = dict(left=(0.74, (-1.50, 2.72, -2.79, 0.0, 1.571)), right=(0.46, (1.50, -2.72, 2.79, 0.0, -1.571)))  # lift and joints as it drives


# --- the model -------------------------------------------------------------------------------------------------------------------------------------
def box(cls, lo, hi, kg=0.0, colour=CHALK, more=""):
    lo, hi = np.array(lo, float), np.array(hi, float)
    return f'<geom class="{cls}" type="box" pos="{n((lo + hi) / 2)}" size="{n((hi - lo) / 2)}" mass="{kg:.4g}" rgba="{colour}" {more}/>'


def rod(cls, a, b, r, kg=0.0, colour=BLACK, more=""):
    return f'<geom class="{cls}" type="cylinder" fromto="{n(a)} {n(b)}" size="{r}" mass="{kg:.4g}" rgba="{colour}" {more}/>'


def arm(s):
    """One arm on its lift. The right one is the mirror picture: y turns round, the joints keep their axes."""
    o = SIDES[s]
    c, up, me = "own-body", f"own-{s}-upper", f"own-{s}"
    J = lambda k, axis: (f'<joint name="{s}-{k}" axis="{axis}" range="{n(JOINTS[k]["range"])}" armature="{JOINTS[k]["armature"]}" damping="0.3" '
                         f'frictionloss="{MOTORS[JOINTS[k]["motor"]]["drag"] if k != "bend" else 1.0}"/>')
    x0 = COLUMN["x"] + COLUMN["deep"] / 2 + RAIL["total"] - SHOULDER["x"]  # the front of the blocks, seen from the shoulder
    t = 0.020
    finger = lambda f, w: f'''<body name="{s}-finger-{f}"><joint name="{s}-finger-{f}" type="slide" axis="0 {w} 0" range="0 {OPEN}" armature="0.05" damping="4" frictionloss="1"/>
              {box(f"own-pad-{s}", (.147, min(0, w * .012), -.011), (.172, max(0, w * .012), .011), one("finger") * .5, SOOT)}
              {box(f"own-pad-{s}", (.172, min(0, w * .009), -.010), (.225, max(0, w * .009), .010), one("finger") * .5, OCHRE)}</body>'''
    return f'''<body name="{s}-carriage" pos="{n(SHOULDER["x"], o * SHOULDER["y"], LIFT["low"])}">
      <joint name="{s}-lift" type="slide" axis="0 0 1" range="0 {LIFT["high"] - LIFT["low"]:.4g}" armature="1.5" damping="20" frictionloss="{LIFT["drag"]}"/>
      {box(c, (x0, -.045, -RAISE - .085), (x0 + .008, .045, -.060), one("carriage") * .22, SOOT)}
      {box("own-seen", (x0 - .022, -.017, -RAISE - .081), (x0, .017, -RAISE - .019), one("carriage") * .08, METAL)}
      {box("own-seen", (x0 - .022, -.017, -RAISE + .019), (x0, .017, -RAISE + .081), one("carriage") * .08, METAL)}
      {box(c, (x0 + .008, -.040, -.090), (-.005, -.030, -.026), one("carriage") * .06, SOOT)}
      {box(c, (x0 + .008, .030, -.090), (-.005, .040, -.026), one("carriage") * .06, SOOT)}
      {rod(c, (0, 0, -.074), (0, 0, -.024), .044, one("carriage") * .5, SOOT)}
      <body name="{s}-upper">{J("shoulder", "0 0 1")}
        {rod(up, (0, 0, -t), (0, 0, t), .043, one("upper") * .22, BLACK)}
        {box(up, (0, -.033, -t), (UPPER, .033, t), one("upper") * .58, BLACK)}
        {rod(up, (UPPER, 0, -t), (UPPER, 0, t), .040, one("upper") * .20, BLACK)}
        <body name="{s}-fore" pos="{UPPER} 0 0">{J("elbow", "0 0 1")}
          {rod(me, (0, 0, .023), (0, 0, .073), .044, .621 + one("fore") * .10, SOOT)}
          {box(me, (.010, -.030, .026), (FORE, .030, .070), one("fore") * .31, BLACK)}
          {rod(me, (FORE, 0, .023), (FORE, 0, .073), .032, .242 + one("fore") * .09, SOOT)}
          <body name="{s}-yoke" pos="{FORE} 0 0">{J("yaw", "0 0 1")}
            {rod(me, (0, 0, .006), (0, 0, .020), .032, .06, SOOT)}
            {rod(me, (-.035, 0, -.040), (-.035, 0, .004), .023, .242, SOOT)}
            {box(me, (-.053, -.034, -.095), (.020, .034, -.045), one("yoke") - .302, SOOT)}
            <body name="{s}-hand" pos="0 0 {-DROP}">{J("bend", "0 -1 0")}
              {box(me, (-.012, -.041, -.016), (.062, -.035, .016), .035, SOOT)}
              {box(me, (-.012, .035, -.016), (.062, .041, .016), .035, SOOT)}
              {rod(me, (.062, 0, 0), (.108, 0, 0), .024, .282, SOOT)}
              <body name="{s}-palm">{J("roll", "1 0 0")}
                {box(me, (.112, -.070, -.018), (.147, .070, .018), one("palm") * .6, BLACK)}
                {rod(me, (.128, -.045, .029), (.128, .045, .029), .0125, one("palm") * .4, METAL)}
                <site name="{s}-grip" pos="{GRIP} 0 0" size=".004" rgba="0 0 0 0"/>
                {finger("a", 1)}
                {finger("b", -1)}
              </body>
            </body>
          </body>
        </body>
      </body>
    </body>'''


# what may touch what, as bits. 1, 2 and 4 are the scene's (loose, standing, doors), as in York Kang's flat, so that both robots fit into it
BITS = dict(body=(32, 7), left=(8, 7 | 16 | 32 | 64 | 128), right=(16, 7 | 32 | 64 | 128), left_upper=(64, 7 | 32 | 128), right_upper=(128, 7 | 32))


def parts():
    """The three pieces of MuJoCo's file: defaults, the robot's body, motors."""
    B, W, C = BASE, WHEEL, COLUMN
    cls = lambda name, bits, more="": f'<default class="own-{name}"><geom group="1" contype="{bits[0]}" conaffinity="{bits[1]}" friction=".8" {more}/></default>'
    pad = 'priority="1" condim="4" solimp=".95 .9995 .001"'
    defaults = "\n    ".join([
        cls("body", BITS["body"]), cls("left", BITS["left"]), cls("right", BITS["right"]), cls("left-upper", BITS["left_upper"]), cls("right-upper", BITS["right_upper"]),
        cls("pad-left", BITS["left"], pad).replace('".8"', '"1 .01 .001"'), cls("pad-right", BITS["right"], pad).replace('".8"', '"1 .01 .001"'),
        cls("wheel", BITS["body"], 'priority="1" condim="4" solref=".01 1"').replace('".8"', '".9 .005 .001"'), cls("seen", (0, 0))])
    h, k = B["half"], B["corner"]
    w, v, l, top = WALL, VAULT, LIGHT, C["high"]
    lean = 0.5236  # the camera looks 30 degrees down
    base = [
        box("own-body", (-h, -h + k, .075), (h, h - k, B["high"]), 0, CONCRETE), box("own-body", (-h + k, -h, .0752), (h - k, h, B["high"] - .0002), 0, CONCRETE),
        *(rod("own-body", (x, y, .0754), (x, y, B["high"] - .0004), k, 0, CONCRETE) for x in (k - h, h - k) for y in (k - h, h - k)),
        box("own-body", (-.17, -.12, B["low"]), (.17, .12, .080), 0, BLACK),
        box("own-seen", (-.20, -.13, .050), (.02, .13, .175), 9.5, BLACK),  # battery, a little to the back
        box("own-seen", (.03, -.10, .080), (.17, .10, .160), 2.5, BLACK),  # computer and power
        box("own-seen", (-.17, -.12, B["low"]), (.17, .12, .045), MASS["base"][5][1], BLACK),  # steel, 5 mm
        box("own-seen", (-h + .01, -h + .05, .060), (h - .01, h - .05, .185), MASS["base"][0][1], BLACK),  # frame
        box("own-seen", (-.12, -.25, .080), (-.03, .25, .140), 2 * (.242 + .55), BLACK),  # lift motors and brakes
        box("own-seen", (.20, -.16, .150), (h + .0005, .16, .172), 0, BLACK),  # the laser scanner looks out of this low slot
        box("own-body", (w["back"] + .002, -C["y"] + C["wide"] / 2, top - .077), (w["back"] + .042, C["y"] - C["wide"] / 2, top - .002), .90, BLACK),  # top beam, inside the walls
        box("own-seen", (-.078, -w["inner"], w["low"]), (-.072, w["inner"], top - .002), .04, BLACK),  # the web that closes the slot
        *(box("own-seen", (x, -l["wide"] / 2, l["low"]), (x + l["deep"], l["wide"] / 2, l["high"]), .04, WARM, 'material="own-light"') for x in (w["back"] + l["sunk"], w["front"] - l["sunk"] - l["deep"])),
        f'<geom class="own-seen" type="box" pos="{n(w["front"] - .015 * cos(lean), 0, top - .055 + .015 * sin(lean))}" size=".015 .0125 .045" xyaxes="{n(cos(lean), 0, -sin(lean), 0, 1, 0)}" mass="0" rgba="{BLACK}"/>',  # depth camera, upright
        f'<camera name="own-eyes" pos="{n(w["front"], 0, top - .055)}" xyaxes="{n(0, -1, 0, sin(lean), 0, cos(lean))}" fovy="90"/>',
        # emergency stop: red on yellow, with an ochre collar
        rod("own-seen", (w["back"], STOP["y"], STOP["z"]), (w["back"] - .003, STOP["y"], STOP["z"]), .036, 0, YELLOW),
        rod("own-seen", (w["back"], STOP["y"], STOP["z"]), (w["back"] - .016, STOP["y"], STOP["z"]), .022, 0, OCHRE),
        rod("own-body", (w["back"], STOP["y"], STOP["z"]), (w["back"] - .032, STOP["y"], STOP["z"]), .018, 0, RED),
    ]
    for s, o in SIDES.items():
        y = o * C["y"]
        across = lambda x0, y0, z0, x1, y1, z1: ((x0, min(o * y0, o * y1), z0), (x1, max(o * y0, o * y1), z1))  # y counted from the middle outwards
        base += [
            box("own-body", (C["x"] - C["deep"] / 2, y - C["wide"] / 2, C["low"]), (C["x"] + C["deep"] / 2, y + C["wide"] / 2, top), one("column") - 2.6, CHALK),
            box("own-body", (C["x"] + C["deep"] / 2, y - .0075, C["low"]), (C["x"] + C["deep"] / 2 + .015, y + .0075, top - .005), 2.6, METAL),
            box("own-body", *across(w["back"], w["inner"], w["low"], w["front"], w["outer"], w["low"] + w["pieces"] * w["piece"]), MASS["covers"][0][1], CHALK),
            box("own-seen", *across(w["back"], w["outer"], w["low"], w["back"] + .003, C["y"] - C["wide"] / 2, top), 0, CHALK),  # closes the slit beside the column at the back
            *(box("own-seen", *across(w["back"] - .0003, w["inner"] - .0003, z - .001, w["front"] + .0003, w["outer"] - .001, z + .001), 0, SEAM) for z in w["low"] + w["piece"] * np.arange(1, w["pieces"])),
            rod("own-body", (v["x"], o * w["inner"], v["z"]), (v["x"], o * v["outer"], v["z"]), v["radius"], MASS["covers"][1][1] / 2, CONCRETE),
            box("own-body", *across(v["x"] - v["radius"], w["inner"], B["high"], v["x"] + v["radius"] - .0003, v["outer"] - .0003, v["z"]), MASS["covers"][1][1] / 2, CONCRETE),
            rod("own-seen", (v["x"], o * v["balancer"] - .045, v["z"]), (v["x"], o * v["balancer"] + .045, v["z"]), .070, one("balancer"), BLACK)]
    corners = {"front-left": (1, 1), "front-right": (1, -1), "rear-left": (-1, 1), "rear-right": (-1, -1)}
    for name, (sx, sy) in corners.items():
        r, half = W["radius"], W["width"] / 2
        base.append(f'''<body name="own-{name}" pos="{n(sx * W["at"], sy * W["at"], r)}"><joint name="{name}-steer" axis="0 0 1" range="-3.6 3.6" armature=".02" damping=".2" frictionloss=".13"/>
        {box("own-seen", (-.03, -.03, r + .006), (.03, .03, r + .055), .242 + .30, BLACK)}
        <body name="own-{name}-wheel"><joint name="{name}-wheel" axis="0 1 0" armature=".02" damping=".03" frictionloss=".2"/>
          {rod("own-wheel", (0, -half, 0), (0, half, 0), r, .56, RUBBER)}{rod("own-seen", (0, -half - .001, 0), (0, half + .001, 0), r * .72, 0, SOOT)}</body></body>''')
    body = '<body name="own-robot"><freejoint name="own-robot"/>\n      ' + "\n      ".join(base) + "\n    " + arm("left") + "\n    " + arm("right") + "\n    </body>"
    act = [f'<velocity name="{k}-wheel" joint="{k}-wheel" kv="8" ctrlrange="-30 30" forcerange="-{MOTORS["RS00"]["peak"]} {MOTORS["RS00"]["peak"]}"/>' for k in corners]
    act += [f'<position name="{k}-steer" joint="{k}-steer" kp="60" kv="3" ctrlrange="-3.6 3.6" forcerange="-{MOTORS["EL05"]["peak"]} {MOTORS["EL05"]["peak"]}"/>' for k in corners]
    for s in SIDES:
        act.append(f'<position name="{s}-lift" joint="{s}-lift" kp="25000" kv="900" ctrlrange="-.05 {LIFT["high"] - LIFT["low"] + .05:.4g}" forcerange="-{LIFT["press"]} {LIFT["press"]}"/>')
        act += [f'<position name="{s}-{k}" joint="{s}-{k}" kp="{j["kp"]}" kv="{j["kv"]}" ctrlrange="{j["range"][0] - .3:.4g} {j["range"][1] + .3:.4g}" forcerange="-{j["most"]} {j["most"]}"/>' for k, j in JOINTS.items()]
        act += [f'<position name="{s}-finger-{f}" joint="{s}-finger-{f}" kp="9000" kv="90" ctrlrange="-.02 {OPEN}" forcerange="-80 80"/>' for f in "ab"]
        act.append(f'<motor name="{s}-balancer" joint="{s}-lift" ctrlrange="0 {BALANCE + 10:.4g}"/>')
    return defaults, body, "\n    ".join(act)


OPTIONS = '<option timestep="0.002" integrator="implicitfast" cone="elliptic" impratio="10"/>'


def text(world="", floor=True):
    """The whole file. world: what else stands in it."""
    d, b, a = parts()
    ground = '<geom name="floor" type="plane" size="0 0 1" contype="2" conaffinity="0" friction=".8"/>' if floor else ""
    return f'''<!-- written by design.py: change it there -->
<mujoco model="demiurge">
  <compiler angle="radian" autolimits="true"/>
  {OPTIONS}
  <default>
    {d}
  </default>
  <asset>{ASSETS}</asset>
  <worldbody>
    {ground}{world}
    {b}
  </worldbody>
  <actuator>
    {a}
  </actuator>
</mujoco>
'''


def weights():
    print("What it weighs, kg")
    for k, rows in MASS.items():
        print(f"  {k:13}{every(k):6.2f}   " + "; ".join(f"{p} {m:g}" + (f" x {c}" if c > 1 else "") for p, m, c, _ in rows))
    print(f"  {'together':13}{sum(map(every, MASS)):6.2f}")
    print(f"  on each lift {ON_LIFT:.2f}, of it beyond the wrist {HAND_KG:.2f}. The balancer is set to {BALANCE / 9.81:.1f}")


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    (HERE / "robot.xml").write_text(text())
    weights()
    try:
        import mujoco

        m = mujoco.MjModel.from_xml_path(str(HERE / "robot.xml"))
        print(f"  the model weighs {m.body_mass.sum():.2f} kg and has {m.nu} motors with the two balancers")
    except ImportError:
        print("  (mujoco isn't installed, so the file wasn't loaded)")
