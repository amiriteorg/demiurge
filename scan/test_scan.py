"""Checks with made-up rooms, whose sizes we know. Needs no recording.

    python test_scan.py
"""
import json
import struct
import tempfile
import zlib
from pathlib import Path

import cv2
import numpy as np
import open3d as o3d

import load
from fuse import fuse
from measure import measure


def box(x0, y0, z0, x1, y1, z1):
    m = o3d.geometry.TriangleMesh.create_box(x1 - x0, y1 - y0, z1 - z0)
    return m.translate((x0, y0, z0))


def room():
    """Two rooms of 3.00 x 4.00 and 2.00 x 4.00 m, 2.40 m high, a doorway of 80 cm, a table of 72 cm."""
    t = 0.1
    parts = [box(-t, -t, -t, 5 + 2 * t, 4 + t, 0), box(-t, -t, 2.4, 5 + 2 * t, 4 + t, 2.5),
             box(-t, 0, 0, 0, 4, 2.4), box(5 + t, 0, 0, 5 + 2 * t, 4, 2.4), box(-t, -t, 0, 5 + 2 * t, 0, 2.4), box(-t, 4, 0, 5 + 2 * t, 4 + t, 2.4),
             box(3, 0, 0, 3 + t, 1.6, 2.4), box(3, 2.4, 0, 3 + t, 4, 2.4), box(3, 1.6, 2.0, 3 + t, 2.4, 2.4),
             box(0.0, 3.2, 0.69, 1.4, 4.0, 0.72)]
    m = parts[0]
    for p in parts[1:]:
        m += p
    return m


def walk(n=160):
    """A camera that goes round in the first room, through the door and round in the second."""
    way = []
    for i in range(n):
        s = i / n
        two = s > 0.6
        c = np.array([4.1, 2.0]) if two else np.array([1.5, 1.8])
        a = 2 * np.pi * (3 * s if not two else 4 * s)
        eye = np.array([*(c - 0.35 * np.array([np.cos(a), np.sin(a)])), 1.4])
        tilt = [-0.6, 0.0, 0.45, -0.2][i % 4]
        f = np.array([np.cos(a) * np.cos(tilt), np.sin(a) * np.cos(tilt), np.sin(tilt)])
        r = np.cross(f, [0, 0, 1])
        r /= np.linalg.norm(r)
        T = np.eye(4)
        T[:3, :3], T[:3, 3] = np.c_[r, np.cross(f, r), f], eye
        way.append(T)
    return way


def record(m, way, noise=0.004):
    s = o3d.t.geometry.RaycastingScene()
    s.add_triangles(o3d.t.geometry.TriangleMesh.from_legacy(m))
    K, w, h = np.array([[210.0, 0, 128], [0, 210, 96], [0, 0, 1]]), 256, 192
    u, v = np.meshgrid(np.arange(w) + 0.5, np.arange(h) + 0.5)
    rng, out = np.random.default_rng(0), []
    for i, T in enumerate(way):
        d = np.stack([(u - 128) / 210, (v - 96) / 210, np.ones_like(u)], -1) @ T[:3, :3].T
        z = s.cast_rays(o3d.core.Tensor(np.concatenate([np.broadcast_to(T[:3, 3], d.shape), d], -1).astype(np.float32)))["t_hit"].numpy()
        z = np.where(np.isfinite(z), z + rng.normal(0, noise, z.shape), 0).astype(np.float32)
        out.append(load.Frame(i * 0.2, T, K, (w, h), lambda z=z: (z, np.full(z.shape, 2, np.uint8))))
    return out


def test_sizes():
    """Record the made-up rooms, fuse them, measure them."""
    with tempfile.TemporaryDirectory() as d:
        F = record(room(), walk())
        o3d.io.write_triangle_mesh(f"{d}/surface.ply", fuse(F, far=4.5))
        np.savez(f"{d}/poses.npz", poses=np.array([f.pose for f in F]))
        r = measure(d)
    near = lambda xs, x, by: min((abs(q - x) for q in xs), default=9e9) <= by
    print("  ceiling", r["ceiling_cm"], " walls", [(w["along"], w["cm"]) for w in r["wall_to_wall"]], " level", [(f["height_cm"], f["size_cm"]) for f in r["level_surfaces"]],
          " passages", [p["width_cm"] for p in r["passages"]])
    assert near([r["ceiling_cm"]], 240, 0.5)
    walls = [w["cm"] for w in r["wall_to_wall"]]
    assert near(walls, 300, 0.5) and near(walls, 200, 0.5) and near(walls, 400, 0.5)
    assert near([f["height_cm"] for f in r["level_surfaces"]], 72, 0.5)
    assert near([p["width_cm"] for p in r["passages"]], 80, 1)


def test_app_file():
    """A file in the phone app's format gives back what went in, x right, y down, z forward and z up in the world."""
    d = np.arange(12, dtype="<u2").reshape(3, 4) * 100 + 500
    c = np.full((3, 4), 2, np.uint8)
    rgb = np.arange(3 * 4 * 3, dtype=np.uint8).reshape(3, 4, 3)
    o = zlib.compressobj(1, zlib.DEFLATED, -15)
    pay = o.compress(d.tobytes() + c.tobytes() + rgb.tobytes()) + o.flush()
    pose = np.eye(4)
    pose[:3, 3] = [1, 2, 3]  # ARKit: y is up, and the camera looks along -z
    head = {"format": "bonk-capture/1", "frames": [{"width": 4, "height": 3, "intrinsics": {"fx": 5, "fy": 5, "cx": 2, "cy": 1.5}, "pose": pose.T.ravel().tolist(), "timestamp": 1.0,
            "has_confidence": True, "color_width": 4, "color_height": 3, "offset": 0, "length": len(pay), "extra": {"tracking": "normal"}}]}
    im = np.zeros((48, 64, 3), np.uint8)
    im[:, :, 2] = 200  # red, as OpenCV orders it
    j = cv2.imencode(".jpg", im)[1].tobytes()
    ph = {"format": "bonk-photos/1", "photos": [{"frame": 0, "width": 64, "height": 48, "offset": 0, "length": len(j)}]}
    with tempfile.TemporaryDirectory() as t:
        for name, magic, h, b in (("a.bonkcap", b"BONKCAP1", head, pay), ("a.photos", b"BONKPHO1", ph, j)):
            h = json.dumps(h).encode()
            (Path(t) / name).write_bytes(magic + struct.pack("<I", len(h)) + h + b)
        (f,) = load.load(Path(t) / "a.bonkcap")
        z, q = f.depth()
        assert np.allclose(z, d / 1000) and (q == 2).all()
        assert np.allclose(f.pose[:3, 3], [1, -3, 2])
        assert np.allclose(f.pose[:3, 2], [0, 1, 0]) and np.allclose(f.pose[:3, 1], [0, 0, -1])
        assert f.photo().shape == (48, 64, 3) and f.photo()[0, 0, 0] > 150 and f.photo()[0, 0, 2] < 50


if __name__ == "__main__":
    for f in (test_app_file, test_sizes):
        print(f.__name__)
        f()
        print("  passed")
