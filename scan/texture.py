"""Paint the surface with the photos, at their full sharpness.

Every spot takes its fine detail from the one photo that saw it best, and its overall colour and
brightness from all photos that saw it. So details stay sharp and no seams show between photos.
"""
import time

import cv2
import numpy as np
import open3d as o3d
from scipy.spatial import cKDTree

from people import at

T32 = lambda x: o3d.core.Tensor(np.ascontiguousarray(x, np.float32))


def caster(m):
    s = o3d.t.geometry.RaycastingScene()
    s.add_triangles(T32(np.asarray(m.vertices)), o3d.core.Tensor(np.asarray(m.triangles).astype(np.uint32)))
    return s


def rays(K, pose, w, h):
    u, v = np.meshgrid(np.arange(w) + 0.5, np.arange(h) + 0.5)
    d = np.stack([(u - K[0, 2]) / K[0, 0], (v - K[1, 2]) / K[1, 1], np.ones_like(u)], -1) @ pose[:3, :3].T
    return np.concatenate([np.broadcast_to(pose[:3, 3], d.shape), d], -1).astype(np.float32)


def sharpness(g):
    """How sharp a picture is where it has something to show: motion blur lowers it."""
    g = cv2.resize(g, (640, 480), interpolation=cv2.INTER_AREA).astype(np.float32)
    e = np.abs(g - cv2.GaussianBlur(g, (0, 0), 1.2))
    s = cv2.GaussianBlur(g, (0, 0), 1.2)
    s = np.abs(s - cv2.GaussianBlur(s, (0, 0), 2.5))
    k = s > np.percentile(s, 80)
    return float(e[k].mean() / (s[k].mean() + 1e-6))


def pick(frames, poses, every=0.0, least=0.0):
    """Photos worth using: in each stretch of time the sharpest one."""
    P = [(f, p, sharpness(cv2.cvtColor(f.photo(), cv2.COLOR_RGB2GRAY))) for f, p in zip(frames, poses)
         if f._photo is not None and f.extra.get("sharp_photo")]
    if every > 0:
        best = {}
        for x in P:
            k = int(x[0].time / every)
            if k not in best or x[2] > best[k][2]:
                best[k] = x
        P = [best[k] for k in sorted(best)]
    cut = least * np.median([x[2] for x in P])
    return [x for x in P if x[2] >= cut]


_LIGHT = ((np.arange(256) / 255.0) ** 2.2).astype(np.float32)


def light(im):
    """Photo values 0 to 255 to amounts of light 0 to 1."""
    return _LIGHT[im]


class View:
    def __init__(self, f, pose, sharp, scene, blur=24):
        im = f.photo()
        self.h, self.w = im.shape[:2]
        s = self.w / f.size[0]
        self.K = f.K * np.array([[s, 1, s], [1, s, s], [1, 1, 1]])
        self.pose, self.sharp = pose, sharp
        self.im = im
        small = cv2.resize(light(im), None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)
        self.low = cv2.GaussianBlur(small, (0, 0), blur / 4 * self.w / 1920)
        q = 640 / self.w
        k = self.K * np.array([[q, 1, q], [1, q, q], [1, 1, 1]])
        z = scene.cast_rays(T32(rays(k, pose, 640, int(self.h * q))))["t_hit"].numpy()
        z[~np.isfinite(z)] = 0
        # Near an edge in depth a small error in the pose paints the wall with the chair before it.
        far = np.where(z > 0, z, 99)
        near, self.nearer = cv2.erode(far, np.ones((7, 7))), cv2.erode(far, np.ones((3, 3)))
        # Beside such an edge the blurred picture mixes the colours of both sides: trust it less there.
        edge = (cv2.dilate(z, np.ones((3, 3))) - near) > 0.04 + 0.04 * z
        far = cv2.distanceTransform((~edge).astype(np.uint8), cv2.DIST_L2, 3).clip(0, 1e4) / q
        self.clear = np.clip(far / (2 * blur * self.w / 1920), 0.05, 1).astype(np.float32)
        self.z, self.near, self.q = z, near, q
        self.gain = np.ones(3, np.float32)
        self.somebody = f.extra.get("somebody")  # where not to take colour from, see people.py

    def look(self, p, n, lenient=False):
        """For points p facing n: which are in view, where in the picture, and how well seen.

        `lenient` also takes points closer to an edge in depth and seen at a flat angle, for places that
        nothing else has painted.
        """
        c = (p - self.pose[:3, 3].astype(np.float32)) @ self.pose[:3, :3].astype(np.float32)
        z = c[:, 2]
        i = np.flatnonzero(z > 0.15)
        u = c[i, 0] / z[i] * self.K[0, 0] + self.K[0, 2]
        v = c[i, 1] / z[i] * self.K[1, 1] + self.K[1, 2]
        ok = (u > 4) & (u < self.w - 4) & (v > 4) & (v < self.h - 4)
        if self.somebody is not None:
            ok &= ~at(self.somebody, u / self.w, v / self.h)
        i, u, v = i[ok], u[ok], v[ok]
        a, b = (v * self.q).astype(int), (u * self.q).astype(int)
        a, b = np.minimum(a, self.z.shape[0] - 1), np.minimum(b, self.z.shape[1] - 1)
        ok = z[i] < self.z[a, b] + 0.02 + 0.01 * z[i]
        ok &= z[i] < (self.nearer if lenient else self.near)[a, b] + 0.05 + 0.03 * z[i]
        i, u, v, a, b = i[ok], u[ok], v[ok], a[ok], b[ok]
        to = self.pose[:3, 3] - p[i]
        d = np.linalg.norm(to, axis=1)
        slant = (to * n[i]).sum(1) / d
        ok = slant > (0.05 if lenient else 0.15)
        i, u, v, a, b, d, slant = i[ok], u[ok], v[ok], a[ok], b[ok], d[ok], slant[ok]
        rim = np.minimum(np.minimum(u, self.w - u) / self.w, np.minimum(v, self.h - v) / self.h)
        w = slant / np.maximum(d, 0.3) ** 2 * np.clip(rim / 0.12, 0.05, 1) * self.sharp**2 * self.clear[a, b]
        return i, u.astype(np.float32), v.astype(np.float32), w.astype(np.float32)

    def colour(self, u, v, low=False):
        if low:
            s = self.low.shape[1] / self.w
            return _pick(self.low, u * s - 0.5, v * s - 0.5) * self.gain
        return light(_pick(self.im, u - 0.5, v - 0.5)) * self.gain


def _pick(im, x, y):
    n = len(x)
    if not n:
        return np.zeros((0, 3), im.dtype)
    pad = -n % 4096
    f = lambda a: np.pad(a, (0, pad)).reshape(-1, 4096).astype(np.float32)
    return cv2.remap(im, f(x), f(y), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).reshape(-1, 3)[:n]


def blown(c, gain):
    """A spot that is white in the photo may have any colour: count it less."""
    return np.where((c / gain).max(1) > 0.93, 0.1, 1).astype(np.float32)


def even_out(views, p, n):
    """One brightness and tint per photo, so that they agree where they overlap."""
    S = [(*v.look(p, n),) for v in views]
    C = [np.log(np.maximum(v.colour(u, w_, True), 2e-3)) for v, (i, u, w_, _) in zip(views, S)]
    N = len(views)
    H, g = np.eye(N) * 2.0, np.zeros((N, 3))
    grid = np.full((N, len(p), 3), np.nan, np.float32)
    for k in range(N):
        grid[k, S[k][0]] = C[k]
    for a in range(N):
        d = grid[a] - grid[a + 1 :]
        both = np.isfinite(d[:, :, 0])
        for b in np.flatnonzero(both.sum(1) > 50):
            e = np.median(d[b][both[b]], 0)
            w = min(both[b].sum(), 400) / 100
            j = a + 1 + b
            H[a, a] += w; H[j, j] += w; H[a, j] -= w; H[j, a] -= w
            g[a] -= w * e; g[j] += w * e
    x = np.linalg.solve(H, g)
    for v, e in zip(views, x):
        v.gain = np.exp(np.clip(e, -1.2, 1.2)).astype(np.float32)
    return np.exp(x)


def unwrap(m, texel=0.002, part=0.6):
    """Cut the surface into flat patches and lay them side by side in one picture."""
    import xatlas

    V, T, N = np.asarray(m.vertices, np.float32), np.asarray(m.triangles, np.uint32), np.asarray(m.vertex_normals, np.float32)
    # In small parts: the time per part grows faster than its size, and parts are done side by side.
    cell = np.floor(V[T].mean(1) / part).astype(np.int64)
    _, cell = np.unique(cell, axis=0, return_inverse=True)
    at, back = xatlas.Atlas(), []
    for k in range(cell.max() + 1):
        t = T[cell.ravel() == k]
        used, t = np.unique(t, return_inverse=True)
        at.add_mesh(V[used], t.reshape(-1, 3).astype(np.uint32), N[used])
        back.append(used)
    c = xatlas.ChartOptions()
    c.max_iterations = 1
    c.max_cost = 4.0
    k = xatlas.PackOptions()
    k.padding = 3
    k.bilinear = True
    k.texels_per_unit = 1 / texel
    k.blockAlign = True
    at.generate(c, k)
    vm, tri, uv, n = [], [], [], 0
    for i, b in enumerate(back):
        a, t, x = at[i]
        vm.append(b[a]), tri.append(t.astype(np.int64) + n), uv.append(x)
        n += len(a)
    return np.concatenate(vm), np.concatenate(tri), np.concatenate(uv), (at.width, at.height)


def paint(m, views, texel=0.002, log=print):
    t0 = time.time()
    vm, tri, uv, (W, H) = unwrap(m, texel)
    log(f"  texture {W} x {H}, {len(tri)} triangles, unwrapped in {time.time() - t0:.0f} s")
    if max(W, H) > 16384:
        raise ValueError("texture too large: choose a coarser texel")
    V, N = np.asarray(m.vertices, np.float32)[vm], np.asarray(m.vertex_normals, np.float32)[vm]
    flat = o3d.t.geometry.RaycastingScene()
    flat.add_triangles(T32(np.c_[uv * [W, H], np.zeros(len(uv))]), o3d.core.Tensor(tri.astype(np.uint32)))
    face = np.full(W * H, 2**32 - 1, np.uint32)
    ab = np.zeros((W * H, 2), np.float32)
    x = np.arange(W) + 0.5
    for y0 in range(0, H, 512):
        y = np.arange(y0, min(y0 + 512, H)) + 0.5
        X, Y = np.meshgrid(x, y)
        r = np.zeros((*X.shape, 6), np.float32)
        r[..., 0], r[..., 1], r[..., 2], r[..., 5] = X, Y, 1, -1
        a = flat.cast_rays(T32(r))
        face[y0 * W : y0 * W + X.size] = a["primitive_ids"].numpy().ravel()
        ab[y0 * W : y0 * W + X.size] = a["primitive_uvs"].numpy().reshape(-1, 2)
    on = np.flatnonzero(face != 2**32 - 1)
    f, b = tri[face[on]], ab[on]
    w = np.c_[1 - b.sum(1), b].astype(np.float32)
    p = np.einsum("ij,ijk->ik", w, V[f])
    n = np.einsum("ij,ijk->ik", w, N[f])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    rng = np.random.default_rng(0)
    s = rng.choice(len(p), min(30000, len(p)), False)
    g = even_out(views, p[s], n[s])
    log(f"  brightness evened out by {g.min():.2f} to {g.max():.2f}")
    best = np.zeros(len(p), np.float32)
    detail = np.zeros((len(p), 3), np.float32)
    low, total = np.zeros((len(p), 3), np.float32), np.zeros(len(p), np.float32)
    for v in views:
        i, a, b_, q = v.look(p, n)
        c = v.colour(a, b_, True)
        q = q * blown(c, v.gain)
        low[i] += c * q[:, None]
        total[i] += q
        k = q > best[i]
        j = i[k]
        best[j] = q[k]
        detail[j] = v.colour(a[k], b_[k]) - c[k]
    sure = float((total > 0).mean())
    rest = np.flatnonzero(total == 0)
    for v in views:
        i, a, b_, q = v.look(p[rest], n[rest], True)
        i = rest[i]
        c = v.colour(a, b_, True)
        low[i] += c * q[:, None]
        total[i] += q
        k = q > best[i]
        j = i[k]
        best[j] = q[k]
        detail[j] = v.colour(a[k], b_[k]) - c[k]
    seen = total > 0
    col = np.zeros((len(p), 3), np.float32)
    col[seen] = low[seen] / total[seen, None] + detail[seen]
    if seen.any() and not seen.all():
        # What no photo shows takes the colour of the nearest painted places, corner by corner.
        few = np.flatnonzero(seen)[:: max(1, int(seen.sum() // 400000))]
        gap = np.flatnonzero(~seen)
        # Facing the same way, too: the back of a door isn't the wall behind it.
        _, near = cKDTree(np.c_[p[few], 0.1 * n[few]]).query(np.c_[V, 0.1 * N], k=4, workers=-1)
        corner = (low[few[near]] / total[few[near], None]).mean(1)
        col[gap] = np.einsum("ij,ijk->ik", w[gap], corner[f[gap]])
    tex = np.zeros((H * W, 3), np.float32)
    tex[on] = np.clip(col, 0, 1)
    have = np.zeros(H * W, np.uint8)
    have[on] = 1
    tex, have = tex.reshape(H, W, 3), have.reshape(H, W)
    tex = spread(tex, have, 6)
    out = (np.clip(tex, 0, 1) ** (1 / 2.2) * 255 + 0.5).astype(np.uint8)
    return {"V": V, "N": N, "tri": tri, "uv": uv, "tex": out, "painted": sure}


def spread(im, have, steps):
    """Grow colours over the rim of each patch, so that no gaps show."""
    k = np.ones((3, 3), np.float32)
    have = have.astype(np.float32)
    for _ in range(steps):
        s, w = cv2.filter2D(im * have[..., None], -1, k), cv2.filter2D(have, -1, k)
        new = (have == 0) & (w > 0)
        im[new] = s[new] / w[new][:, None]
        have[new] = 1
    return im


def write_obj(t, path):
    """OBJ, MTL and PNG side by side. OBJ counts v upwards, the picture counts it downwards."""
    from pathlib import Path

    p = Path(path)
    cv2.imwrite(str(p.with_suffix(".png")), t["tex"][:, :, ::-1])
    p.with_suffix(".mtl").write_text(f"newmtl scan\nKa 1 1 1\nKd 1 1 1\nmap_Kd {p.stem}.png\n")
    with open(p, "w") as f:
        f.write(f"mtllib {p.stem}.mtl\nusemtl scan\n")
        np.savetxt(f, t["V"], "v %.4f %.4f %.4f")
        np.savetxt(f, np.c_[t["uv"][:, 0], 1 - t["uv"][:, 1]], "vt %.6f %.6f")
        i = t["tri"] + 1
        np.savetxt(f, np.c_[i[:, 0], i[:, 0], i[:, 1], i[:, 1], i[:, 2], i[:, 2]], "f %d/%d %d/%d %d/%d")


def render(t, K, pose, w, h, back=(236, 238, 240)):
    """A picture of the painted surface from any place, without a graphics card."""
    s = t.setdefault("scene", None)
    if s is None:
        s = o3d.t.geometry.RaycastingScene()
        s.add_triangles(T32(t["V"]), o3d.core.Tensor(t["tri"].astype(np.uint32)))
        t["scene"] = s
    a = s.cast_rays(T32(rays(K, pose, w, h)))
    f, b = a["primitive_ids"].numpy().ravel(), a["primitive_uvs"].numpy().reshape(-1, 2)
    hit = f != 2**32 - 1
    q = t["uv"][t["tri"][f[hit]]]
    x = (np.c_[1 - b[hit].sum(1), b[hit]][:, :, None] * q).sum(1)
    H, W = t["tex"].shape[:2]
    out = np.tile(np.array(back, np.float32), (w * h, 1))
    out[hit] = _pick(t["tex"].astype(np.float32), x[:, 0] * W - 0.5, x[:, 1] * H - 0.5)
    return out.reshape(h, w, 3).astype(np.uint8), hit.reshape(h, w), a["t_hit"].numpy()
