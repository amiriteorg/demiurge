"""Mark 12: how close is the splat to photos it never saw, and does it lie where the lines lie?   splat_check.py WORK 0 front_7000.ply eval_7000"""
import sys
from pathlib import Path

import cv2
import numpy as np

S, M, ply, ev = Path(sys.argv[1]), sys.argv[2], *sys.argv[3:5]
db = []
for p in sorted((S / "splat/out" / ev).glob("*.png")):
    a, b = cv2.imread(str(p)).astype(float), cv2.imread(str(next((S / "splat/set/images").rglob(p.stem + ".*")))).astype(float)
    if a.shape != b.shape:
        b = cv2.resize(b, a.shape[1::-1], interpolation=cv2.INTER_AREA)
    db.append(10 * np.log10(255**2 / ((a - b) ** 2).mean()))
print(f"{len(db)} photos that it never saw: PSNR {np.mean(db):.1f} dB, from {min(db):.1f} to {max(db):.1f}")

raw = (S / "splat/out" / ply).read_bytes()
end = raw.index(b"end_header\n") + 11
head = raw[:end].decode().split("\n")
n = next(int(x.split()[2]) for x in head if x.startswith("element vertex"))
names = [x.split()[2] for x in head if x.startswith("property float")]
v = np.frombuffer(raw, "<f4", n * len(names), end).reshape(n, -1)
c = {k: v[:, i] for i, k in enumerate(names)}
w = np.load(S / f"wall-{M}.npz")
MM, shape, x0, z0, z1 = float(w["MM"]), w["shape"], *(float(w[k]) for k in ("x0", "z0", "z1"))
i, j = ((z1 - z0 - c["z"]) * 1000 / MM).astype(int), (c["x"] * 1000 / MM).astype(int)
ok = (1 / (1 + np.exp(-c["opacity"])) > .5) & (i >= 0) & (j >= 0) & (i < (z1 - 5.5 - z0 + .2) * 1000 / MM) & (j < shape.shape[1]) & (abs(c["y"]) < .08)
e = 1000 * (-c["y"][ok] - shape[i[ok], j[ok]])
print(f"{n} blobs, {len(raw) / 1e6:.0f} MB. {ok.sum()} solid ones near the wall: middle {np.median(e):+.1f} mm off our wall, half within {np.median(abs(e)):.1f} mm")
