"""Where does an emergency stop belong, so that somebody in front of the robot can hit it while its arms work? Computed, no person was asked.

    MMPGA=/path/to/mmpga python robot/stops.py        compares places, with the postures in reach.csv

For each posture that reach.py found for our robot, and for the folded one, a fist (10 cm thick) with 35 cm of straight forearm behind it goes to the button from 35
directions in front of the robot: up to 60 degrees to either side, from 30 below level to 45 above. A direction counts as free if fist and forearm touch no part of the
robot on the last 25 cm. It says nothing about the person's reach over an arm that is stretched out, or about furniture in the way.
"""

import csv
from math import cos, radians, sin
from pathlib import Path

import mujoco
import numpy as np

import bodies as B
import design as D

HERE = Path(__file__).resolve().parent
WAYS = [(a, e) for a in (-60, -40, -20, 0, 20, 40, 60) for e in (-30, -15, 0, 20, 45)]
OUT = 0.032  # how far the button stands out
PERSON = '<body name="person" mocap="true" pos="5 0 1"><geom type="sphere" size=".05" contype="1" conaffinity="255"/><geom type="capsule" fromto=".05 0 0 .35 0 0" size=".04" contype="1" conaffinity="255"/></body>'


def postures():
    out = [("folded", D.FOLDED)]
    for row in csv.DictReader(open(HERE / "reach.csv")):
        if row["robot"] == "ours" and row["joints"]:
            s = row["arm"]
            o = "left" if s == "right" else "right"
            out.append((row["thing"], {s: (float(row["lift"]), np.array([float(v) for v in row["joints"].split()])), o: (float(row["waits_at"]), D.FOLDED[o][1])}))
    return out


def free(r, at):
    """Which of the directions are free for a button whose head is at `at`."""
    m, d = r.m, r.d
    person = {g for g in range(m.ngeom) if m.body(m.geom_bodyid[g]).name == "person"}
    own = m.geom("own-stop-front").id
    good = []
    for a, e in WAYS:
        v = np.array([cos(radians(e)) * cos(radians(a)), cos(radians(e)) * sin(radians(a)), sin(radians(e))])
        ok = True
        for back in (0.0, 0.08, 0.16, 0.25):
            d.mocap_pos[0] = at + v * (0.052 + back)
            y = np.cross((0, 0, 1), v)
            y /= np.linalg.norm(y)
            mujoco.mju_mat2Quat(d.mocap_quat[0], np.c_[v, y, np.cross(v, y)].ravel())
            mujoco.mj_kinematics(m, d), mujoco.mj_collision(m, d)
            if any((c.geom[0] in person) != (c.geom[1] in person) and own not in c.geom and c.dist < 0 for c in d.contact[: d.ncon]):
                ok = False
                break
        good.append(ok)
    return np.array(good)


def main():
    r = B.Ours(PERSON, floor=False)
    r.place(0, 0, 0)
    here = D.STOPS["front"]
    places = {"on the beam, 1.72 m": (0.0, D.MARK["head"] - D.MARK["beam"] / 2)}
    places |= {f"left pillar, {z:.2f} m": (here["y"], z) for z in (0.7, 0.9, 1.1, here["z"], 1.45)}
    all_ = postures()
    print(f"{len(all_)} postures. A place, in how many of them no direction is free, and how many of the 35 directions are free on average and in the worst tenth")
    for name, (y, z) in places.items():
        n = []
        for _, ways in all_:
            r.pose(ways, now=True)
            n.append(free(r, np.array([D.WALL["front"] + OUT, y, z])).sum())
        n = np.array(n)
        print(f"  {name:24}{(n == 0).sum():4}   {n.mean():5.1f}  {np.percentile(n, 10):5.1f}{'   <- the design' if (y, z) == (here['y'], here['z']) else ''}")


if __name__ == "__main__":
    main()
