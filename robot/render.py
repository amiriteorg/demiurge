"""The three pictures. The flat is York Kang's (github.com/york1to/mmpga, MIT), loaded from a clone, with our robot in it.

    MMPGA=/path/to/mmpga python robot/render.py        writes robot/pictures/*.png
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
# A room for the first pictures: a plain wall, a plain floor, one soft light from above. MuJoCo's own light has hard shadows, so a picture is the mean of many
# renders with the light at slightly different places. Lamps without a shadow stand in the slot, because a glowing part doesn't light its neighbours in MuJoCo.
SLOT = "".join(f'<light type="point" pos="{x} 0 {z}" diffuse=".60 .40 .20" specular="0 0 0" attenuation=".4 0 120" castshadow="false"/>' for x in (-.050, -.100) for z in (1.08, 1.33, 1.58))
ROOM = f'''<visual><headlight ambient=".44 .44 .445" diffuse=".06 .06 .06" specular="0 0 0"/><global offwidth="3200" offheight="3600"/><quality shadowsize="8192" offsamples="8"/><map shadowclip="4" znear=".02"/></visual>
  <worldbody><geom type="box" size="6 9 .05" pos="0 0 -.05" rgba=".66 .65 .63 1" contype="0" conaffinity="0"/><geom type="box" size=".05 9 3" pos="-1.05 0 3" rgba=".74 .73 .705 1" contype="0" conaffinity="0"/>
  <light name="lamp" type="spot" pos="1.6 1.2 3.6" dir="-.45 -.3 -.8" cutoff="75" exponent="1.5" diffuse=".80 .785 .755" specular="0 0 0" castshadow="true"/>'''
LAMP, AIM, SPREAD = np.array((1.5, 1.5, 3.7)), np.array((-.25, 0, .75)), 0.7  # m: where it hangs, where it points, how large it is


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
    return B.Ours(text=D.text(world, floor=False).replace("<worldbody>", ROOM + SLOT, 1))


def folded():
    r = ours()
    r.jaw.update(left=.005, right=.005)
    r.pose(D.FOLDED, now=True)
    picture(r, "folded.png", 204, -4, 4.4, (-.05, 0, .97), (1600, 1700), 29, SOFT)


def alone():
    r = ours()
    r.jaw.update(left=.03, right=.04)
    r.pose(dict(left=D.IK("left", (.60, .45, .88), 0, 0, 0)[1], right=D.IK("right", (.66, -.20, .30), .10, -.75, 0)[0]), now=True)
    picture(r, "robot.png", 214, -9, 4.4, (.08, -.02, .94), (1600, 1600), 29, SOFT)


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
    which = sys.argv[1:] or ["folded", "alone", "flat"]
    if "folded" in which:
        folded()
    if "alone" in which:
        alone()
    if "flat" in which:
        eye, at = np.array((-1.45, -.33, 1.55)), np.array((-.05, .02, .97))
        v = at - eye
        picture(flat(), "flat.png", np.degrees(np.arctan2(v[1], v[0])), np.degrees(np.arctan2(v[2], np.hypot(*v[:2]))), np.linalg.norm(v), at, (1600, 1200), 66)
