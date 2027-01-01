"""The picture of the head: uv run --python 3.13 --with build123d==0.15.0 --with pyvista==0.49.3 python surveyor/render.py        writes surveyor/head.png"""

from pathlib import Path

import numpy as np
import pyvista as pv
from build123d import Align, Box, Cylinder, Pos, Rot

import cad as C

HERE = Path(__file__).resolve().parent
W, D = C.PILLAR


def mesh(shape):
    v, t = shape.tessellate(.15, .2)
    m = pv.PolyData(np.array([(p.X, p.Y, p.Z) for p in v]), np.hstack([(3, *f) for f in t]))
    return m.compute_normals(feature_angle=25, split_vertices=True)


def main():
    nod = Rot(28, 0, 0)
    body, lens = C.camera()
    ring = Pos(0, 50.5, 0) * C.ahead * (Cylinder(31.5, 2) - Cylinder(24, 4))
    glass = Pos(0, 49, 0) * C.ahead * Cylinder(24, 1)
    light = Pos(0, 0, C.ROOF - 1) * Box(C.INNER - 30, 6, 2)
    stand = Pos(0, 0, C.FLOOR - 64) * Cylinder(8, 30) + Pos(0, 0, C.FLOOR - 78) * Cylinder(12.5, 300, align=(Align.CENTER, Align.CENTER, Align.MAX))
    level = nod * Pos(-C.INNER / 2 + 24, -14, -32) * Box(25, 42, 3)
    lid = Pos(-C.INNER / 2 - W - .5, 0, C.FLOOR + 6) * Box(2, 50, 50, align=(Align.CENTER, Align.CENTER, Align.MIN))
    white, black, cyan = "#f2f2f2", "#16171a", "#00A3B8"
    things = [(C.frame(), white, .25, .5), (C.lintel(), cyan, .2, .5), (C.posts(), black, .3, .4), (nod * C.cradle(), "#24262b", .2, .6), (nod * body, black, .35, .45),
              (nod * lens, "#0c0d0f", .6, .3), (nod * ring, "#3a3d44", .7, .25), (nod * glass, "#123a42", 1, .05), (light, "#c8f7ff", 0, 1), (stand, "#2a2c31", .6, .35),
              (level, "#0a5c68", .1, .6), (lid, "#dcdcdc", .2, .5),
              (Pos(C.INNER / 2 + W / 2 + 2, 0, -10) * C.servo(), black, .3, .4)]
    p = pv.Plotter(off_screen=True, window_size=(1500, 1500), lighting="none")
    p.set_background("#050506")
    for shape, colour, metal, rough in things:
        p.add_mesh(mesh(shape), color=colour, pbr=True, metallic=metal, roughness=rough, ambient=.9 if shape is light else .0)
    for at, power in (((500, 700, 700), 2.3), ((-800, 500, 200), 1.1), ((-200, -600, 900), 1.5), ((0, 600, -300), .5)):
        p.add_light(pv.Light(position=at, focal_point=(0, 0, 0), intensity=power, color="white"))
    p.camera_position = [(330, 560, 190), (0, 0, -22), (0, 0, 1)]
    p.camera.view_angle = 27
    p.enable_anti_aliasing("ssaa")
    p.screenshot(HERE / "head.png")


if __name__ == "__main__":
    main()
