"""Take the tracker's drift out of a whole recording at once.

The phone knows its way well over a second or two, and drifts over minutes. So the recording is cut
into short pieces. Each piece becomes a small cloud of points. Pieces that saw the same surfaces, or
the same details in two photos, pull on each other; neighbours in time hold on to each other; gravity
is trusted. One least-squares problem moves all pieces until the pulls are in balance.

The same problem also finds out whether the depth sensor reads too near or too far. If it does, a wall
seen from close by and from across the room lands in two places, and the tracker knows how far the phone
moved in between.
"""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

import cv2
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

from fuse import calmness, clean


@dataclass
class Settings:
    piece_s: float = 1.5  # length of a piece
    cell: float = 0.02  # one point per this many metres
    far: float = 3.5
    # How far a piece may sit from its neighbour, beyond what the tracker says (one standard deviation).
    step_mm: float = 6.0
    step_deg: float = 0.3
    tilt_deg: float = 0.5  # how well gravity is known
    plane_mm: float = 6.0  # noise of one surface match
    plane_worth: float = 1 / 40  # neighbouring points err together, so each counts for less
    photo_mm: float = 12.0  # noise of one matched photo detail, along the line of sight
    photo_side_mm: float = 5.0  # and across it: a photo tells directions far better than distances
    photo_worth: float = 1 / 20
    photo_every_s: float = 0.5
    photo_partners: int = 12
    photo_doubt: float = 2.5  # matches further apart than this many times their noise count for little
    # How wrong the depth sensor may be before looking: a share of the distance, and a fixed amount.
    scale_sd: float = 0.0  # stays off: the data can not tell it from a slow drift, see RESULT.md
    # What three rooms with a laser reference suggest for Apple's tablet of 2020. Held firmly: with 4 mm of
    # freedom the answer for the same room jumped between 3 and 12 mm when other settings changed.
    offset_mm: float = 8.0
    offset_sd_mm: float = 1.0
    rounds: tuple = (0.08, 0.05, 0.03, 0.03, 0.02, 0.02, 0.02)


def skew(v):
    z = np.zeros(len(v))
    return np.stack([z, -v[:, 2], v[:, 1], v[:, 2], z, -v[:, 0], -v[:, 1], v[:, 0], z], 1).reshape(-1, 3, 3)


def points_of(f, far, step=1):
    """Points and directions of one depth frame, in the world."""
    d, c = f.depth()
    d = clean(d, c, far=far)
    w, h = f.size
    u, v = np.meshgrid(np.arange(w) + 0.5, np.arange(h) + 0.5)
    P = np.stack([(u - f.K[0, 2]) / f.K[0, 0] * d, (v - f.K[1, 2]) / f.K[1, 1] * d, d], -1)
    a = np.zeros_like(P)
    b = np.zeros_like(P)
    a[:, 2:-2] = P[:, 4:] - P[:, :-4]
    b[2:-2] = P[4:] - P[:-4]
    n = np.cross(b, a)
    l = np.linalg.norm(n, axis=-1)
    whole = cv2.erode((d > 0).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    whole[:2] = whole[-2:] = whole[:, :2] = whole[:, -2:] = False
    ok = whole & (l > 1e-9)
    ok[::step, ::step] &= True
    n = n[ok] / l[ok][:, None]
    p = P[ok]
    n *= np.sign(-(n * p).sum(1))[:, None]  # towards the camera
    R, t = f.pose[:3, :3], f.pose[:3, 3]
    slant = -(n * p).sum(1) / np.linalg.norm(p, axis=1)
    k = slant > 0.25
    way = p @ R.T
    return (way + t)[k], (n @ R.T)[k], (slant / np.maximum(p[:, 2], 0.5) ** 2)[k], np.c_[way, way / p[:, 2:]][k]


def average(p, n, w, cell, *more):
    key = np.floor(p / cell).astype(np.int64)
    _, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.ravel()
    m = inv.max() + 1
    s = np.bincount(inv, w, m)
    mean = lambda x: np.stack([np.bincount(inv, w * x[:, i], m) / s for i in range(x.shape[1])], 1)
    q, d = mean(p), mean(n)
    l = np.linalg.norm(d, axis=1)
    keep = (l > 0.7) & (np.bincount(inv, minlength=m) >= 3)
    out = [q[keep], (d / l[:, None])[keep]]
    return out + [mean(x)[keep] for x in more]


def cut(frames, seconds):
    """Lists of frame numbers, one per piece; a gap in time or a leap in place starts a new one."""
    out, start = [[0]], frames[0].time
    for i in range(1, len(frames)):
        a, b = frames[i - 1], frames[i]
        dt = max(b.time - a.time, 1e-3)
        leap = np.linalg.norm(b.pose[:3, 3] - a.pose[:3, 3]) / dt > 2.5 or dt > 1.5
        if b.time - start > seconds or leap:
            out.append([])
            start = b.time
        out[-1].append(i)
    return [o for o in out if len(o) >= 3]


def photo_pulls(frames, s: Settings, match, log=print):
    """Details that two photos share: which two frames, and their places in the world as each of them saw them."""
    first, best = frames[0].time, {}
    every = max(s.photo_every_s, (frames[-1].time - first) / 200)  # the work grows fast with the number of photos
    for i, f in enumerate(frames):  # the sharpest photo of each stretch of time
        if f._photo is None or not f.extra.get("sharp_photo"):
            continue
        g = cv2.resize(cv2.cvtColor(f.photo(), cv2.COLOR_RGB2GRAY), (1280, 960), interpolation=cv2.INTER_AREA)
        k, sharp = int((f.time - first) / every), cv2.Laplacian(g, cv2.CV_32F).var()
        if k not in best or sharp > best[k][0]:
            best[k] = (sharp, i, g)
    views = []
    for _, i, g in best.values():
        f = frames[i].fine or frames[i]  # details sit on edges, where the plain depth picture says little
        d = clean(*f.depth(), far=s.far, jump=0.02)
        w, h = f.size
        u, v = (x.ravel() for x in np.meshgrid(np.linspace(0, w - 1, 20).astype(int), np.linspace(0, h - 1, 15).astype(int)))
        views.append((i, f, d, match.prepare(g, f.pose), _lift(f, d, u + 0.5, v + 0.5)))
    # Which photos look at the same things? Ask the nearest few of each.
    n = len(views)
    same = np.zeros((n, n))
    for a, (_, fa, _, _, (p, _, ok)) in enumerate(views):
        for b, (_, fb, d, _, _) in enumerate(views):
            if abs(fa.time - fb.time) < 2 * s.piece_s or fa.pose[:3, 2] @ fb.pose[:3, 2] < 0.6:
                continue
            q = (p[ok] - fb.pose[:3, 3]) @ fb.pose[:3, :3]
            q = q[q[:, 2] > 0.2]
            u, v = q[:, 0] / q[:, 2] * fb.K[0, 0] + fb.K[0, 2], q[:, 1] / q[:, 2] * fb.K[1, 1] + fb.K[1, 2]
            k = (u > 0) & (u < fb.size[0]) & (v > 0) & (v < fb.size[1])
            r = d[v[k].astype(int), u[k].astype(int)]
            same[a, b] = ((r > 0) & (np.abs(r - q[k, 2]) < 0.35)).sum() / len(p)
    same = np.minimum(same, same.T)
    ask = {(min(a, b), max(a, b)) for a in range(n) for b in np.argsort(-same[a])[: s.photo_partners] if same[a, b] > 0.1}
    out = []
    for a, b in sorted(ask):
        (i, fa, da, pa, _), (j, fb, db, pb, _) = views[a], views[b]
        ua, ub = match(pa, pb)  # places in the two photos, as a share of their width
        (A, va, oka), (B, vb, okb) = (_lift(f, d, *(u.T * f.size[0])) for f, d, u in ((fa, da, ua), (fb, db, ub)))
        ok = oka & okb
        if ok.sum() < 10:
            continue
        A, B, va, vb = A[ok], B[ok], va[ok], vb[ok]
        k = _agree(A, B)
        if k.sum() >= max(10, 0.25 * len(k)) and np.linalg.norm(np.median((A - B)[k], 0)) < 0.4:
            out.append((i, j, A[k], B[k], va[k], vb[k]))
    log(f"  photos: {n} used, {len(out)} of {len(ask)} pairs share details, {sum(len(o[2]) for o in out)} matches")
    return out


def _lift(f, d, u, v):
    """Places in the picture to places in the world, and how they move if the depth is a little wrong."""
    z = d[np.clip(v.astype(int), 0, f.size[1] - 1), np.clip(u.astype(int), 0, f.size[0] - 1)]
    ray = np.c_[(u - f.K[0, 2]) / f.K[0, 0], (v - f.K[1, 2]) / f.K[1, 1], np.ones(len(u))] @ f.pose[:3, :3].T
    way = ray * z[:, None]
    return way + f.pose[:3, 3], np.c_[way, ray], z > 0


def _agree(A, B, tol=0.03, tries=400):
    rng = np.random.default_rng(0)
    best = np.zeros(len(A), bool)
    for _ in range(tries):
        i = rng.choice(len(A), 3, False)
        R, t = rigid(A[i], B[i])
        ok = np.linalg.norm(A @ R.T + t - B, axis=1) < tol
        if ok.sum() > best.sum():
            best = ok
    if best.sum() >= 4:
        R, t = rigid(A[best], B[best])
        best = np.linalg.norm(A @ R.T + t - B, axis=1) < tol
    return best


def rigid(a, b):
    ca, cb = a.mean(0), b.mean(0)
    u, _, v = np.linalg.svd((a - ca).T @ (b - cb))
    R = v.T @ np.diag([1, 1, np.sign(np.linalg.det(v.T @ u.T))]) @ u.T
    return R, cb - R @ ca


def correct(frames, s: Settings = Settings(), log=print, match=None, pulls=None):
    """New camera poses for all frames, and a report with the depth sensor's own error.

    `match` finds the details that two photos share, see match.py. `pulls` skips that, if it was done before.
    """
    pieces = cut(frames, s.piece_s)
    clouds, calm = [], calmness(frames)
    for idx in pieces:
        got = [points_of(frames[i], s.far) for i in idx]
        p, n, w, v = (np.concatenate(x) for x in zip(*got))
        w = w * np.repeat(calm[idx], [len(g[0]) for g in got])
        clouds.append(average(p, n, w, s.cell, v) if len(p) else [np.zeros((0, 3)), np.zeros((0, 3)), np.zeros((0, 6))])
    N = len(pieces)
    mid = np.array([np.mean([frames[i].time for i in idx]) for idx in pieces])
    c0 = np.array([frames[idx[len(idx) // 2]].pose[:3, 3] for idx in pieces])  # turn about the camera's place
    R = np.tile(np.eye(3), (N, 1, 1))
    t = np.zeros((N, 3))  # x -> R (x - c0) + c0 + t
    if pulls is None:
        pulls = photo_pulls(frames, s, match, log) if match else []
    of = {i: k for k, idx in enumerate(pieces) for i in idx}
    pulls = [(of[i], of[j], *x, *(1 / calm[[i, j]])) for i, j, *x in pulls if i in of and j in of and of[i] != of[j]]
    first = np.array([0.0, s.offset_mm / 1000])
    bias = first.copy()  # true depth = read depth * (1 + bias[0]) + bias[1]
    fix = lambda x, v: x + bias[0] * v[:, :3] + bias[1] * v[:, 3:]
    move = lambda k, x: (x - c0[k]) @ R[k].T + c0[k] + t[k]
    report, crew = [], ThreadPoolExecutor()
    for tol in s.rounds:
        H = np.zeros((6 * N + 2, 6 * N + 2))
        g = np.zeros(6 * N + 2)
        P = [move(k, fix(c[0], c[2])) for k, c in enumerate(clouds)]
        D = [c[1] @ R[k].T for k, c in enumerate(clouds)]
        V = [np.c_[c[2][:, :3] @ R[k].T, c[2][:, 3:] @ R[k].T] for k, c in enumerate(clouds)]
        T = [cKDTree(p) if len(p) else None for p in P]
        lo = np.array([p.min(0) if len(p) else np.full(3, 1e9) for p in P])
        hi = np.array([p.max(0) if len(p) else np.full(3, -1e9) for p in P])
        res, pairs = [], 0

        def add(a, b, Ja, Jb, r, w, Jd=None):
            sa, sb = slice(6 * a, 6 * a + 6), slice(6 * b, 6 * b + 6)
            if Jd is not None:
                sd = slice(6 * N, 6 * N + 2)
                for z, J in ((sa, Ja), (sb, Jb)):
                    x = (J * w[:, None]).T @ Jd
                    H[z, sd] += x
                    H[sd, z] += x.T
                H[sd, sd] += (Jd * w[:, None]).T @ Jd
                g[sd] += Jd.T @ (w * r)
            H[sa, sa] += (Ja * w[:, None]).T @ Ja
            H[sb, sb] += (Jb * w[:, None]).T @ Jb
            x = (Ja * w[:, None]).T @ Jb
            H[sa, sb] += x
            H[sb, sa] += x.T
            g[sa] += Ja.T @ (w * r)
            g[sb] += Jb.T @ (w * r)

        def touch(ab):
            a, b = ab
            few = slice(None, None, max(1, len(P[b]) // 3000))
            q, e, vb = P[b][few], D[b][few], V[b][few]
            dist, i = T[a].query(q, distance_upper_bound=max(tol, 1.5 * s.cell))
            ok = np.isfinite(dist)
            q, e, i, vb = q[ok], e[ok], i[ok], vb[ok]
            n = D[a][i]
            ok = (n * e).sum(1) > 0.9
            q, i, n, vb = q[ok], i[ok], n[ok], vb[ok]
            if len(q) < 150:
                return None
            r = ((q - P[a][i]) * n).sum(1)
            ok = np.abs(r) < tol
            q, n, r = q[ok], n[ok], r[ok]
            dv = vb[ok] - V[a][i[ok]]
            Jd = np.c_[(dv[:, :3] * n).sum(1), (dv[:, 3:] * n).sum(1)]
            if len(q) < 150:
                return None
            w = (1 - (r / tol) ** 2) ** 2 * s.plane_worth / (s.plane_mm / 1000) ** 2
            return -np.c_[np.cross(q - c0[a] - t[a], n), n], np.c_[np.cross(q - c0[b] - t[b], n), n], r, w, Jd

        near = [(a, b) for a in range(N) for b in range(a + 1, N)
                if len(P[a]) and len(P[b]) and not np.any(lo[a] > hi[b] + tol) and not np.any(lo[b] > hi[a] + tol)]
        for (a, b), got in ((ab, got) for k in range(0, len(near), 256) for ab, got in zip(near[k : k + 256], crew.map(touch, near[k : k + 256]))):
            if got is not None:
                add(a, b, *got)
                res.append(np.abs(got[2]))
                pairs += 1
        far = []
        for a, b, A, B, va, vb, ha, hb in pulls:
            A, B = move(a, fix(A, va)), move(b, fix(B, vb))
            r = B - A
            far.append(np.linalg.norm(r, axis=1))
            # How sure each match is, in every direction: the two lines of sight are the weak ones.
            side, along = (s.photo_side_mm / 1000) ** 2 / 2, (s.photo_mm / 1000) ** 2 / 2
            C = np.zeros((len(A), 3, 3))
            for v, k, haste in ((va, a, ha), (vb, b, hb)):  # a photo taken in haste is blurred, and its place less sure
                d = v[:, :3] @ R[k].T
                d /= np.linalg.norm(d, axis=1, keepdims=True)
                C += haste * (side * np.eye(3) + (along - side) * d[:, :, None] * d[:, None, :])
            L = np.linalg.cholesky(np.linalg.inv(C))
            z = np.einsum("nij,ni->nj", L, r)
            w = s.photo_worth / (1 + (z**2).sum(1) / s.photo_doubt**2) ** 2
            Sa, Sb = -skew(A - c0[a] - t[a]), -skew(B - c0[b] - t[b])
            for ax in range(3):
                e = L[:, :, ax]
                add(a, b, -np.c_[np.einsum("ni,nij->nj", e, Sa), e], np.c_[np.einsum("ni,nij->nj", e, Sb), e], z[:, ax], w)
        # Neighbours in time hold on to each other, more loosely the longer the gap.
        for a in range(N - 1):
            b = a + 1
            gap = max(1.0, (mid[b] - mid[a]) / s.piece_s)
            wr, wt = 1 / (np.radians(s.step_deg) ** 2 * gap), 1 / ((s.step_mm / 1000) ** 2 * gap)
            ra, rb = Rotation.from_matrix(R[a]).as_rotvec(), Rotation.from_matrix(R[b]).as_rotvec()
            I = np.eye(3)
            arm = c0[b] - c0[a]
            Z = np.zeros((3, 3))
            add(a, b, np.c_[-I, Z], np.c_[I, Z], rb - ra, np.full(3, wr))
            # Piece a's move, applied where b stands, should be b's move.
            at_b = (arm @ R[a].T) - arm + t[a]
            add(a, b, np.c_[skew(arm[None])[0], -I], np.c_[Z, I], t[b] - at_b, np.full(3, wt))
        for k in range(N):
            rv = Rotation.from_matrix(R[k]).as_rotvec()
            w = 1 / np.radians(s.tilt_deg) ** 2
            for ax in (0, 1):
                H[6 * k + ax, 6 * k + ax] += w
                g[6 * k + ax] += w * rv[ax]
        H[:6, :6] += np.eye(6) * 1e8  # the first piece stays where it is
        for i, sd in enumerate((s.scale_sd, s.offset_sd_mm / 1000)):
            H[6 * N + i, 6 * N + i] += 1 / max(sd, 1e-9) ** 2
            g[6 * N + i] += (bias[i] - first[i]) / max(sd, 1e-9) ** 2
        x = -np.linalg.solve(H + 1e-6 * np.eye(6 * N + 2), g)
        bias += x[6 * N :]
        x = x[: 6 * N].reshape(N, 6)
        for k in range(N):
            R[k] = Rotation.from_rotvec(x[k, :3]).as_matrix() @ R[k]
            t[k] += x[k, 3:]
        r = np.concatenate(res) if res else np.zeros(1)
        report.append({"tolerance_mm": tol * 1000, "pairs": pairs, "surface_gap_mm": round(1000 * float(np.median(r)), 2),
                       "photo_gap_mm": round(1000 * float(np.median(np.concatenate(far))), 2) if far else None,
                       "depth_share": round(100 * float(bias[0]), 2), "depth_offset_mm": round(1000 * float(bias[1]), 1),
                       "largest_step_mm": round(1000 * float(np.abs(x[:, 3:]).max()), 2)})
        log("  ", report[-1])
    # Every frame gets the move of its time, blended between pieces.
    from scipy.spatial.transform import Slerp

    out = []
    turn = Slerp(mid, Rotation.from_matrix(R)) if N > 1 else None
    for f in frames:
        s_ = np.clip(f.time, mid[0], mid[-1])
        k = np.clip(np.searchsorted(mid, s_) - 1, 0, max(N - 2, 0))
        if N > 1:
            u = (s_ - mid[k]) / (mid[k + 1] - mid[k])
            Q = turn(s_).as_matrix()
            x = f.pose[:3, 3]
            ma, mb = move(k, x[None])[0], move(k + 1, x[None])[0]
            place = (1 - u) * ma + u * mb
        else:
            Q, place = R[0], move(0, f.pose[:3, 3][None])[0]
        p = np.eye(4)
        p[:3, :3] = Q @ f.pose[:3, :3]
        p[:3, 3] = place
        out.append(p)
    shift = np.linalg.norm(t, axis=1)
    return out, {"pieces": N, "depth": bias.tolist(), "rounds": report, "largest_move_mm": round(1000 * float(shift.max()), 1),
                 "largest_turn_deg": round(float(np.degrees(np.linalg.norm(Rotation.from_matrix(R).as_rotvec(), axis=1)).max()), 2)}


def spread_to(frames, some, P):
    """Poses for all frames, from the corrected poses of some of them: each takes the move of its time."""
    from scipy.spatial.transform import Slerp

    t = np.array([f.time for f in some])
    X = np.array([p @ np.linalg.inv(f.pose) for f, p in zip(some, P)])
    turn = Slerp(t, Rotation.from_matrix(X[:, :3, :3]))
    out = []
    for f in frames:
        s = np.clip(f.time, t[0], t[-1])
        k = int(np.clip(np.searchsorted(t, s) - 1, 0, len(t) - 2))
        u = (s - t[k]) / max(t[k + 1] - t[k], 1e-9)
        x = f.pose[:3, 3]
        p = np.eye(4)
        p[:3, :3] = turn(s).as_matrix() @ f.pose[:3, :3]
        p[:3, 3] = (1 - u) * (X[k, :3, :3] @ x + X[k, :3, 3]) + u * (X[k + 1, :3, :3] @ x + X[k + 1, :3, 3])
        out.append(p)
    return out
