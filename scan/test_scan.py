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
from fit import outsiders
from fuse import fuse
from match import _turn_back, patient, upright
from measure import measure
from people import give_back, leftovers, take_out
from poses import Settings, correct
from sharpen import tie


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


def test_outsiders():
    """Pictures taken 6 cm away from where the recording says are found, all others stay, also where nobody else looked."""
    F = record(room(), walk(600)[:360])
    P = [f.pose.copy() for f in F]
    for i in range(150, 165):
        P[i][:3, 3] += [0.04, 0.03, 0.03]
    bad = outsiders(F, P)
    print("  left out", np.flatnonzero(bad).tolist())
    assert bad[150:165].all() and bad.sum() <= 17
    assert not outsiders(F, [f.pose for f in F]).any()
    assert not outsiders(F[140:170], P[140:170]).any()


def test_people():
    """Somebody who stands in the room is cut out, also of the depth pictures between two photos. The wall behind stays."""

    def filmed():
        F = record(room() + box(0.4, 0.8, 0, 0.8, 1.2, 1.7), walk(600)[:360])
        for i, f in enumerate(F):  # the photos of this room are red where the figure is, every second moment has one
            z = f.depth()[0]
            x, y = np.meshgrid((np.arange(256) + 0.5 - 128) / 210, (np.arange(192) + 0.5 - 96) / 210)
            p = np.stack([x * z, y * z, z], -1) @ f.pose[:3, :3].T + f.pose[:3, 3]
            there = ((p > [0.38, 0.78, 0.05]) & (p < [0.82, 1.22, 1.72])).all(-1)
            if i % 2 == 0:
                f._photo = lambda there=there: np.where(there[..., None], [255, 0, 0], [90, 90, 90]).astype(np.uint8)
        return F

    F = filmed()
    inside = lambda m: ((np.asarray(m.vertices) > [0.3, 0.7, 0.1]) & (np.asarray(m.vertices) < [0.9, 1.3, 1.8])).all(1).sum()
    before = fuse(F, voxel=0.02, trunc=0.06)
    take_out(F, lambda im: [cv2.resize((im[..., 0] > 200).astype(np.uint8), (108, 108), interpolation=cv2.INTER_NEAREST) > 0], lambda *_: None)
    after = fuse(F, voxel=0.02, trunc=0.06)
    wall = lambda m: (np.abs(np.asarray(m.vertices)[:, 0]) < 0.03).sum()
    print("  places on the figure", inside(before), "then", inside(after), "on the wall", wall(before), "then", wall(after))
    assert inside(before) > 500 and inside(after) == 0
    assert wall(after) > 0.9 * wall(before)

    def careless(says):
        n = 0

        def find(im):
            nonlocal n
            n += 1
            return [cv2.resize(((im[..., 0] > 200) & says(n)).astype(np.uint8), (108, 108), interpolation=cv2.INTER_NEAREST) > 0]

        return find

    # One photo in three overlooks the figure: bits of it get through, and the vote takes them away.
    F = filmed()
    take_out(F, careless(lambda n: n % 3 > 0), lambda *_: None)
    give_back(F, [f.pose for f in F], log=lambda *_: None)
    bits = fuse(F, voxel=0.02, trunc=0.06)
    some, wall_then = inside(bits), wall(bits)
    bits.remove_vertices_by_mask(leftovers(bits.vertices, F, [f.pose for f in F]))
    print("  overlooked in one photo of three:", some, "places, after the vote", inside(bits), "on the wall", wall_then, "then", wall(bits))
    assert some > 200 and inside(bits) < 0.05 * some
    assert wall(bits) > 0.97 * wall_then
    # Only one photo in four takes it for somebody: then it is a thing, and stays whole.
    F = filmed()
    take_out(F, careless(lambda n: n % 4 == 0), lambda *_: None)
    give_back(F, [f.pose for f in F])
    thing = fuse(F, voxel=0.02, trunc=0.06)
    thing.remove_vertices_by_mask(leftovers(thing.vertices, F, [f.pose for f in F]))
    print("  taken for somebody in one photo of four:", inside(thing), "places stay")
    assert inside(thing) > 0.97 * inside(before)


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


def test_turned_photos():
    """A place found in a photo that was turned upright is the same place in the photo as it was."""
    im = np.zeros((480, 640))
    im[100, 500] = 1
    for k in range(4):
        y, x = np.argwhere(np.rot90(im, k) == 1)[0]
        assert np.allclose(_turn_back(np.array([[x + 0.5, y + 0.5]]), k), [500.5, 100.5])
    lying = np.eye(4)
    lying[:3, :3] = np.c_[[0, 0, -1], [1, 0, 0], [0, -1, 0]]  # the picture's x axis points down in the room
    top = np.zeros((480, 640))
    top[:, 0] = 1  # so its left side is up
    assert np.rot90(top, upright(lying))[0].all()


def test_sharper_depth():
    """The model's shapes come back to the sensor's distances, even if the model puts everything 2 cm too far."""
    rng = np.random.default_rng(0)
    true = np.fromfunction(lambda y, x: 1.5 + 0.0005 * x, (504, 672)).astype(np.float32)
    true[200:204] -= 0.3  # a rail, too thin for the sensor
    read = cv2.resize(true, (256, 192), interpolation=cv2.INTER_NEAREST) + rng.normal(0, 0.003, (192, 256)).astype(np.float32)
    trust = np.full(read.shape, 2, np.uint8)
    trust[:, :60] = 0
    d, t = tie(true + 0.02, read, trust)
    assert abs(np.median(d[300:, 200:] - true[300:, 200:])) < 0.001
    assert abs(np.median(d[200:204, 200:] - true[200:204, 200:])) < 0.004
    assert (t[:, :130] == 1).all() and (t[:, 200:] == 2).all()


def test_busy_chip():
    """A calculation that macOS broke off is done again. Any other error still comes through."""
    def breaks(*messages):
        left = list(messages)

        def work():
            if left:
                raise RuntimeError(left.pop())
            return 7
        return work

    assert patient(breaks("MPS command buffer execution failed", "MPS command buffer execution failed"), wait=0) == 7
    try:
        patient(breaks("out of memory"), wait=0)
    except RuntimeError as e:
        assert "memory" in str(e)
    else:
        raise AssertionError("the error got lost")


def test_drift():
    """A tracker that loses its way by 4 cm and 1.5 degrees is put right, to about a centimetre."""
    F = record(room(), walk(200)[:120])
    true = [f.pose.copy() for f in F]
    for i, f in enumerate(F):
        a = np.radians(1.5) * i / len(F)
        turn = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
        f.pose = f.pose.copy()
        f.pose[:3, :3] = turn @ f.pose[:3, :3]
        f.pose[:3, 3] = turn @ f.pose[:3, 3] + [0.06 * i / len(F), 0, 0]
    P, _ = correct(F, Settings(offset_mm=0), log=lambda *a: None)
    off = lambda Q: max(np.linalg.norm(q[:3, 3] - t[:3, 3]) for q, t in zip(Q, true))
    print(f"  off by {100 * off([f.pose for f in F]):.1f} cm before, {100 * off(P):.1f} cm after")
    assert off([f.pose for f in F]) > 0.04 and off(P) < 0.015


if __name__ == "__main__":
    for f in (test_app_file, test_turned_photos, test_sharper_depth, test_busy_chip, test_drift, test_outsiders, test_people, test_sizes):
        print(f.__name__)
        f()
        print("  passed")
