"""How far is a scan from the laser? See PREDICTION.md for what the numbers mean.

    python evaluate.py SURFACE.ply LASER.npz SCAN [--name NAME] [--out FILE.json]

SURFACE.ply is a mesh or a cloud of points in the scan's own world (metres, z up).
"""
import argparse
import json

import numpy as np
import open3d as o3d
from scipy.spatial import cKDTree

from load import load


def cloud(p, n=None, c=None):
    q = o3d.geometry.PointCloud(o3d.utility.Vector3dVector(np.asarray(p, float)))
    if n is not None:
        q.normals = o3d.utility.Vector3dVector(np.asarray(n, float))
    if c is not None:
        q.colors = o3d.utility.Vector3dVector(np.asarray(c, float))
    return q


def surface(path, step=0.01):
    """Evenly spread points on the scan's surface, about one per square centimetre."""
    m = o3d.io.read_triangle_mesh(str(path))
    if len(m.triangles):
        n = int(m.get_surface_area() / step**2)
        o3d.utility.random.seed(0)
        p = m.sample_points_uniformly(n)
    else:
        p = o3d.io.read_point_cloud(str(path)).voxel_down_sample(step)
    return p


def lay_over(ours, laser, frames, seed=None):
    """Rigid move that lays the laser cloud over our points: try turns about the vertical, then refine."""
    if seed is not None:
        T = np.array(seed)
    else:
        a = ours.voxel_down_sample(0.08)
        b = laser.voxel_down_sample(0.08)
        for c in (a, b):
            c.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(0.25, 30))
        fa, fb = (o3d.pipelines.registration.compute_fpfh_feature(c, o3d.geometry.KDTreeSearchParamHybrid(0.4, 100)) for c in (a, b))
        best = None
        tree = cKDTree(np.asarray(b.points))
        for s in range(6):
            o3d.utility.random.seed(s)
            r = o3d.pipelines.registration.registration_ransac_based_on_feature_matching(
                a, b, fa, fb, True, 0.12, o3d.pipelines.registration.TransformationEstimationPointToPoint(False), 3,
                [o3d.pipelines.registration.CorrespondenceCheckerBasedOnDistance(0.12)],
                o3d.pipelines.registration.RANSACConvergenceCriteria(400000, 0.999))
            tilt = np.degrees(np.arccos(np.clip(r.transformation[2, 2], -1, 1)))
            q = o3d.geometry.PointCloud(a).transform(r.transformation)
            score = (tree.query(np.asarray(q.points))[0] < 0.06).mean()
            if tilt < 5 and (best is None or score > best[0]):
                best = (score, r.transformation)
        print("  rough fit", round(best[0], 3))
        T = np.linalg.inv(best[1])
    # Move the laser onto our scan; refine our points against the laser's planes.
    M = np.linalg.inv(T)
    src = ours.voxel_down_sample(0.03)
    for d in (0.15, 0.08, 0.05, 0.03):
        k = o3d.pipelines.registration.TukeyLoss(d)
        M = o3d.pipelines.registration.registration_icp(
            src, laser, d, M, o3d.pipelines.registration.TransformationEstimationPointToPlane(k),
            o3d.pipelines.registration.ICPConvergenceCriteria(1e-7, 1e-7, 60)).transformation
    return np.linalg.inv(M)


def looked_at(laser_pts, frames, far=3.5, step=3):
    """Which laser points did the camera have in view, unblocked, nearer than `far`?

    The laser has blind spots too: under its tripod, and behind things. So a point also doesn't count
    when the phone itself reports something at least 30 cm in front of it.
    """
    seen = np.zeros(len(laser_pts), bool)
    for f in frames[::step]:
        w, h = f.size
        R, t = f.pose[:3, :3], f.pose[:3, 3]
        q = (laser_pts - t) @ R
        ok = np.flatnonzero((q[:, 2] > 0.2) & (q[:, 2] < far + 0.5))
        u = q[ok, 0] / q[ok, 2] * f.K[0, 0] + f.K[0, 2]
        v = q[ok, 1] / q[ok, 2] * f.K[1, 1] + f.K[1, 2]
        z = q[ok, 2]
        i = (u >= 0) & (u < w) & (v >= 0) & (v < h)
        own = f.depth()[0][v[i].astype(int), u[i].astype(int)]
        clear = (own <= 0) | (own > z[i] - 0.3)
        ok, u, v, z = ok[i], u[i].astype(int) // 2, v[i].astype(int) // 2, z[i]
        buf = np.full((h // 2) * (w // 2), np.inf)
        np.minimum.at(buf, v * (w // 2) + u, z)
        front = z < buf[v * (w // 2) + u] + 0.03
        seen[ok[front & clear & (z < far)]] = True
    return seen


def patches(p, n, size=0.25, flat=0.003, least=150):
    """Flat pieces of the laser's surface, about 25 cm wide: middle and direction."""
    out = []
    face = np.abs(n).argmax(1) * 2 + (np.take_along_axis(n, np.abs(n).argmax(1)[:, None], 1)[:, 0] > 0)
    key = np.c_[np.floor(p / size).astype(int), face]
    order = np.lexsort(key.T)
    cut = np.flatnonzero(np.any(np.diff(key[order], axis=0), axis=1)) + 1
    for idx in np.split(order, cut):
        if len(idx) < least:
            continue
        q = p[idx]
        c = np.median(q, 0)
        for _ in range(3):
            near = np.abs((q - c) @ _dir(q - c)) < 0.01
            if near.sum() < least:
                break
            q = q[near]
            c = q.mean(0)
        d = _dir(q - c)
        if len(q) < least or np.std((q - c) @ d) > flat:
            continue
        ev = np.linalg.eigvalsh(np.cov((q - c).T))
        if np.sqrt(ev[1]) < 0.035:  # a strip, not a patch
            continue
        d = d * np.sign(d @ np.median(n[idx], 0))
        out.append((c, d, len(q)))
    return out


def _dir(q):
    return np.linalg.svd(q.T @ q)[0][:, 2]


def tape(ours, on, laser_p, laser_n, apart=0.5):
    """Errors of the distances between flat pieces that face the same or opposite ways."""
    tree = cKDTree(ours)
    C, D, off = [], [], []
    for c, d, _ in patches(laser_p, laser_n):
        i = np.array(tree.query_ball_point(c, 0.12), int)
        if len(i) < 40:
            continue
        i = i[(on[i] @ d) > 0.8]
        s = (ours[i] - c) @ d
        s = s[np.abs(s) < 0.10]
        if len(s) < 40:
            continue
        C.append(c), D.append(d), off.append(np.median(s))
    C, D, off = np.array(C), np.array(D), np.array(off)
    a, b = np.triu_indices(len(C), 1)
    cos = (D[a] * D[b]).sum(1)
    gap = np.abs(((C[b] - C[a]) * D[a]).sum(1))
    k = (np.abs(cos) > 0.985) & (gap > apart)
    err = off[b][k] * np.sign(cos[k]) - off[a][k]
    return err, off, gap[k], cos[k] < 0


def together(files):
    """The pass marks' numbers for several rooms together. Every room counts the same, however large it is."""
    Z = [np.load(f) for f in files]

    def share(name, x):
        return 100 * float(np.mean([(z[name] < x).mean() for z in Z]))

    def below(name, part):
        """The value that this part of all cases stays under."""
        v = np.concatenate([z[name] for z in Z])
        w = np.concatenate([np.full(len(z[name]), 1 / len(z[name])) for z in Z])
        o = np.argsort(v)
        return 1000 * float(v[o][np.searchsorted(np.cumsum(w[o]) / w.sum(), part)])

    r = {"surface_mm_half": below("surface", 0.5), "surface_within_2cm": share("surface", 0.02), "tape_mm_half": below("tape", 0.5),
         "tape_mm_90": below("tape", 0.9), "found_2cm": share("found", 0.02)}
    return {k: round(v, 1) for k, v in r.items()}


def score(path, laser_npz, scan, seed=None, raw=None):
    z = np.load(laser_npz)
    frames = load(scan, 0.5)
    ours = surface(path)
    lp, lc = z["p"].astype(float), z["c"]
    laser = cloud(lp)
    if seed is not None:  # the laser saw the whole house; keep what is near the camera's path
        way = np.array([f.pose[:3, 3] for f in frames])
        at = lp @ np.array(seed)[:3, :3].T + np.array(seed)[:3, 3]
        laser = cloud(lp[np.all((at > way.min(0) - 5) & (at < way.max(0) + 5), 1)])
    # One laser point per centimetre is enough to compare with.
    laser = laser.voxel_down_sample(0.01)
    laser.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(0.03, 30))
    T = lay_over(ours, laser, frames, seed)
    laser.transform(T)
    p, n = np.asarray(laser.points), np.asarray(laser.normals).copy()
    near = np.all((p > np.asarray(ours.points).min(0) - 0.5) & (p < np.asarray(ours.points).max(0) + 0.5), 1)
    p, n = p[near], n[near]
    seen = looked_at(p, frames)
    # Laser normals face the camera that saw the point: the nearest one in front is close enough.
    eyes = np.array([f.pose[:3, 3] for f in frames])
    e = eyes[cKDTree(eyes).query(p)[1]]
    n *= np.sign(((e - p) * n).sum(1))[:, None]
    q = np.asarray(ours.points)
    if not ours.has_normals() or np.abs(np.asarray(ours.normals)).sum(1).mean() < 0.5:
        ours.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(0.04, 30))
    on = np.asarray(ours.normals).copy()
    on *= np.sign(((eyes[cKDTree(eyes).query(q)[1]] - q) * on).sum(1))[:, None]
    tree = cKDTree(p)
    dist, i = tree.query(q)
    err = np.abs(((q - p[i]) * n[i]).sum(1))
    beside = np.sqrt(np.maximum(dist**2 - err**2, 0))
    # Only judge where the laser has a surface right in front or behind, and nothing has been moved.
    covered = (beside < 0.025) & (dist < 0.10)
    back = cKDTree(q).query(p[seen])[0]
    te, off, gap, D = tape(q, on, p[seen], n[seen])
    if raw:
        np.savez(raw, surface=err[covered].astype(np.float32), tape=np.abs(te).astype(np.float32), found=back.astype(np.float32))
    r = {
        "surface_mm_half": 1000 * np.median(err[covered]),
        "surface_mm_90": 1000 * np.percentile(err[covered], 90),
        "surface_within_1cm": 100 * (err[covered] < 0.01).mean(),
        "surface_within_2cm": 100 * (err[covered] < 0.02).mean(),
        "not_judged": 100 * (~covered).mean(),
        "tape_mm_half": 1000 * np.median(np.abs(te)),
        "tape_mm_90": 1000 * np.percentile(np.abs(te), 90),
        # Facing surfaces, such as two walls: does the room come out too small (minus) or too big?
        "facing_mm_middle": 1000 * np.median(te[D]) if D.any() else np.nan,
        "facing_share": 100 * np.median(te[D] / gap[D]) if D.any() else np.nan,
        "patches": len(off),
        "tape_pairs": len(te),
        "patch_offset_mm_mean": 1000 * np.mean(off),
        "patch_offset_mm_std": 1000 * np.std(off),
        "found_2cm": 100 * (back < 0.02).mean(),
        "found_5cm": 100 * (back < 0.05).mean(),
        "area_m2": len(q) * 1e-4,
    }
    return {k: round(float(v), 2) for k, v in r.items()}, T


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("surface"), a.add_argument("laser"), a.add_argument("scan")
    a.add_argument("--name"), a.add_argument("--out"), a.add_argument("--seed", help="earlier result to start from")
    a = a.parse_args()
    seed = json.load(open(a.seed))["laser_to_scan"] if a.seed else None
    r, T = score(a.surface, a.laser, a.scan, seed)
    r["name"] = a.name or a.surface
    print(json.dumps(r, indent=1))
    if a.out:
        json.dump(r | {"laser_to_scan": T.tolist()}, open(a.out, "w"))
