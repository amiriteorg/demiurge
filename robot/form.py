"""What the form costs: the same robot without its lintel, and the room that an arm needs to unfold.

    MMPGA=/path/to/mmpga python robot/form.py       a few seconds
"""

import re

import mujoco
import numpy as np

import bench as T
import bodies as B
import design as D


def lintel():
    """Pull, braking and sill with the lintel and without it. Its two posts stay, without weight."""
    whole = D.parts

    def bare():
        a, body, c = whole()
        body, gone = re.subn(r'<geom class="own-body"[^>]*name="own-lintel"/>', "", body)
        assert gone == 1
        return a, body, c

    for name, parts in (("with", whole), ("without", bare)):
        D.parts = parts
        size, pull, brake, sill = (next(iter(f("ours", False).values())) for f in (T.sizes, T.pull, T.braking, T.threshold))
        print(f'{name:8s} the lintel: {size["high_cm"]:.1f} cm high, two wheels lift at {pull["two_wheels_lift_at_N"]:.1f} N, '
              f'lightest wheel {brake["lightest_wheel_N"]:.1f} N, leans {sill["leans_deg"]:.2f} degrees on the sill')
    D.parts = whole


def unfold(steps=200):
    """Shoulder and elbow turn together, from folded to stretched ahead. How far out does the arm get, and does it touch the robot?"""
    r = B.Ours()
    r.place(0, 0, 0)
    m, d = r.m, r.d
    arm = [g for g in range(m.ngeom) if r.mine[m.geom_bodyid[g]] and m.geom_contype[g] and m.body(m.geom_bodyid[g]).name.startswith("left")]
    for lift in (.74, 1.2, 1.6):
        out, touched = 0.0, 0
        for t in np.linspace(0, 1, steps):
            a = np.pi * (1 - t)
            r.pose(dict(left=(lift, np.array([a, -a, 0, -np.pi / 2 * (1 - min(1, 2 * t)), np.pi / 2]))), now=True)
            touched += bool(r.touches())
            for g in arm:
                s = m.geom_size[g]
                half = s if m.geom_type[g] == mujoco.mjtGeom.mjGEOM_BOX else np.array([s[0], s[0], s[1]])
                out = max(out, d.geom_xpos[g][1] + np.abs(d.geom_xmat[g].reshape(3, 3)[1]) @ half)
        print(f"lift at {lift} m: the left arm gets {100 * out:.1f} cm out from the middle, touches the robot in {touched} of {steps} steps")
    half = T.sizes("ours", False)["1-3 sizes"]["wide_cm"] / 2
    print(f"one arm after the other, the other one folded: {100 * out + half:.0f} cm of width")


if __name__ == "__main__":
    lintel()
    unfold()
