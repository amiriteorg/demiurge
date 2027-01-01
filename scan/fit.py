"""Which pictures were taken from another place than the recording says?

In front of a bare wall the phone can lose its way by ten centimetres within a second, and find it again later.
Such a stretch is too quick for poses.py to bend back, and it would build a second wall in front of the real one.
So every picture is held against all the others that looked at the same places at another time, and each of them
votes: how far off is this surface? Pictures that most others contradict are left out. Where nobody else
looked, nobody votes, and the picture stays.
"""
import numpy as np

from fuse import clean


def misfit(frames, poses, bias=(0, 0), far=3.0, points=250, judge_every=0.6, apart=4.0, reach=0.2, seed=0):
    """Per frame: the middle distance, in metres, between its surfaces and where the others see them (nan: nobody else looked)."""
    rng = np.random.default_rng(seed)
    P, N, of, D = [], [], [], []
    for i, (f, T) in enumerate(zip(frames, poses)):
        d, c = f.depth()
        d = clean(d * (1 + bias[0]) + (d > 0) * bias[1], c, far=far).astype(np.float32)
        D.append(d)
        v, u = np.nonzero(d[2:-2, 2:-2])
        if len(v) < 200:
            continue
        k = rng.choice(len(v), min(len(v), 2 * points), False)
        v, u = v[k] + 2, u[k] + 2
        at = lambda u, v: np.stack([(u + 0.5 - f.K[0, 2]) / f.K[0, 0], (v + 0.5 - f.K[1, 2]) / f.K[1, 1], np.ones(len(u))], 1) * d[v, u][:, None]
        n = np.cross(at(u, v + 2) - at(u, v - 2), at(u + 2, v) - at(u - 2, v))
        whole = (d[v, u + 2] > 0) & (d[v, u - 2] > 0) & (d[v + 2, u] > 0) & (d[v - 2, u] > 0)
        l = np.linalg.norm(n, axis=1)
        k = np.flatnonzero(whole & (l > 1e-9))[:points]
        P.append(at(u[k], v[k]) @ T[:3, :3].T + T[:3, 3])
        N.append(n[k] / l[k, None] @ T[:3, :3].T)
        of.append(np.full(len(k), i))
    P, N, of = np.concatenate(P).astype(np.float32), np.concatenate(N).astype(np.float32), np.concatenate(of)
    time = np.array([f.time for f in frames])
    votes, last = ([], []), -1e9
    for j, (f, T) in enumerate(zip(frames, poses)):
        if f.time - last < judge_every:
            continue
        last = f.time
        q = np.flatnonzero(np.abs(time[of] - f.time) > apart)
        x = (P[q] - T[:3, 3].astype(np.float32)) @ T[:3, :3].astype(np.float32)
        k = x[:, 2] > 0.25
        q, x = q[k], x[k]
        w, h = f.size
        u, v = x[:, 0] / x[:, 2] * f.K[0, 0] + f.K[0, 2], x[:, 1] / x[:, 2] * f.K[1, 1] + f.K[1, 2]
        k = (u > 0) & (u < w) & (v > 0) & (v < h)
        q, x, u, v = q[k], x[k], u[k].astype(int), v[k].astype(int)
        r = D[j][v, u]
        k = r > 0
        q, x, r = q[k], x[k], r[k]
        ray = x / np.linalg.norm(x, axis=1, keepdims=True)
        slant = np.abs((ray * (N[q] @ T[:3, :3].astype(np.float32))).sum(1))
        gap = (r - x[:, 2]) * slant
        k = (slant > 0.3) & (np.abs(gap) < reach)
        votes[0].append(q[k])
        votes[1].append(gap[k])
    q, gap = np.concatenate(votes[0]), np.concatenate(votes[1])
    o = np.lexsort((gap, q))
    q, gap = q[o], gap[o]
    ids, start, n = np.unique(q, return_index=True, return_counts=True)
    middle = gap[start + n // 2]
    sure = n >= 5
    ids, middle = ids[sure], middle[sure]
    out = np.full(len(frames), np.nan)
    for i in np.unique(of[ids]):
        m = np.abs(middle[of[ids] == i])
        if len(m) >= 40:
            out[i] = np.median(m)
    return out


def outsiders(frames, poses, bias=(0, 0), limit=0.015, around=0.25):
    """True for every frame to leave out: contradicted by more than `limit`, or taken within `around` seconds of one that is."""
    time = np.array([f.time for f in frames])
    bad = time[np.nan_to_num(misfit(frames, poses, bias)) > limit]
    at = np.searchsorted(bad, time)
    near = np.full(len(time), np.inf)
    for side in (at - 1, at):
        ok = (side >= 0) & (side < len(bad))
        near[ok] = np.minimum(near[ok], np.abs(bad[side[ok]] - time[ok]))
    return near <= around
