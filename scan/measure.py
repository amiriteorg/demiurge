"""What a robot's designer wants to know about a home: sizes, heights, and where a body fits.

    python measure.py SCAN_FOLDER [--width 0.53] [--turn 0.735]

Reads surface.ply from scan.py. Writes sizes.json and plan.png.
"""
import argparse
import json
from pathlib import Path

import cv2
import numpy as np
import open3d as o3d
from scipy import ndimage

CELL = 0.02


def points(folder, step=0.01):
    m = o3d.io.read_triangle_mesh(str(Path(folder) / "surface.ply"))
    m.compute_triangle_normals()
    o3d.utility.random.seed(0)
    c = m.sample_points_uniformly(int(m.get_surface_area() / step**2), use_triangle_normal=True)
    way = np.load(Path(folder) / "poses.npz")["poses"]
    p, n = np.asarray(c.points), np.asarray(c.normals).copy()
    eyes = way[:: max(1, len(way) // 300), :3, 3]
    from scipy.spatial import cKDTree

    # The surface knows its two sides. Which of them is the front, the camera's places tell.
    if (((eyes[cKDTree(eyes).query(p)[1]] - p) * n).sum(1) > 0).mean() < 0.5:
        n = -n
    return p, n, way


def wall_turn(n):
    """Turn about the vertical that lines the walls up with x and y."""
    k = np.abs(n[:, 2]) < 0.15
    a = np.degrees(np.arctan2(n[k, 1], n[k, 0])) % 90
    h = np.histogram(a, 360, (0, 90))[0].astype(float)
    h = ndimage.gaussian_filter1d(h, 3, mode="wrap")
    best = (h.argmax() + 0.5) / 4
    near = (a - best + 45) % 90 - 45
    best += np.median(near[np.abs(near) < 3])
    c, s = np.cos(np.radians(-best)), np.sin(np.radians(-best))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def levels(z, least, step=0.01):
    """Heights at which many points lie, as (height, how many)."""
    lo = z.min() - 0.05
    h = np.bincount(((z - lo) / step).astype(int)).astype(float)
    s = ndimage.gaussian_filter1d(h, 1.0)
    top = np.flatnonzero((s >= ndimage.maximum_filter1d(s, 7)) & (s > 0))
    out = []
    for i in top:
        k = np.abs(z - (lo + (i + 0.5) * step)) < 0.02
        if k.sum() >= least:
            out.append((float(np.median(z[k])), int(k.sum())))
    return out


def floor_of(p, n, way):
    up = p[(n[:, 2] > 0.95) & (p[:, 2] < np.median(way[:, 2, 3]) - 0.6), 2]
    L = levels(up, 0.12 * len(up))
    return min(L)[0] if L else float(np.percentile(up, 5))


def flats(p, n, z0, least=0.08):
    """Level surfaces above the floor: worktops, tables, shelves, seats."""
    k = (n[:, 2] > 0.95) & (p[:, 2] > z0 + 0.12) & (p[:, 2] < z0 + 2.1)
    q = p[k]
    out, used = [], np.zeros(len(q), bool)
    lo = q[:, :2].min(0) - 0.1
    for h, _ in sorted(levels(q[:, 2], least / 1e-4 * 0.8), key=lambda x: -x[1]):
        i = np.flatnonzero((np.abs(q[:, 2] - h) < 0.015) & ~used)
        if len(i) < least / 1e-4 * 0.8:
            continue
        g = ((q[i, :2] - lo) / CELL).astype(int)
        im = np.zeros(g.max(0) + 3, bool)
        im[g[:, 0], g[:, 1]] = True
        im = ndimage.binary_closing(im, iterations=1)
        lab, m = ndimage.label(im)
        for j in range(1, m + 1):
            c = np.argwhere(lab == j)
            if len(c) * CELL**2 < least:
                continue
            (cx, cy), (a, b), t = cv2.minAreaRect(c.astype(np.float32))
            here = i[lab[g[:, 0], g[:, 1]] == j]
            used[here] = True
            out.append({"height_cm": round(100 * (float(np.median(q[here, 2])) - z0), 1),
                        "size_cm": sorted([round(100 * (a + 1) * CELL), round(100 * (b + 1) * CELL)], reverse=True),
                        "area_m2": round(len(c) * CELL**2, 2),
                        "at_m": [round(float(cx * CELL + lo[0]), 2), round(float(cy * CELL + lo[1]), 2)]})
    return sorted(out, key=lambda x: -x["area_m2"])


def walls(p, n, z0, least=0.8):
    """Large upright planes along x and y, and the clear distances between those that face each other."""
    out = []
    for ax in (0, 1):
        o = 1 - ax
        found = []
        for sign in (1, -1):
            q = p[(sign * n[:, ax] > 0.95) & (p[:, 2] > z0 + 0.1)]
            if len(q) < least / 1e-4:
                continue
            for x, m in levels(q[:, ax], least / 1e-4):
                w = q[np.abs(q[:, ax] - x) < 0.02]
                found.append((x, sign, m * 1e-4, np.percentile(w[:, o], 3), np.percentile(w[:, o], 97)))
        for a in found:
            for b in found:
                if a[1] == 1 and b[1] == -1 and b[0] - a[0] > 0.5:
                    share = min(a[4], b[4]) - max(a[3], b[3])
                    if share > 0.4:
                        out.append({"along": "xy"[ax], "cm": round(100 * (b[0] - a[0]), 1), "from_m": round(a[0], 3), "to_m": round(b[0], 3),
                                    "face_each_other_over_cm": round(100 * share), "areas_m2": [round(a[2], 1), round(b[2], 1)]})
    return sorted(out, key=lambda x: -min(x["areas_m2"]))


def floor_plan(p, n, z0, high=1.9, low=0.03):
    """Where the floor was seen, what stands on it, and how much room there is around every place."""
    lo, hi = p[:, :2].min(0) - 0.1, p[:, :2].max(0) + 0.1
    shape = np.ceil((hi - lo) / CELL).astype(int) + 1
    put = lambda q: np.bincount(np.ravel_multi_index(((q[:, :2] - lo) / CELL).astype(int).T, shape), minlength=shape.prod()).reshape(shape)
    h = p[:, 2] - z0
    stuff = put(p[(h > low) & (h < high)]) >= 2
    floor = put(p[(np.abs(h) < low) & (n[:, 2] > 0.8)]) >= 1
    floor = ndimage.binary_closing(floor, iterations=2) & ~stuff
    stuff = ndimage.binary_opening(stuff, np.ones((2, 2))) | (put(p[(h > low) & (h < high)]) >= 4)
    # Small holes in the floor are shadows of the scan. Large ones are unknown, and unknown isn't free.
    lab, m = ndimage.label(~floor & ~stuff)
    size = np.bincount(lab.ravel())
    fill = np.isin(lab, np.flatnonzero(size < 0.25 / CELL**2)) & (lab > 0)
    free = floor | fill
    room = ndimage.distance_transform_edt(free) * CELL
    return lo, floor, stuff, free, room


def passages(room, free, lo, least_room=0.28, least_area=0.02):
    """Narrow places: flood the plan from its widest spots and note where two floods meet."""
    order = np.argsort(-room.ravel())
    order = order[room.ravel()[order] > 0.1]
    W = room.shape[1]
    boss, peak, area = {}, {}, {}

    def root(i):
        while boss[i] != i:
            boss[i] = boss[boss[i]]
            i = boss[i]
        return i

    out = []
    flat = room.ravel()
    for i in order:
        boss[i], peak[i], area[i] = i, flat[i], 1
        for j in (i - 1, i + 1, i - W, i + W, i - W - 1, i - W + 1, i + W - 1, i + W + 1):
            if j not in boss:
                continue
            a, b = root(i), root(j)
            if a == b:
                continue
            if peak[a] < peak[b]:
                a, b = b, a
            if peak[b] > least_room and area[b] * CELL**2 > least_area and peak[b] - flat[i] > 0.04:
                out.append({"width_cm": round(200 * float(flat[i])), "at_m": [round(float(i // W * CELL + lo[0]), 2), round(float(i % W * CELL + lo[1]), 2)]})
            boss[b] = a
            area[a] += area[b]
    return out


def width_at(q, at, step=5):
    """The clear width of a passage, from the points themselves: the narrowest way across."""
    d = q[:, :2] - at
    d = d[np.hypot(*d.T) < 0.9]
    best = None
    for t in np.radians(np.arange(0, 180, step)):
        a, b = d @ [np.cos(t), np.sin(t)], d @ [-np.sin(t), np.cos(t)]
        a = a[np.abs(b) < 0.06]
        l, r = np.sort(-a[a < 0]), np.sort(a[a > 0])
        if len(l) > 40 and len(r) > 40:  # a few loose points don't make a door frame
            w = l[len(l) // 50 + 5] + r[len(r) // 50 + 5]
            best = w if best is None else min(best, w)
    return best


def draw(path, lo, floor, stuff, room, free, tight, need, turn, flat):
    """A plan: white walls and furniture on black, cyan where the body can go."""
    im = np.zeros((*room.shape, 3), np.uint8)
    im[free] = (45, 45, 45)
    can = ndimage.distance_transform_edt(room < need / 2) * CELL <= need / 2
    im[free & can] = (90, 78, 0)
    im[room >= turn / 2] = (207, 184, 0)
    im[stuff] = (255, 255, 255)
    im = np.ascontiguousarray(np.rot90(im))
    s = max(1, 1100 // max(im.shape[:2]))
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_NEAREST)
    H = room.shape[1]
    spot = lambda q: (int((q[0] - lo[0]) / CELL * s), int((H - (q[1] - lo[1]) / CELL) * s))
    for t in tight:
        cv2.circle(im, spot(t["at_m"]), 6, (238, 217, 76), 2, cv2.LINE_AA)
        cv2.putText(im, f'{t["width_cm"]:.0f}', (spot(t["at_m"])[0] + 10, spot(t["at_m"])[1] + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (238, 217, 76), 1, cv2.LINE_AA)
    for f in flat[:12]:
        cv2.putText(im, f'{f["height_cm"]:.0f}', spot(f["at_m"]), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (120, 120, 120), 1, cv2.LINE_AA)
    x = int(1 / CELL * s)
    cv2.line(im, (15, im.shape[0] - 15), (15 + x, im.shape[0] - 15), (255, 255, 255), 2)
    cv2.putText(im, "1 m", (20, im.shape[0] - 24), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    cv2.imwrite(str(path), im)


def measure(folder, need=0.53, turn=0.735, log=print):
    p, n, way = points(folder)
    R = wall_turn(n)
    p, n = p @ R.T, n @ R.T
    way = R @ way[:, :3, 3:4]
    z0 = floor_of(p, n, np.concatenate([np.zeros((len(way), 3, 3)), way], 2))
    lo, floor, stuff, free, room = floor_plan(p, n, z0)
    tight = passages(room, free, lo)
    h = p[:, 2] - z0
    for t in tight:
        w = width_at(p[(h > 0.1) & (h < 1.9)], np.array(t["at_m"]))
        t["width_cm"] = round(100 * float(w), 1) if w else t["width_cm"]
    down = p[(n[:, 2] < -0.95) & (p[:, 2] > z0 + 1.6), 2]
    L = levels(down, 0.2 * len(down)) if len(down) > 2000 else []
    flat = flats(p, n, z0)
    fits = room >= need / 2
    lab, m = ndimage.label(fits)
    big = np.bincount(lab.ravel())[1:].max() if m else 0
    r = {"ceiling_cm": round(100 * (max(L, key=lambda x: x[1])[0] - z0), 1) if L else None,
         "wall_to_wall": walls(p, n, z0)[:12], "level_surfaces": flat[:25], "passages": sorted(tight, key=lambda x: x["width_cm"]),
         "floor_seen_m2": round(float(floor.sum()) * CELL**2, 2), "floor_free_m2": round(float(free.sum()) * CELL**2, 2),
         f"middle_of_a_{100 * need:.0f}_cm_body_m2": round(float(fits.sum()) * CELL**2, 2), "largest_connected_part_m2": round(float(big) * CELL**2, 2),
         f"can_turn_with_{100 * turn:.0f}_cm_m2": round(float((room >= turn / 2).sum()) * CELL**2, 2),
         "turned_to_walls": R.tolist(), "floor_z": z0}
    draw(Path(folder) / "plan.png", lo, floor, stuff, room, free, tight, need, turn, flat)
    json.dump(r, open(Path(folder) / "sizes.json", "w"), indent=1)
    return r


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("folder"), a.add_argument("--width", type=float, default=0.53), a.add_argument("--turn", type=float, default=0.735)
    a = a.parse_args()
    r = measure(a.folder, a.width, a.turn)
    print(json.dumps({k: v for k, v in r.items() if k != "turned_to_walls"}, indent=1))
