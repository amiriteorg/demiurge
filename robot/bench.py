"""The same tests for our design and for York Kang's robot. Simulated only: nothing here was measured.

    MMPGA=/path/to/mmpga python robot/bench.py              all tests, both robots, both time steps: writes results.json and prints the table
    ... bench.py --only torque,door --robot ours --half     some of them

What each test does and what passes is in REQUIREMENTS.md, FORECAST.md and, for the second round, FORECAST-2.md. Each was committed before its first run.
"""

import argparse
import json
from math import cos, pi, radians, sin
from pathlib import Path

import mujoco
import numpy as np

import bodies as B

HERE = Path(__file__).resolve().parent
G = 9.81
KINDS = dict(ours=B.Ours, york=B.Yorks)
sign = lambda s: 1 if s == "left" else -1
solid = lambda lo, hi, name="", more="": (
    f'<geom {f"""name="{name}" """ if name else ""}type="box" pos="{" ".join(f"{(a + b) / 2:.5g}" for a, b in zip(lo, hi))}" size="{" ".join(f"{(b - a) / 2:.5g}" for a, b in zip(lo, hi))}" '
    f'contype="2" conaffinity="0" friction=".8" rgba=".80 .78 .74 1" {more}/>')


class Wheels:
    """How hard the wheels press, as the mean of 0.1 s. At single moments a wheel that slides on a hard floor jumps clear by hundredths of a millimetre and
    reads nothing: that isn't tipping."""

    def __init__(self, r):
        self.sum, self.n, self.many, self.least, self.lifted = 0.0, 0, round(.1 / r.dt), 1e9, 0

    def __call__(self, r):
        self.sum, self.n = self.sum + r.on_wheels(), self.n + 1
        if self.n < self.many:
            return False
        mean = self.sum / self.n
        self.sum, self.n = 0.0, 0
        self.least, self.lifted = min(self.least, float(mean.min())), int((mean < 1).sum())
        return True


def turned(heading, down, roll=0.0):
    """The hand as a matrix: pointing along `heading`, down by `down`, turned about its own axis. x: the way it points, y: from jaw to jaw."""
    h, b = heading, -down
    x = np.array([cos(b) * cos(h), cos(b) * sin(h), sin(b)])
    y0 = np.array([-sin(h), cos(h), 0.0])
    y = cos(roll) * y0 + sin(roll) * np.cross(x, y0)
    return np.c_[x, y, np.cross(x, y)]


# --- 4 and 12: places ------------------------------------------------------------------------------------------------------------------------------
def worktop(front, cupboard=True):
    """91 cm high, 60 deep, 4 thick, with cabinets under it, and a cupboard 38 cm above it whose one shelf board lies at 1.80 m."""
    w = 0.8
    out = solid((front, -w, 0.10), (front + .60, w, .91)) + solid((front + .05, -w, 0), (front + .60, w, .10)) + solid((front + .60, -w, 0), (front + .65, w, 2.4))
    if cupboard:
        c = front + .25  # its front: 35 cm deep. Its doors stand open, straight out, one on each side of 80 cm
        out += solid((c, -w, 1.29), (front + .60, w, 1.31)) + solid((c, -w, 1.782), (front + .60, w, 1.80)) + solid((c, -w, 2.20), (front + .60, w, 2.22))
        out += solid((c, -.42, 1.29), (front + .60, -.40, 2.2)) + solid((c, .40, 1.29), (front + .60, .42, 2.2))
    return out


def dishwasher(near):
    """Its open door lies 20 cm high from `near`; the rack on it has walls to 40 cm, 53 cm wide and 55 deep."""
    a, b = near + .05, near + .60
    rack = solid((a, -.265, .22), (b, .265, .23)) + solid((a, -.265, .23), (a + .01, .265, .40)) + solid((b - .01, -.265, .23), (b, .265, .40))
    rack += solid((a, -.265, .23), (b, -.255, .40)) + solid((a, .255, .23), (b, .265, .40))
    return solid((near, -.30, .14), (near + .68, .30, .20)) + rack + solid((near + .68, -.9, 0), (near + 1.28, .9, .91))


def washer(front):
    """A round opening of 30 cm, 50 cm above the floor, as sixteen boxes round it, and a drum of 48 cm behind it. Its door stands open to the side."""
    out = ""
    for k in range(16):
        a = 2 * pi * k / 16
        y, z = (.15 + .08) * cos(a), .50 + (.15 + .08) * sin(a)
        out += f'<geom type="box" pos="{front + .04} {y} {z}" size=".04 .08 .05" euler="{a} 0 0" contype="2" conaffinity="0"/>'
        y, z = (.24 + .02) * cos(a), .50 + (.24 + .02) * sin(a)
        out += f'<geom type="box" pos="{front + .26} {y} {z}" size=".18 .02 .055" euler="{a} 0 0" contype="2" conaffinity="0"/>'
    return out + solid((front, -.30, .76), (front + .6, .30, .85)) + solid((front, -.30, 0), (front + .6, .30, .24)) + solid((front, -.30, .24), (front + .08, -.29, .76)) + solid((front, .29, .24), (front + .08, .30, .76))


def basket(near):
    """60 wide, 40 deep, 27 cm high, walls 1 cm."""
    a, b = near + .02, near + .42
    return solid((a, -.30, 0), (b, .30, .01)) + solid((a, -.30, 0), (a + .01, .30, .27)) + solid((b - .01, -.30, 0), (b, .30, .27)) + solid((a, -.30, 0), (b, -.29, .27)) + solid((a, .29, 0), (b, .30, .27))


LEVEL = [turned(h, radians(d), r) for d in (0, 5, -5, -10, 10, 20, 30, 45) for h in np.radians((0, 20, -20, 40, -40)) for r in (0, pi / 2)]
DOWN = [turned(h, radians(d), r) for d in (90, 80, 70, 60) for h in np.radians((0, 30, -30, 60, -60, 90, -90)) for r in (0, pi / 4, pi / 2, -pi / 4)]
ANY = LEVEL + [turned(h, radians(d), r) for d in (60, 75, 90) for h in np.radians((0, 30, -30, 60, -60)) for r in (0, pi / 2)]


def reached(r, p, turns, other=None):
    """The first way to have the middle of a grip at p without touching anything, the robot standing with its front at x = 0 and up to 40 cm aside."""
    for R in turns:
        for aside in (0, .1, -.1, .2, -.2, .3, -.3, .4, -.4):
            for s in B.SIDES:
                here = np.array(p) + (r.front, aside, 0)
                for way in r.ways(s, here, R):
                    r.place(-r.front, -aside, 0)
                    out = "left" if s == "right" else "right"
                    for rest in away(r, out, way):
                        r.pose({s: way, out: rest}, now=True)
                        if not r.touches():
                            return dict(ok=True, arm=s, aside=aside, down=round(-np.degrees(np.arcsin(R[2, 0]))), lift=round(float(way[0]), 2), way=[float(way[0]), [float(x) for x in way[1]]], rest=[float(rest[0]), [float(x) for x in rest[1]]])
    return dict(ok=False)


def away(r, s, busy):
    """Where the other arm may wait: folded, and if it has a lift of its own, at some other height."""
    lift, q = r.folded[s]
    if r.name == "york":
        return [(busy[0], q)]
    return [(z, q) for z in (busy[0] - .35, busy[0] + .35, busy[0] - .55, busy[0] + .55, busy[0] - .8, busy[0] + .8) if B.D.LIFT["low"] <= z <= B.D.LIFT["high"]]


def places(kind, half):
    jobs = {
        "4a floor, 10 cm": ("", (.10, 0, .015), DOWN + LEVEL), "4a floor, 40 cm": ("", (.40, 0, .015), DOWN + LEVEL),
        "4b worktop": (worktop(.02), (.02 + .50, 0, .99), ANY), "4c shelf 1.80 m": (worktop(.02), (.02 + .25 + .10, 0, 1.85), ANY),
        "4d dishwasher, 20 cm": (dishwasher(.02), (.20, 0, .33), DOWN), "4d dishwasher, 55 cm": (dishwasher(.02), (.55, 0, .33), DOWN),
        "4e washing machine": (washer(.02), (.02 + .30, 0, .40), ANY), "4f basket": (basket(0), (.02 + .20, 0, .05), DOWN),
    }
    out = {}
    for name, (world, p, turns) in jobs.items():
        out[name] = reached(KINDS[kind](world, half), p, turns)
    return out


def two_hands(kind, half):
    """Both hands 10 cm apart in front of the body; then one 50 cm higher than the other."""
    r = KINDS[kind](half=half)
    out = {}
    for name, (dz, dy) in {"12 hands 10 cm apart": (0, .05), "12 one 50 cm higher": (.25, .15)}.items():
        found = False
        for x in (.30, .40, .50):
            for z in (1.0, .8, 1.2):
                for h in np.radians((0, 30, 60, 80)):
                    for d in (0, 30, 60, 90):
                        L = r.ways("left", (r.front + x, dy, z + dz), turned(-h, radians(d), pi / 2 if not dz else 0))
                        for a in L if not found else []:
                            for b in r.ways("right", (r.front + x, -dy, z - dz), turned(h, radians(d), pi / 2 if not dz else 0)):
                                if r.name == "york" and abs(a[0] - b[0]) > 1e-6:
                                    continue
                                r.pose(dict(left=a, right=b), now=True)
                                if not r.touches():
                                    found = True
                                    break
                            if found:
                                break
        out[name] = dict(ok=found)
    return out


# --- 5 and 6: heat ---------------------------------------------------------------------------------------------------------------------------------
def torque(kind, half):
    out = {}
    # 3 kg in the left hand, 60 cm straight ahead of its shoulder, hand level, any height between 0.7 and 1.2 m
    r = KINDS[kind](half=half, loads=dict(left=3.0))
    best = None
    for z in (.7, .8, .9, 1.0, 1.1, 1.2):
        for h in np.radians((0, 30, -30, 60, -60)):
            for roll in (0, pi / 2):
                p = (*(r.shoulder["left"] + (.60, 0)), z)
                for way in r.ways("left", p, turned(h, 0, roll)):
                    if rest(r, dict(left=way)) is None:
                        continue
                    sh = r.shares("left")
                    top = max(v for k, v in sh.items() if "moving" not in k)
                    if best is None or top < best[0]:
                        best = top, sh, way, r.still("left")
    out["5 3 kg, one hand"] = dict(share=best[0], shares=best[1], still=best[3], lift=float(best[2][0]))
    # and the same held for five seconds by the motors themselves: is the arithmetic what the simulator does?
    r = KINDS[kind](half=half, loads=dict(left=3.0))
    rest(r, dict(left=best[2]))
    a = r.grip("left")
    r.run(5)
    gives = {}
    for j, name in r.joints("left").items():
        dof = r.m.joint(name).dofadr[0]
        i = r.act[name]
        gives[j] = float(r.d.actuator_force[i] + r.d.qfrc_applied[dof])
    out["5 held 5 s"] = dict(gives=gives, sank_mm=1000 * float(a[2] - r.grip("left")[2]))
    # 5 kg in each hand, 30 cm ahead of the shoulders, 0.9 m high, 36 cm apart, the hand as it likes
    r = KINDS[kind](half=half, loads=dict(left=5.0, right=5.0))
    best = None
    for h in np.radians((0, 30, -30, 60, -60, 90, -90)):
        for d in (0, 30, 60, 90):
            for z in (.9,):
                L = r.ways("left", (r.shoulder["left"][0] + .30, .18, z), turned(h, radians(d)))
                for a in L:
                    b = (a[0], np.array(a[1]) * mirror(r))
                    r.pose(dict(left=a, right=b), now=True)
                    if r.touches():
                        continue
                    sh = r.shares("left")
                    top = max(v for k, v in sh.items() if "moving" not in k)
                    if best is None or top < best[0]:
                        best = top, sh, d
    out["6 10 kg, two hands"] = dict(share=best[0], shares=best[1], hand_down=best[2]) if best else dict(share=None)
    return out


def mirror(r):
    return r.R.MIRROR if r.name == "york" else -np.array([1, 1, 1, -1, 1])


# --- 8, 9: tipping ---------------------------------------------------------------------------------------------------------------------------------
def ahead(r, far, z, down=0.0, sides=B.SIDES, roll=0.0):
    """Hands straight ahead of their shoulders at a height, {side: way}; York's hands share one lift, so its middle is taken."""
    out, lift = {}, None
    for s in sides:
        p = (*(r.shoulder[s] + (far, 0)), z)
        best = None
        for way in r.ways(s, p, turned(0, down, roll)):
            if lift is not None and r.name == "york" and abs(way[0] - lift) > 1e-6:
                continue
            now = {**out, s: way}
            if len(sides) == 1:  # the other arm waits where it isn't in the way
                now = rest(r, now)
            else:
                r.pose(now, now=True)
            if now is None or r.touches():
                continue
            top = max(v for k, v in r.shares(s).items() if "moving" not in k)
            if best is None or top < best[0]:
                best = top, way
        if best is None:
            return None
        out[s], lift = best[1], best[1][0]
    return out


def rest(r, ways):
    """The other arm folded, out of the way."""
    s = "left" if "right" in ways else "right"
    way = next(iter(ways.values()))
    for w in away(r, s, way):
        r.pose({**ways, s: w}, now=True)
        if not r.touches():
            return {**ways, s: w}
    return None


def pull(kind, half):
    """A level pull forward at the right hand, 1.0 m high and 60 cm ahead of the shoulder, growing by 8 N a second until it falls (leans by 5 degrees)."""
    r = KINDS[kind](half=half)
    ways = rest(r, ahead(r, .60, 1.0, sides=("right",)))
    r.pose(ways, now=True)
    r.place(0, 0, 0)
    r.run(1)
    body, a = r.m.site("right-grip").bodyid[0], r.grip("right")
    slid60 = tips = skids = gave = None
    look = Wheels(r)
    for i in range(round(40 / r.dt)):
        force = 8 * i * r.dt
        p = r.grip("right")
        r.d.xfrc_applied[body, :3] = force, 0, 0
        r.d.xfrc_applied[body, 3:] = np.cross(p - r.d.xipos[body], (force, 0, 0))
        r.step()
        if slid60 is None and force >= 60:
            slid60 = float(np.linalg.norm(r.grip("right") - a)), float(np.linalg.norm(r.at()[:2])), r.lean()
        if gave is None and np.linalg.norm(r.grip("right") - a) > .05:
            gave = force
        if skids is None and abs(r.at()[2]) > radians(2):
            skids = force
        if look(r) and look.lifted >= 2 and tips is None:
            tips = force
        if r.lean() > 5 or np.linalg.norm(r.at()[:2]) > .5:
            break
    return {"8 pull at 1 m": dict(ok=bool((tips or force) >= 90 and (gave or force) >= 60), two_wheels_lift_at_N=tips, falls_at_N=force if r.lean() > 5 else None, hand_gave_way_5_cm_at_N=gave, base_skids_round_at_N=skids, hand_gave_way_mm_at_60N=1000 * slid60[0] if slid60 else None, base_slid_mm_at_60N=1000 * slid60[1] if slid60 else None)}


def hinged(kind, half, need=60.0):
    """A door 80 cm wide and 20 kg heavy, handle 72 cm from the hinge and 1.0 m high: an upright bar of 24 mm. Its closer asks for `need` N at the handle."""
    far = .85 if kind == "ours" else .75  # nearly straight arms; York's reaches further, so it stands closer
    r0 = KINDS[kind](half=half)
    ways = ahead(r0, far, 1.0, sides=("right",))
    ways = rest(r0, ways)
    p = np.array([*(r0.shoulder["right"] + (far, 0)), 1.0])
    hx, hy = p[0] + .07, p[1] + .72
    world = f'''<body name="door" pos="{hx} {hy} 0"><joint name="hinge" axis="0 0 1" range="-1.6 0" damping="2" frictionloss="1" armature=".1"/>
      <geom type="box" pos="0 -.40 1.02" size=".02 .40 1.0" mass="20" contype="4" conaffinity="0" rgba=".85 .8 .7 1"/>
      <geom type="cylinder" fromto="-.07 -.72 .92 -.07 -.72 1.08" size=".012" mass=".2" contype="1" conaffinity="0" friction=".8"/>
      <geom type="box" pos="-.045 -.72 .925" size=".025 .008 .006" mass=".05" contype="4" conaffinity="0"/><geom type="box" pos="-.045 -.72 1.075" size=".025 .008 .006" mass=".05" contype="4" conaffinity="0"/></body>'''
    r = KINDS[kind](world, half)
    m, d = r.m, r.d
    r.pose(ways, now=True)
    r.place(0, 0, 0)
    hinge = m.joint("hinge")
    r.hold("right", 80)
    r.run(.8)
    if kind == "york":
        r.press("right")
    r.run(.5)
    top, look = 0.0, Wheels(r)
    speed, angle, T = .12, 0.0, 0.0
    for i in range(round(9 / r.dt)):
        T = min(1.0, i * r.dt / 1.0)
        d.qfrc_applied[hinge.dofadr[0]] = need * .72 * T  # the closer pulls it shut: towards positive angles here
        v = (0, 0, 0)
        angle = -d.qpos[hinge.qposadr[0]]
        if i * r.dt > 1.2 and angle < radians(32):  # it sees how far the door is open, and drives on until it is
            v = (-speed * cos(angle), speed * sin(angle), 0)
        step_with(r, v, hinge.dofadr[0], need * .72 * T)
        top = max(top, r.lean())
        look(r)
    opened = -np.degrees(d.qpos[hinge.qposadr[0]])
    off = float(np.linalg.norm(r.grip("right") - d.geom_xpos[m.body("door").geomadr[0] + 1]))
    return {"8 hinged door": dict(ok=bool(opened >= 30 and off < .05 and top < 5), opened_deg=float(opened), hand_off_handle_mm=1000 * off, leans_deg=top, lightest_wheel_N=look.least)}


def step_with(r, v, dof, force):
    """One step with a torque on something that isn't the robot, kept apart from what the robot's own code writes."""
    r.d.qfrc_applied[dof] = force
    r.step(v, haste=1.0)


def braking(kind, half):
    r = KINDS[kind](half=half, loads=dict(left=3.0, right=3.0))
    ways = ahead(r, .60, 1.0)
    if ways is None:
        return {"9 braking with 2 x 3 kg": dict(ok=False, why="no such posture")}
    r.pose(ways, now=True)
    r.place(0, 0, 0)
    r.run(1)
    look = Wheels(r)
    r.run(2.0, (.5, 0, 0), .5, look)
    a = look.least
    r.run(1.5, (0, 0, 0), 1.0, look)
    return {"9 braking with 2 x 3 kg": dict(ok=look.least > 1, lightest_wheel_N=look.least, while_speeding_up_N=a, leans_deg=r.lean())}


# --- 10, 11 ----------------------------------------------------------------------------------------------------------------------------------------
def threshold(kind, half):
    r = KINDS[kind](solid((.60, -1, 0), (.64, 1, .013)), half)
    r.pose(r.folded, now=True)
    r.place(0, 0, 0)
    r.run(.5)
    top, most, wheels = [0.0], [0.0], [r.act[k] for k in r.act if k.endswith("-wheel")]

    def look(r):
        top[0], most[0] = max(top[0], r.lean()), max(most[0], float(np.abs(r.d.actuator_force[wheels]).max()))

    r.run(5.5, (.25, 0, 0), .6, look)
    r.run(1, (0, 0, 0), .6, look)
    return {"10 threshold 13 mm": dict(ok=bool(r.at()[0] > 1.0 and top[0] <= 5), went_m=float(r.at()[0]), leans_deg=top[0], wheel_torque_Nm=most[0], motor_peak=14.0)}


def power_cut(kind, half):
    """3 kg between the jaws, 60 cm ahead of the shoulder, hand level, 1.0 m high. Then all power goes."""
    out = {}
    for how in ("limp", "shorted") if kind == "york" else ("limp",):
        r0 = KINDS[kind](half=half)
        ways = rest(r0, ahead(r0, .60, 1.0, sides=("right",)))
        p = np.array([*(r0.shoulder["right"] + (.60, 0)), 1.0])
        can = f'<body name="can" pos="{p[0]} {p[1]} {p[2]}"><freejoint/><geom type="cylinder" size=".042 .10" mass="3" contype="1" conaffinity="7" friction=".8" rgba=".3 .5 .7 1"/></body>'
        r = KINDS[kind](can, half)
        r.pose(ways, now=True)
        r.place(0, 0, 0)
        c = r.m.jnt_qposadr[r.m.body("can").jntadr[0]]
        r.d.qpos[c : c + 3] = p
        keep = r.d.qpos[c : c + 7].copy()
        dof = r.m.body("can").dofadr[0]
        r.hold("right", 60)
        for i in range(round(1.5 / r.dt)):  # held in place until the jaws press
            r.step()
            if i * r.dt < 1.2:
                r.d.qpos[c : c + 7], r.d.qvel[dof : dof + 6] = keep, 0
            if kind == "york" and i == round(.9 / r.dt):
                r.press("right")
            if kind == "york":  # his arm carries what it feels
                J = np.zeros((3, r.m.nv))
                mujoco.mj_jac(r.m, r.d, J, None, r.grip("right"), r.m.site("right-grip").bodyid[0])
                r.burden[:] = J[2] * G * 3 * min(1, i * r.dt / 1.2)
        own = [b for b in range(r.m.nbody) if r.mine[b]]
        parts, body_fast = own + [r.m.body("can").id], 0.0
        z0, was = r.d.xipos[:, 2].copy(), r.d.xipos[parts, 2].copy()
        grip0 = r.d.body("can").xpos - r.grip("right")
        r.power_off(shorted=how == "shorted")
        n = max(1, round(.010 / r.dt))  # speeds over 10 ms, so that a click isn't a fall
        fast, who, slip = 0.0, "", 0.0
        for i in range(round(3 / r.dt)):
            r.step()
            if i % n == n - 1:
                now = r.d.xipos[parts, 2].copy()
                w = (was - now) / (n * r.dt)
                body_fast = max(body_fast, float(w[:-1].max()))
                if w.max() > fast:
                    fast, who = float(w.max()), r.m.body(parts[int(w.argmax())]).name
                was = now
            slip = max(slip, float(np.linalg.norm(r.d.body("can").xpos - r.grip("right") - 0 * grip0)))
        fell = z0[parts] - r.d.xipos[parts, 2]
        held = float(np.linalg.norm(r.d.body("can").xpos - r.grip("right"))) < .05
        key = "11 power cut" + ("" if how == "limp" else ", windings shorted")
        out[key] = dict(ok=bool(fast <= .10 and held), fastest_m_s=fast, part=who, fastest_part_of_the_robot_m_s=body_fast, sinks_m=float(fell.max()), still_held=held)
    return out


# --- 17: picking up --------------------------------------------------------------------------------------------------------------------------------
def pick(kind, half):
    """A 1 kg can: from the floor, the worktop and the shelf at 1.80 m. The way in is a straight line of 14 cm; then the jaws close and the lift goes up."""
    r0 = KINDS[kind](half=half)
    f = r0.front
    jobs = {
        "17 can from the floor": ("", (f + .25, 0, .085), (90, 80, 70), .10, .12), "17 can from the worktop": (worktop(f + .02), (f + .02 + .30, 0, .91 + .07), (0, 15, 30, 45, 60, 75, 90), .10, .12),
        "17 can from the shelf": (worktop(f + .02), (f + .02 + .25 + .08, 0, 1.80 + .06), (0, -5, 5, -10, 10, -20, -30), .03, .10)}
    out = {}
    for name, (world, p, downs, up, tall) in jobs.items():
        floor = {"floor": 0, "worktop": .91, "shelf": 1.80}[name.split()[-1]]
        out[name] = dict(ok=False, why="no way in without touching")
        can = f'<body name="can" pos="{p[0]} {p[1]} {floor + tall / 2 + .001}"><freejoint/><geom type="cylinder" size=".033 {tall / 2}" mass="1" contype="1" conaffinity="7" friction=".8" rgba=".3 .5 .7 1"/></body>'
        r = KINDS[kind](world + can, half)
        found = way_in(r, np.array(p), downs, r.m.body("can").id, up)
        if not found:
            continue
        s, waiting, path, lifted = found
        for k in B.SIDES:
            set_jaw(r, k, .045)
        r.pose({s: path[0], waiting[0]: waiting[1]}, now=True)
        r.place(0, 0, 0)
        r.run(.3)
        for w in path[1:]:
            go(r, {s: w})
        r.run(.4)
        r.hold(s, 40)
        r.run(1.2)
        if kind == "york":
            r.press(s)
        r.run(.5)
        z0 = r.d.body("can").xpos[2]
        for w in lifted:
            if kind == "york":
                J = np.zeros((3, r.m.nv))
                mujoco.mj_jac(r.m, r.d, J, None, r.grip(s), r.m.site(f"{s}-grip").bodyid[0])
                r.burden[:] = J[2] * G
            go(r, {s: w})
        r.run(2.0)
        rose, off = float(r.d.body("can").xpos[2] - z0), float(np.linalg.norm(r.d.body("can").xpos - r.grip(s)))
        out[name] = dict(ok=bool(rose > .8 * up and off < .06), rose_mm=1000 * rose, asked_mm=1000 * up, off_grip_mm=1000 * off, arm=s, leans_deg=r.lean())
    return out


def set_jaw(r, s, wide):
    if r.name == "ours":
        r.jaw[s] = r.jaw_now[s] = wide
    else:
        r.hands[s].now = r.hands[s].goal = 2 * wide


def go(r, ways, most=6.0):
    r.pose(ways)
    t = 0
    while not r.arrived() and t < most:
        r.step()
        t += r.dt


def way_in(r, p, downs, can, up, steps=8):
    """An arm, where the other waits, joints along a straight way in, and joints along the way up, all without touching."""
    for deg in downs:
        for h in np.radians((0, 20, -20, 40, -40, 60, -60)):
            R = turned(h, radians(deg))
            for s in ("right", "left"):
                for last in r.ways(s, p, R):
                    out = "left" if s == "right" else "right"
                    for w in away(r, out, last):
                        for k in B.SIDES:
                            set_jaw(r, k, .045)
                        points = [p - R[:, 0] * .14 * (1 - i / steps) for i in range(steps + 1)]
                        path = follow(r, s, points[::-1], R, last, out, w, {can})
                        if not path:
                            continue
                        ups = follow(r, s, [p + (0, 0, up * i / 5) for i in range(6)], R, last, out, w, {can})
                        if ups:
                            return s, (out, w), path[::-1], ups[1:]
    return None


def follow(r, s, points, R, start, out, waits, may):
    """Joints for points in turn, each near the one before, or None if something would be touched."""
    path, now = [], start
    for q in points:
        near = [w for w in r.ways(s, q, R) if np.abs(np.array(w[1]) - now[1]).max() < .8 and abs(w[0] - now[0]) < .13]
        near.sort(key=lambda w: np.abs(np.array(w[1]) - now[1]).sum() + 3 * abs(w[0] - now[0]))
        for w in near:
            rest_way = (w[0], waits[1]) if r.name == "york" else waits
            r.pose({out: rest_way, s: w}, now=True)
            r.place(0, 0, 0)
            mujoco.mj_forward(r.m, r.d)
            if not r.touches(skip=may):
                path.append(w)
                now = w
                break
        else:
            return None
    return path


def sizes(kind, half):
    """1 to 3: how wide, how high, and how large a circle, with the arms folded. From the corners of all shapes that touch."""
    r = KINDS[kind](half=half)
    r.place(0, 0, 0)
    r.pose(r.folded, now=True)
    m, d, pts = r.m, r.d, []
    for g in range(m.ngeom):
        if not r.mine[m.geom_bodyid[g]] or not m.geom_contype[g]:
            continue
        s = m.geom_size[g] if m.geom_type[g] in (4, 6) else np.array([m.geom_size[g][0], m.geom_size[g][0], m.geom_size[g][1]])
        c = np.array([[a, b, e] for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]) * s
        if m.geom_type[g] not in (4, 6):
            a = np.linspace(0, 2 * pi, 24, endpoint=False)
            c = np.array([[s[0] * cos(t), s[0] * sin(t), e * s[2]] for t in a for e in (-1, 1)])
        pts.append(c @ d.geom_xmat[g].reshape(3, 3).T + d.geom_xpos[g])
    P = np.concatenate(pts)
    if kind == "york":  # steered wheels reach further out when they are turned; ours stay inside the body
        pass
    c = r.d.subtree_com[r.base]
    return {"1-3 sizes": dict(wide_cm=100 * float(np.ptp(P[:, 1])), long_cm=100 * float(np.ptp(P[:, 0])), high_cm=100 * float(P[:, 2].max()), circle_cm=200 * float(np.hypot(P[:, 0], P[:, 1]).max()),
                              kg=float(m.body_subtreemass[r.base]), middle_of_mass_cm=100 * float(c[2]), motors=int(sum("balancer" not in k for k in r.act)))}


def steering(kind, half):
    """Ours only: is the small servo that turns a wheel strong enough? From standing: turn on the spot, stop, go sideways, stop, go ahead, stop. How long the slowest wheel
    needs until it points within 5 degrees of where it should, and the mean torque (root of the mean square) at the servo over all of it. What the turning motor loses to its
    own speed isn't torque: in the model that is the joint's damping, so it's taken off here."""
    if kind != "ours":
        return {}
    r, S = KINDS[kind](half=half), B.D.STEER
    r.run(1)
    dofs = [r.m.joint(f"{k}-steer").dofadr[0] for k in r.spots]
    ids, slowest, squares, most, n = [r.act[f"{k}-steer"] for k in r.spots], 0.0, np.zeros(4), 0.0, 0
    for v in ((0, 0, .8), (0, .3, 0), (.3, 0, 0)):
        last, t = 0.0, 0.0
        for i in range(round(2.0 / r.dt)):
            r.step(v if t < 1.5 else (0, 0, 0))
            t += r.dt
            off = np.abs(r.d.ctrl[ids] - r.d.qpos[r.steer_q])
            last = t if off.max() > radians(5) and t < 1.5 else last
            f = np.abs(r.d.actuator_force[ids] - r.m.dof_damping[dofs] * r.d.qvel[dofs]) / S["gear"]
            squares, most, n = squares + f**2, max(most, float(f.max())), n + 1
        slowest = max(slowest, last)
    mean = float(np.sqrt(squares.max() / n))
    return {"19 steering from standing": dict(ok=bool(slowest <= 1.0 and mean <= S["rated"]), slowest_wheel_s=slowest, mean_torque_Nm=mean, may_all_day=S["rated"], most_Nm=most, turned_deg=float(np.degrees(r.at()[2])))}


TESTS = dict(sizes=sizes, places=places, hands=two_hands, torque=torque, pull=pull, door=hinged, braking=braking, threshold=threshold, power=power_cut, pick=pick, steering=steering)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--only", default=",".join(TESTS))
    a.add_argument("--robot", default="ours,york")
    a.add_argument("--half", action="store_true", help="only with half the time step")
    a.add_argument("--whole", action="store_true", help="only with the whole time step")
    a.add_argument("--out", default=str(HERE / "results.json"))
    a = a.parse_args()
    out = {}
    for kind in a.robot.split(","):
        for half in (False, True):
            if a.half and not half or a.whole and half:
                continue
            key = f"{kind}, {1 if half else 2} ms"
            out[key] = {}
            for t in a.only.split(","):
                out[key].update(TESTS[t](kind, half))
                Path(a.out).write_text(json.dumps(out, indent=1, default=float))
            print(key)
            for name, v in out[key].items():
                print("  ", name, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in v.items() if k not in ("way", "rest", "shares", "still", "gives")}, flush=True)


if __name__ == "__main__":
    main()
