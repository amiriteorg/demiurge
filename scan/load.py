"""One way to read every scan: a list of frames with depth, trust, camera and pose.

World: metres, z up. Camera: x right, y down, z forward (pose = camera to world).
"""
from __future__ import annotations

import json
import struct
import zlib
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np
from scipy.spatial.transform import Rotation, Slerp


@dataclass
class Frame:
    time: float
    pose: np.ndarray  # 4x4
    K: np.ndarray  # 3x3, in depth pixels (pixel centres at whole numbers + 0.5)
    size: tuple[int, int]  # depth width, height
    _depth: object = None
    _photo: object = None  # callable that returns RGB, any size with the same view
    ev: float = 0.0  # how much darker than metered the picture came out, in stops
    extra: dict = field(default_factory=dict)
    fine: "Frame | None" = None  # the same moment with a sharper depth picture, see sharpen.py

    def depth(self):
        """Depth in metres and trust 0..2, both height x width."""
        return self._depth()

    def photo(self):
        return None if self._photo is None else self._photo()


def _k(fx, fy, cx, cy):
    return np.array([[fx, 0, cx], [0, fy, cy], [0, 0, 1.0]])


def load(path, every: float = 0.0) -> list[Frame]:
    """Read a scan. `every` keeps at most one depth frame per that many seconds."""
    path = Path(path)
    if path.is_dir():
        frames = arkitscenes(path)
    elif path.open("rb").read(8) == b"DEMISCAN":
        frames = homescan(path)
    else:
        frames = bonkcap(path)
    if every <= 0:
        return frames
    keep, last = [], -1e9
    for f in frames:
        if f.time - last >= every - 1e-3 or f._photo is not None and f.extra.get("sharp_photo"):
            keep.append(f)
            last = f.time if f.time - last >= every - 1e-3 else last
    return keep


# --- Bonk Scan -----------------------------------------------------------------

# ARKit world is y up and its camera looks down -z with y up.
_Y_UP = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
_GL = np.diag([1.0, -1, -1, 1])


def homescan(path: Path) -> list[Frame]:
    """A `.scan` file: raw depth and the calmest photos. The format is described in app/BonkScan/HomeRecorder.swift.

    A file that ends in the middle, because the app was stopped, gives everything up to there.
    """
    raw = np.memmap(path, np.uint8, "r")
    at, depths, photos = 8, [], {}
    while at + 12 <= len(raw):
        kind = bytes(raw[at : at + 4]).decode("ascii", "replace")
        n, m = struct.unpack("<II", bytes(raw[at + 4 : at + 12]))
        if at + 12 + n + m > len(raw):
            break
        head = json.loads(bytes(raw[at + 12 : at + 12 + n]))
        data = (at + 12 + n, m)
        if kind == "HEAD" and head["format"] != "demiurge-scan/1":
            raise ValueError(f"unknown scan format {head['format']}")
        if kind == "DPTH":
            depths.append((head, data))
        elif kind == "PHOT":
            photos[head["time"]] = (head, data)
        at += 12 + n + m

    out, used = [], set()
    for head, (a, m) in sorted(depths, key=lambda x: x[0]["time"]):
        t = head["time"]
        if t in used:  # the photo's moment was also due as a depth picture
            continue
        used.add(t)
        w, h = head["width"], head["height"]

        def depth(a=a, m=m, w=w, h=h):
            b = np.frombuffer(zlib.decompress(bytes(raw[a : a + m]), -15), np.uint8)
            return b[: w * h * 2].view("<u2").reshape(h, w).astype(np.float32) / 1000, b[w * h * 2 :].reshape(h, w)

        photo, extra = None, {}
        if t in photos:
            p, (b, k) = photos[t]

            def photo(b=b, k=k):
                im = cv2.imdecode(np.array(raw[b : b + k]), cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
                return im[:, :, ::-1]

            extra = {"blur_px": p.get("blur_px"), "iso": p.get("iso")}
        pose = _Y_UP @ np.array(head["pose"], float).reshape(4, 4).T @ _GL
        out.append(Frame(t, pose, _k(*head["lens"]), (w, h), depth, photo, head.get("exposure_offset") or 0.0,
                         {"index": len(out), "sharp_photo": t in photos, "exposure_s": head.get("exposure_s"),
                          "depth_kind": head.get("depth_kind"), **extra}))
    return out


def bonkcap(path: Path) -> list[Frame]:
    raw = np.memmap(path, np.uint8, "r")
    assert bytes(raw[:8]) == b"BONKCAP1", "not a .bonkcap file"
    n = struct.unpack("<I", bytes(raw[8:12]))[0]
    head = json.loads(bytes(raw[12 : 12 + n]))
    base = 12 + n
    photos = _photos(path.with_suffix(".photos"))
    out = []
    for i, m in enumerate(head["frames"]):
        extra = m.get("extra") or {}
        if extra.get("tracking") not in (None, "normal"):
            continue
        w, h = m["width"], m["height"]
        cw, ch = m["color_width"] or w, m["color_height"] or h

        def chunk(m=m):
            a = base + m["offset"]
            return np.frombuffer(zlib.decompress(bytes(raw[a : a + m["length"]]), -15), np.uint8)

        def depth(m=m, w=w, h=h, chunk=chunk):
            b = chunk()
            d = b[: w * h * 2].view("<u2").reshape(h, w).astype(np.float32) / 1000
            c = b[w * h * 2 : w * h * 3].reshape(h, w) if m["has_confidence"] else np.full((h, w), 2, np.uint8)
            return d, c

        def small(m=m, w=w, h=h, cw=cw, ch=ch, chunk=chunk):
            b = chunk()
            a = w * h * (3 if m["has_confidence"] else 2)
            return b[a : a + cw * ch * 3].reshape(ch, cw, 3)

        k = m["intrinsics"]
        pose = _Y_UP @ np.array(m["pose"], float).reshape(4, 4).T @ _GL
        out.append(
            Frame(m["timestamp"], pose, _k(k["fx"], k["fy"], k["cx"], k["cy"]), (w, h), depth,
                  photos.get(i, small), extra.get("exposure_offset") or 0.0,
                  {"index": i, "sharp_photo": i in photos, "exposure_s": extra.get("exposure_s")})
        )
    return out


def _photos(path: Path) -> dict:
    if not path.exists():
        return {}
    raw = np.memmap(path, np.uint8, "r")
    n = struct.unpack("<I", bytes(raw[8:12]))[0]
    head = json.loads(bytes(raw[12 : 12 + n]))
    base = 12 + n

    def get(p):
        a = base + p["offset"]
        im = cv2.imdecode(np.array(raw[a : a + p["length"]]), cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
        return im[:, :, ::-1]

    return {p["frame"]: (lambda p=p: get(p)) for p in head["photos"]}


# --- ARKitScenes (Apple's public scans with a laser reference) --------------------


def arkitscenes(path: Path) -> list[Frame]:
    vid = path.name
    t = np.loadtxt(path / "lowres_wide.traj")
    w2c = np.tile(np.eye(4), (len(t), 1, 1))
    w2c[:, :3, :3] = Rotation.from_rotvec(t[:, 1:4]).as_matrix()
    w2c[:, :3, 3] = t[:, 4:7]
    c2w = np.linalg.inv(w2c)
    turn = Slerp(t[:, 0], Rotation.from_matrix(c2w[:, :3, :3]))

    def pose(s):
        p = np.eye(4)
        p[:3, :3] = turn(s).as_matrix()
        p[:3, 3] = [np.interp(s, t[:, 0], c2w[:, a, 3]) for a in range(3)]
        return p

    stamp = lambda f: float(f.stem.split("_")[1])
    wide = {stamp(f): f for f in (path / "wide").glob("*.*g")}
    ks = {stamp(f): f for f in (path / "lowres_wide_intrinsics").glob("*.pincam")}
    kt = np.array(sorted(ks))
    out = []
    for f in sorted((path / "lowres_depth").glob("*.png"), key=stamp):
        s = stamp(f)
        if not t[0, 0] <= s <= t[-1, 0]:
            continue
        w, h, fx, fy, cx, cy = np.loadtxt(ks[kt[np.abs(kt - s).argmin()]])
        # The principal point counts from the centre of the first full-size pixel, scaled by 1/7.5.
        K = _k(fx, fy, cx + 0.5 * w / 1920, cy + 0.5 * h / 1440)

        def depth(f=f):
            d = cv2.imread(str(f), cv2.IMREAD_UNCHANGED).astype(np.float32) / 1000
            return d, cv2.imread(str(path / "confidence" / f.name), cv2.IMREAD_UNCHANGED)

        photo = (lambda p=wide[s]: cv2.imread(str(p))[:, :, ::-1]) if s in wide else None
        out.append(Frame(s, pose(s), K, (int(w), int(h)), depth, photo, 0.0,
                         {"index": len(out), "sharp_photo": s in wide, "name": f"{vid}_{s:.3f}"}))
    return out
