"""The laser's view of a public room, for evaluate.py.

    python laser.py VIDEO_ID OUT.npz

Loads the laser stations of an ARKitScenes visit from Apple, about 2 GB each, and keeps one point per 5 mm.

The stations are stored in one common frame already. The `_pose.txt` beside each says where the scanner stood, and
must NOT be applied again: that turns the stations against each other. Our first two results were measured that way,
see RESULT-2.md. So this program checks that the stations lie on each other, and stops if they don't.
"""
import csv
import io
import sys
import urllib.request

import numpy as np
from scipy.spatial import cKDTree

AT = "https://docs-assets.developer.apple.com/ml-research/datasets/arkitscenes/v1/raw/"
POINT = np.dtype([("p", "<f8", 3), ("c", "u1", 4), ("quality", "<f8"), ("radius", "<f8")])


def table(name):
    return list(csv.reader(io.StringIO(urllib.request.urlopen(AT + name).read().decode())))


def thin(p, c, cell=0.005):
    _, u = np.unique(np.floor(p / cell).astype(np.int64), axis=0, return_index=True)
    return p[u], c[u]


def station(visit, i):
    """One station: its number of points, and the thinned points and colours."""
    f = urllib.request.urlopen(f"{AT}laser_scanner_point_clouds/{visit}/{i}.ply")
    while not (line := f.readline().strip()).startswith(b"end_header"):
        if line.startswith(b"element vertex"):
            n = left = int(line.split()[-1])
    parts = []
    while left:
        k = min(left, 2_000_000)
        b = bytearray()
        while len(b) < k * POINT.itemsize:
            got = f.read(k * POINT.itemsize - len(b))
            if not got:
                raise EOFError(f"station {i} ended early")
            b += got
        a = np.frombuffer(bytes(b), POINT)
        parts.append(thin(a["p"].copy(), a["c"][:, :3].copy()))
        left -= k
    return n, *thin(*(np.concatenate(x) for x in zip(*parts)))


def overlap(stations, near=0.03):
    """For each station, the share of its points that lie within `near` of another one."""
    P = [p[:: max(1, len(p) // 150_000)] for p, _ in stations]
    T = [cKDTree(p) for p in P]
    return [float(np.mean(np.min([t.query(p[::10])[0] for j, t in enumerate(T) if j != i], 0) < near)) for i, p in enumerate(P)]


def main(video, out):
    visit = next(r[1] for r in table("metadata.csv") if r[0] == video)
    ids = [r[0] for r in table("laser_scanner_point_clouds/laser_scanner_point_clouds_mapping.csv") if r[1].strip().isdigit() and int(r[1]) == int(float(visit))]
    found, sizes = [], set()
    for i in ids:
        head = urllib.request.Request(f"{AT}laser_scanner_point_clouds/{visit}/{i}.ply", method="HEAD")
        size = urllib.request.urlopen(head).headers["Content-Length"]
        if size in sizes:  # some stations are listed twice, under two numbers
            continue
        sizes.add(size)
        n, p, c = station(visit, i)
        found.append((p, c))
        print(f"station {i}: {n} points, {len(p)} kept", flush=True)
    if len(found) > 1:
        share = overlap(found)
        print("lying on another station:", [f"{100 * s:.0f} %" for s in share])
        if np.median(share) < 0.4:
            sys.exit("The stations don't lie on each other. Don't measure with this.")
    p, c = thin(*(np.concatenate(x) for x in zip(*found)))
    o = np.floor(np.median(p, 0))
    np.savez_compressed(out, p=(p - o).astype(np.float32), c=c, o=o)
    print(f"{video}: {len(p)} points from {len(found)} stations")


if __name__ == "__main__":
    main(*sys.argv[1:3])
