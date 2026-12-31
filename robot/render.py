"""The three pictures. The flat is York Kang's (github.com/york1to/mmpga, MIT), loaded from a clone, with our robot in it.

    MMPGA=/path/to/mmpga python robot/render.py        writes robot/pictures/*.png
    ALL_BLACK=1 OUT=/tmp/black ... render.py front     the same robot in its other dress
"""

import csv
import os
import sys
from pathlib import Path

import mujoco
import numpy as np
from PIL import Image

import bodies as B
import design as D

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("OUT", HERE / "pictures"))
# The first two pictures: black all round, one soft lamp in front, and the robot's own light. MuJoCo's lights have hard shadows, so a picture is the mean of many
# renders with the lamp at slightly different places. A glowing part doesn't light its neighbours in MuJoCo, so small lights without a shadow stand in the gap under the lintel.
K = D.MARK
GAP = "".join(f'<light type="point" pos="{x} {y} {K["lintel"] - .012:.4f}" diffuse=".10 .30 .34" specular="0 0 0" attenuation="1 0 260" castshadow="false"/>'
              for x, y in ((-.028, -.13), (-.028, -.045), (-.028, .045), (-.028, .13), (-.122, -.1), (-.122, .1)))
STAGE = f'''<visual><headlight ambient=".20 .20 .20" diffuse=".08 .08 .08" specular="0 0 0"/><global offwidth="3200" offheight="3600"/><quality shadowsize="8192" offsamples="8"/><map shadowclip="4" znear=".02"/></visual>
  <worldbody><geom type="box" size="12 12 .05" pos="0 0 -.05" rgba=".035 .035 .038 1" contype="0" conaffinity="0"/>
  <light name="lamp" type="spot" pos="3 1.2 3.4" dir="-.45 -.3 -.8" cutoff="60" exponent="2" diffuse=".80 .80 .80" specular=".1 .1 .1" castshadow="true"/>
  <light type="spot" pos="-1.6 -1.9 2.6" dir="1.5 1.9 -1.6" cutoff="50" exponent="1" diffuse=".7 .7 .7" specular=".3 .3 .3" castshadow="false"/>
  <light type="spot" pos="-1.6 1.9 2.6" dir="1.5 -1.9 -1.6" cutoff="50" exponent="1" diffuse=".7 .7 .7" specular=".3 .3 .3" castshadow="false"/>'''
LAMP, AIM, SPREAD = np.array((3.4, 1.3, 2.9)), np.array((-.05, 0, .95)), 0.9  # m: where it hangs, where it points, how large it is


def picture(r, name, az, el, dist, at, size, fov, soft=0):
    c = mujoco.MjvCamera()
    c.azimuth, c.elevation, c.distance = az, el, dist
    c.lookat[:] = at
    w, h = size
    r.m.vis.global_.fovy = fov
    r.m.vis.global_.offwidth, r.m.vis.global_.offheight = 2 * w, 2 * h
    total = 0.0
    with mujoco.Renderer(r.m, 2 * h, 2 * w) as view:
        for k in range(max(1, soft)):
            if soft:  # a round lamp, evenly filled
                q, a = SPREAD * np.sqrt((k + .5) / soft), 2.39996 * k
                place = LAMP + (q * np.cos(a), q * np.sin(a), 0)
                i = r.m.light("lamp").id
                r.m.light_pos[i], r.m.light_dir[i] = place, (AIM - place) / np.linalg.norm(AIM - place)
                mujoco.mj_forward(r.m, r.d)
            view.update_scene(r.d, c)
            total = total + view.render().astype(np.float32).reshape(h, 2, w, 2, 3).mean((1, 3))
    OUT.mkdir(exist_ok=True)
    Image.fromarray((total / max(1, soft) + .5).astype(np.uint8)).save(OUT / name, optimize=True)
    print(name, size, (OUT / name).stat().st_size // 1024, "kB")


def ours(world=""):
    return B.Ours(text=D.text(world, floor=False).replace("<worldbody>", STAGE + GAP, 1))


def front():
    """Straight from the front and from far away, so that the lines stay straight: the mark."""
    r = ours()
    r.jaw.update(left=.004, right=.004)
    r.pose(D.FOLDED, now=True)
    picture(r, "front.png", 180, 0, 14, (0, 0, .97), (1500, 1700), 9.2, SOFT)


def alone():
    """The right hand holds a ball of 8 cm in the doorway."""
    ball = np.array((.34, .10, 1.36))
    r = ours(f'<geom type="sphere" size=".040" pos="{D.n(ball)}" rgba="0.94 0.94 0.94 1" contype="0" conaffinity="0"/>')
    r.jaw.update(left=.004, right=.041)
    r.pose(dict(left=D.FOLDED["left"], right=D.IK("right", ball, .80, 0, 0)[0]), now=True)
    print("touches", r.touches())
    picture(r, "robot.png", 194, -5, 9, (.06, 0, .95), (1500, 1700), 14, SOFT)


def flat(thing="bed-bottle-tiger"):
    """The posture that reach.py found for a thing."""
    import reach

    row = next(t for t in csv.DictReader(open(HERE / "reach.csv")) if t["robot"] == "ours" and t["thing"] == thing)
    text = reach.flat("ours")
    r = B.Ours(text=text)
    q = np.array([float(v) for v in row["joints"].split()])
    s = row["arm"]
    o = "left" if s == "right" else "right"
    r.jaw[s] = .045
    r.pose({s: (float(row["lift"]), q), o: (float(row["waits_at"]), D.FOLDED[o][1])}, now=True)
    r.place(float(row["x"]), float(row["y"]), float(row["heading"]))
    mujoco.mj_forward(r.m, r.d)
    r.m.vis.headlight.ambient[:] = .5
    r.m.mat_emission[r.m.material("own-light").id] = .45  # this scene is brighter
    return r


if __name__ == "__main__":
    SOFT = int(os.environ.get("SOFT", 64))
    which = sys.argv[1:] or ["front", "alone", "flat"]
    if "front" in which:
        front()
    if "alone" in which:
        alone()
    if "flat" in which:
        eye, at = np.array((-1.45, -.33, 1.55)), np.array((-.05, .02, 1.12))
        v = at - eye
        picture(flat(), "flat.png", np.degrees(np.arctan2(v[1], v[0])), np.degrees(np.arctan2(v[2], np.hypot(*v[:2]))), np.linalg.norm(v), at, (1600, 1200), 74)
