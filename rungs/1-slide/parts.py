# /// script
# dependencies = ["manifold3d==3.2.1", "trimesh==4.8.3", "numpy"]
# ///
"""The printed parts of rung 1: a ramp and a block, as STL files in millimetres.

Usage: uv run parts.py
"""
import math

import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType, Manifold

SLOPE = math.radians(45)
RADIUS = 100.0          # of the bend from slope to table
TOP = 195.0             # height of the ramp; with this it fits a 256 mm bed
LIP = 0.8               # the ramp ends this far above the table, because a printer can't make a sharp edge
WALL, WIDTH = 9.0, 70.0
MARKS = (80.0, 160.0)   # height of the block's front edge above the table, before it's let go
BLOCK = (40.0, 30.0, 20.0)      # length along the slide, width, height


def surface(height):
    """How far behind the ramp's end the surface is this high, on the straight part."""
    bend = RADIUS * (1 - math.cos(SLOPE))
    return RADIUS * math.sin(SLOPE) + (height - LIP - bend) / math.tan(SLOPE)


def box(x, y, z, size, turn=0.0):
    return Manifold.cube(size, True).rotate([0, 0, turn]).translate([x, y, z])


def ramp():
    """Printed lying on its side, so that the layers run along the slide and not across it."""
    bend = [(RADIUS * math.sin(a), LIP + RADIUS * (1 - math.cos(a))) for a in np.linspace(0, SLOPE, 65)]
    back = surface(TOP)
    outline = CrossSection([[(0, 0), (back, 0), (back, TOP), *bend[::-1]]])
    if outline.area() < 0:
        raise SystemExit("the outline runs the wrong way round")
    body = (outline - outline.offset(-WALL, JoinType.Round)).extrude(WIDTH)
    # A slot for the thread, open at the top. A knot behind it holds the block.
    body -= box(back, TOP, WIDTH / 2, [40, 16, 1.6])
    # Marks on both sides, square to the slope.
    for h in MARKS:
        for z in (0, WIDTH):
            body -= box(surface(h), h, z, [1.2, 16, 1.6], math.degrees(SLOPE))
    return body


def block():
    length, width, height = BLOCK
    r = 2.0             # rounded front and back edges, so they don't dig into the paper
    side = CrossSection.square([length - 2 * r, height - 2 * r], True).offset(r, JoinType.Round, circular_segments=64)
    body = side.extrude(width).translate([0, 0, -width / 2]).rotate([90, 0, 0])
    # A hole through the back for the thread, just above the middle.
    return (body - Manifold.cylinder(width + 2, 1.25, 1.25, 32, True).rotate([90, 0, 0]).translate([length / 2 - 5, 0, 2])).translate([0, 0, height / 2])


def save(solid, name):
    m = solid.to_mesh()
    t = trimesh.Trimesh(np.asarray(m.vert_properties)[:, :3], np.asarray(m.tri_verts))
    assert t.is_watertight, name
    t.export(name)
    print(f"{name}: {' × '.join(f'{x:.1f}' for x in t.extents)} mm, {t.volume / 1000:.0f} cm³, watertight")


if __name__ == "__main__":
    save(ramp(), "ramp.stl")
    save(block(), "block.stl")
    for h in MARKS:
        print(f"front edge {h:.0f} mm up: {surface(h):.1f} mm behind the ramp's end")
