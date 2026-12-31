"""How many of the 124 things in York Kang's scanned flat can a robot reach? The same simple check for both robots. Simulated, on one scan, with exact positions.

    MMPGA=/path/to/mmpga python robot/reach.py                      both robots: writes reach.csv and prints the counts
    ... reach.py --robot ours --spare .025 --out /tmp/spare.csv     keeps 2.5 cm clear while driving

It isn't a planner. It looks for one posture for each thing:
- The robot stands where it can drive to from the start with folded arms, touching nothing: a grid of 4 cm and 15 degrees, neighbour by neighbour.
- The middle of its grip lies at the surface of the thing or up to 3 cm inside, and the hand comes from outside, at most 60 degrees off that face.
- Nothing touches (up to 3 mm of overlap is let pass, as in York's planner) but the hand and the thing itself.
- All things stay where the scan has them, and drawers and doors stay shut.
It doesn't check the way of the arm into that posture, or that the thing comes out, or that it is light enough.

    ... reach.py --robot ours --ports left,right --out /tmp/both.csv     our suction ports in other hands than the design has them in, or "none"

Three answers for each thing:  reach  the hand gets there;  jaws  and the thing fits between the jaws there (cloth always does);  cup  York's suction cup, or
the small ports in his or our finger tips, get there square to the face.
"""

import argparse
import csv
import multiprocessing as mp
import os
import re
from collections import deque
from math import cos, pi, radians, sin
from pathlib import Path

import mujoco
import numpy as np

import bodies as B

HERE = Path(__file__).resolve().parent
THINGS = HERE.parent / "research" / "scanned_home" / "plain.csv"
START = (1.4, -0.55, 0.0)  # where York's robot starts
X, Y = (-3.80, 4.52), (-1.78, 1.34)  # the flat
CELL, HEADINGS = 0.04, 24
KINDS = dict(york=(1, 2, 5, 3, 4), ours=(3, 4))  # the grips by suction, in the order in which they are tried. 3 and 4 are ports in the finger tips


def flat(kind):
    """York's flat with one of the robots in it, as MuJoCo's text."""
    home = Path(os.environ["MMPGA"]) / "home"
    text = (home / "robot.xml").read_text().replace('meshdir="mujoco" texturedir="mujoco"', f'meshdir="{home}/mujoco" texturedir="{home}/mujoco"').replace('sleep="enable"', "")
    if kind == "york":
        return text
    a = text.index('<body name="robot"')
    at, depth = a, 0
    for tag in re.finditer(r"<body\b|</body>", text[a:]):  # to the end of his robot
        depth += 1 if tag[0] == "<body" else -1
        if not depth:
            at = a + tag.end()
            break
    defaults, body, motors = B.D.parts()
    text = text[:a] + body + text[at:]
    text = re.sub(r"<actuator>.*?</actuator>", lambda _: f"<actuator>{motors}</actuator>", text, flags=re.S)
    text = re.sub(r'<weld name="(left|right)-pinch"[^>]*/>', "", text)
    return text.replace("</default>\n<asset>", defaults + "\n</default>\n<asset>" + B.D.ASSETS)


def put_in(kind, ports=None):
    if ports is not None:
        B.D.PORTS["hands"] = tuple(ports)
    r = {"ours": B.Ours, "york": B.Yorks}[kind](text=flat(kind))
    m = r.m
    for g in range(m.ngeom):  # the things needn't be checked against each other
        if not r.mine[m.geom_bodyid[g]]:
            m.geom_conaffinity[g] = 0
    r.quick = True
    return r


def look(r):
    mujoco.mj_kinematics(r.m, r.d)
    mujoco.mj_collision(r.m, r.d)


# --- where it can drive ----------------------------------------------------------------------------------------------------------------------------
def standing(r, spare=0.0):
    """Every place (x, y, heading) that it can drive to with folded arms."""
    m = r.m
    r.pose(r.folded, now=True)
    was = m.geom_margin.copy()
    if spare:
        m.geom_margin[[g for g in range(m.ngeom) if r.mine[m.geom_bodyid[g]]]] = spare
    deep = spare - 0.003
    xs, ys = np.arange(*X, CELL), np.arange(*Y, CELL)
    known = {}

    def free(k):
        if k not in known:
            i, j, t = k
            ok = 0 <= i < len(xs) and 0 <= j < len(ys)
            if ok:
                r.place(xs[i], ys[j], 2 * pi * t / HEADINGS)
                look(r)
                ok = not scene_touch(r, deep)
            known[k] = ok
        return known[k]

    i, j = int(np.abs(xs - START[0]).argmin()), int(np.abs(ys - START[1]).argmin())
    near = sorted(((a, b) for a in range(-6, 7) for b in range(-6, 7)), key=lambda v: v[0] ** 2 + v[1] ** 2)  # with --spare the start itself can be too tight
    first = next(((i + a, j + b, 0) for a, b in near if free((i + a, j + b, 0))), None)
    if first is None:
        m.geom_margin[:] = was
        return np.zeros((0, 3))
    todo, seen = deque([first]), {first}
    while todo:
        i, j, t = todo.popleft()
        for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            k = (i + a, j + b, (t + c) % HEADINGS)
            if k not in seen and free(k):
                seen.add(k)
                todo.append(k)
    m.geom_margin[:] = was
    return np.array([(xs[i], ys[j], 2 * pi * t / HEADINGS) for i, j, t in sorted(seen)])


def scene_touch(r, deep):
    """Whether the robot touches the flat."""
    m = r.m
    for c in r.d.contact[: r.d.ncon]:
        if c.dist > deep:
            continue
        a, b = c.geom
        mine = r.mine[m.geom_bodyid[a]], r.mine[m.geom_bodyid[b]]
        if mine[0] != mine[1] and not (a in r.wheel_geoms or b in r.wheel_geoms):
            return True
    return False


# --- where a thing can be taken --------------------------------------------------------------------------------------------------------------------
class Thing:
    def __init__(self, r, name, how):
        m, d = r.m, r.d
        self.name, self.how = name, how
        top = m.body(name).id
        self.bodies = {b for b in range(m.nbody) if b == top or m.body_parentid[b] == top}
        g = [g for g in range(m.ngeom) if m.geom_bodyid[g] in self.bodies and m.geom_contype[g]]
        self.P, self.R = d.geom_xpos[g].copy(), d.geom_xmat[g].reshape(-1, 3, 3).copy()
        self.H = np.array([m.geom_size[k] if m.geom_type[k] == 6 else (m.geom_size[k][0], m.geom_size[k][0], m.geom_size[k][1]) for k in g])
        self.middle = self.P.mean(0)

    def inside(self, q, more=0.0):
        """Which of the points lie in the thing."""
        v = np.einsum("nij,kni->knj", self.R, np.asarray(q)[:, None] - self.P[None])
        return (np.abs(v) <= self.H + more).all(2).any(1)

    def grips(self, rng, n, cone):
        """Places on its surface: the point, a way in, and the way from jaw to jaw."""
        area = np.stack([self.H[:, 1] * self.H[:, 2], self.H[:, 0] * self.H[:, 2], self.H[:, 0] * self.H[:, 1]], 1).repeat(2, 1).ravel()
        k = rng.choice(len(area), n, p=area / area.sum())
        b, f, o = k // 6, (k % 6) // 2, np.where(k % 2, 1.0, -1.0)
        at = rng.uniform(-1, 1, (n, 3)) * self.H[b]
        i = np.arange(n)
        at[i, f] = o * self.H[b, f]
        p = np.einsum("nij,nj->ni", self.R[b], at) + self.P[b]
        out = self.R[b][i, :, f] * o[:, None]
        ok = ~self.inside(p + out * 0.002)
        p, out = p[ok], out[ok]
        a = np.cross(out, rng.normal(size=out.shape))
        a /= np.linalg.norm(a, axis=1)[:, None]
        t = np.arccos(rng.uniform(cos(cone), 1, len(p)))
        x = -(out * np.cos(t)[:, None] + a * np.sin(t)[:, None])
        y = np.cross(x, rng.normal(size=x.shape))
        y /= np.linalg.norm(y, axis=1)[:, None]
        return p, np.stack([x, y, np.cross(x, y)], 2)

    def jaws(self, rng, n):
        """Grips for two jaws, with the thing's width between them. The point is in the middle of the jaws' tips' last 3 cm."""
        p, R = self.grips(rng, n, radians(60))
        x, y = R[:, :, 0], R[:, :, 1]
        p = p + x * rng.uniform(-0.013, 0.030, len(p))[:, None]
        tip = p + x * 0.0145
        ok = self.inside(tip, 0.001)
        p, R, x, y, tip = p[ok], R[ok], x[ok], y[ok], tip[ok]
        side = {}
        for o in (1, -1):
            far, still = np.zeros(len(p)), np.ones(len(p), bool)
            for step in np.arange(0.004, 0.13, 0.004):
                if not len(p):
                    break
                still &= self.inside(tip + o * step * y)
                far[still] = step
            side[o] = far
        wide = side[1] + side[-1]
        return p + y * ((side[1] - side[-1]) / 2)[:, None], R, wide


# --- one posture for each thing --------------------------------------------------------------------------------------------------------------------
def posture(r, thing, stands, rng, P, R, wide, kind, checks):
    """Looks for a posture that touches nothing. Returns it, and how many it looked at."""
    done = 0
    if not len(P) or not len(stands):
        return None, 0
    near = stands[np.linalg.norm(stands[:, :2] - thing.middle[:2], axis=1) < 1.45]
    if not len(near):
        return None, 0
    tries = 0
    while done < checks and tries < 12 * checks:
        tries += 1
        hands = B.D.PORTS["hands"] if kind and r.name == "ours" else B.SIDES
        k, (x, y, a), s = rng.integers(len(P)), near[rng.integers(len(near))], hands[rng.integers(len(hands))]
        c = np.array([[cos(a), sin(a), 0], [-sin(a), cos(a), 0], [0, 0, 1]])  # from the flat to the robot
        p, H = c @ (P[k] - (x, y, 0)), c @ R[k]
        if np.linalg.norm(p[:2] - r.shoulder[s]) > 1.25:
            continue
        ways = r.ways(s, p, H, kind)
        rng.shuffle(ways)
        for way in ways[:3]:
            shape(r, s, wide[k], kind)
            out = "left" if s == "right" else "right"
            for rest in waits(r, out, way):
                r.pose({s: way, out: rest}, now=True)
                r.place(x, y, a)
                look(r)
                done += 1
                if not r.touches(skip=thing.bodies):
                    return dict(thing=thing.name, stand=(float(x), float(y), float(a)), arm=s, way=way, rest=rest, wide=float(wide[k]), kind=kind), done
    return None, done


def waits(r, s, busy):
    if r.name == "york":
        return [(busy[0], r.folded[s][1])]
    lift, q = r.folded[s]
    return [(z, q) for z in (lift, busy[0] - .35, busy[0] + .40) if B.D.LIFT["low"] <= z <= B.D.LIFT["high"] and abs(z - busy[0]) > .2][:2]


def shape(r, s, wide, kind):
    """The hand as open as the thing asks, or York's with its cup out."""
    if r.name == "ours":
        r.jaw[s] = 0.0 if kind else min(B.D.OPEN, wide / 2 + .006)
        r.jaw["left" if s == "right" else "right"] = .01
    else:
        for h in r.hands.values():
            h.kind, h.now = 0, .02
        r.hands[s].kind, r.hands[s].now = kind, 0.0 if kind else min(r.open_to, wide + .012)


def work(job):
    global ROBOT, KIND
    kind, name, how, stands, checks, seed, ports = job
    if globals().get("KIND") != kind:
        ROBOT = None  # each takes gigabytes: never two at once
        ROBOT, KIND = put_in(kind, ports), kind
        look(ROBOT)
    r = ROBOT
    rng = np.random.default_rng([seed, sum(map(ord, name))])
    thing = Thing(r, name, how)
    P, R, wide = thing.jaws(rng, 4000)
    fits = np.full(len(P), True) if how == "cloth" else wide + .010 <= r.open_to
    row = dict(thing=name, how=how, jaws=False, cup=False, reach=False)
    found, row["looked_at"] = posture(r, thing, stands, rng, P[fits], R[fits], wide[fits], 0, checks)
    if found:
        row["jaws"] = row["reach"] = True
    if kind == "york" or ports:
        for k in KINDS[kind]:
            Q, S = thing.grips(rng, 1500, radians(12))
            way, n = posture(r, thing, stands, rng, Q, S, np.zeros(len(Q)), k, checks // 4)
            row["looked_at"] += n
            if way:
                row["cup"] = row["reach"] = True
                found = found or way
                break
    if not row["reach"]:
        found, n = posture(r, thing, stands, rng, P, R, np.minimum(wide, r.open_to), 0, checks)
        row["looked_at"] += n
        row["reach"] = bool(found)
    if found:
        row.update(x=round(found["stand"][0], 3), y=round(found["stand"][1], 3), heading=round(found["stand"][2], 4), arm=found["arm"], grip=found["kind"], lift=round(float(found["way"][0]), 3),
                   joints=" ".join(f"{v:.3f}" for v in found["way"][1]), waits_at=round(float(found["rest"][0]), 3))
    return row


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--robot", default="ours,york")
    a.add_argument("--jobs", type=int, default=4)
    a.add_argument("--checks", type=int, default=20000, help="how many postures it looks at before it gives up")
    a.add_argument("--spare", type=float, default=0.0, help="what stays clear round it while it drives, metres")
    a.add_argument("--seed", type=int, default=1)
    a.add_argument("--only", default="")
    a.add_argument("--ports", default=",".join(B.D.PORTS["hands"]), help="our hands with suction ports: left, right, left,right or none")
    a.add_argument("--out", default=str(HERE / "reach.csv"))
    a = a.parse_args()
    ports = tuple(s for s in B.SIDES if s in a.ports.split(","))
    things = [(t["item"], t["how"]) for t in csv.DictReader(open(THINGS)) if not a.only or t["item"] in a.only.split(",")]
    rows = []
    with mp.get_context("spawn").Pool(a.jobs) as pool:
        for kind in a.robot.split(","):
            r = put_in(kind, ports)
            stands = standing(r, a.spare)
            cells = len({(round(x, 3), round(y, 3)) for x, y, _ in stands})
            print(f"{kind}: can stand on {cells * CELL**2:.2f} m² of the flat ({len(stands)} places and headings)", flush=True)
            got = pool.map(work, [(kind, n, h, stands, a.checks, a.seed, ports) for n, h in things], chunksize=1)
            rows += [dict(robot=kind, **g) for g in got]
            count = lambda f: sum(map(f, got))
            print(f"{kind}: of {len(got)}, reach {count(lambda g: g['reach'])}, fits between the jaws {count(lambda g: g['jaws'])}, jaws or cup {count(lambda g: g['jaws'] or g['cup'])}", flush=True)
    keys = ["robot", "thing", "how", "reach", "jaws", "cup", "looked_at", "x", "y", "heading", "arm", "grip", "lift", "joints", "waits_at"]
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, keys, restval="", lineterminator="\n")
        w.writeheader()
        w.writerows({k: int(v) if isinstance(v, bool) else v for k, v in row.items()} for row in rows)


if __name__ == "__main__":
    main()
