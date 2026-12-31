"""Depth frames in, one surface out.

Space is a grid of small cubes. Every frame tells each cube near a surface how far away that surface is
(a TSDF). Near, square-on and trusted readings count for more. Afterwards every bit of surface must
defend itself: pieces that few frames saw, or that many frames looked straight through, are removed.
"""
import cv2
import numpy as np
import open3d as o3d
import open3d.core as o3c

BLOCK = 8


def clean(depth, trust, near=0.25, far=3.5, least=2, jump=0.03):
    """Drop what the sensor itself doubts, far readings, and the mixed readings along edges."""
    ok = (trust >= least) & (depth > near) & (depth < far)
    k = np.ones((3, 3), np.uint8)
    hi, lo = cv2.dilate(depth, k), cv2.erode(depth, k)
    ok &= (hi - lo) < jump + 0.06 * depth
    return np.where(ok, depth, 0).astype(np.float32)


def worth(d, K, trust):
    """How much a reading counts: less when far, slanted or doubted."""
    b = cv2.GaussianBlur(d, (0, 0), 1.0)
    gx, gy = cv2.Sobel(b, cv2.CV_32F, 1, 0, scale=0.125), cv2.Sobel(b, cv2.CV_32F, 0, 1, scale=0.125)
    z = np.maximum(d, 0.3)
    slant = 1 / np.sqrt(1 + (gx * K[0, 0] / z) ** 2 + (gy * K[1, 1] / z) ** 2)
    return (np.clip(slant, 0.1, 1) / z**2 * np.where(trust >= 2, 1.0, 0.15)).astype(np.float32)


def fuse(frames, voxel=0.008, trunc=0.032, far=3.5, poses=None, least=2, bias=(0, 0), min_views=3, whole=False):
    """The surface that the trusted readings show.

    With `whole`, a second one as well: the same, and where trusted readings say nothing, what the doubted
    ones say. The first is for measuring. The second has fewer holes and is only for looking at.
    """
    g = o3d.t.geometry.VoxelBlockGrid(("tsdf", "weight"), (o3c.float32, o3c.float32), ((1), (1)), voxel, BLOCK, 60000)
    _add(g, frames, voxel, trunc, far, poses, least, bias)
    m = defend(g.extract_triangle_mesh(1e-3).to_legacy(), frames, poses, bias, far, least, min_views)
    m.compute_vertex_normals()
    if not whole:
        return m
    _add(g, frames, voxel, trunc, far + 1, poses, 0, bias, only_new=True)
    w, new = no_shells(g.extract_triangle_mesh(1e-4).to_legacy(), m)
    w = defend(w, frames, poses, bias, far + 1, 0, 2, front=new)
    w.compute_vertex_normals()
    return m, w


def no_shells(w, m, near=0.008, far=0.07):
    """Doubted readings also build second walls a few centimetres behind the trusted ones. Take those away.

    Also returns which places are new, so not on the trusted surface.
    """
    s = o3d.t.geometry.RaycastingScene()
    s.add_triangles(o3d.t.geometry.TriangleMesh.from_legacy(m))
    V = np.asarray(w.vertices, np.float32)
    c = s.compute_closest_points(o3c.Tensor(V))
    d = V - c["points"].numpy()
    l = np.linalg.norm(d, axis=1)
    # Beside a hole in the trusted surface the way to it runs along that surface, not across it.
    across = np.abs((d * c["primitive_normals"].numpy()).sum(1)) > 0.5 * l
    drop = (l > near) & (l < far) & across
    w.remove_vertices_by_mask(drop)
    return w, (l > near)[~drop]


def _add(g, frames, voxel, trunc, far, poses, least, bias, only_new=False):
    # Readings go into a copy, so that `only_new` can leave alone every cube that is already decided.
    decided = None
    if only_new:
        W = g.attribute("weight").numpy().reshape(-1)
        decided = W > 0
    for i, f in enumerate(frames):
        d, c = f.depth()
        d = clean(d * (1 + bias[0]) + (d > 0) * bias[1], c, far=far, least=least)
        w, h = f.size
        T = np.linalg.inv(f.pose if poses is None else poses[i])
        K = f.K.copy()
        K[:2, 2] -= 0.5
        k, e = o3c.Tensor(K), o3c.Tensor(T)
        im = o3d.t.geometry.Image(np.ascontiguousarray(d))
        try:
            near = g.compute_unique_block_coordinates(im, k, e, 1.0, far + 0.1, trunc / voxel)
        except RuntimeError:  # a frame with next to no readings
            continue
        g.hashmap().activate(near)
        at, ok = g.hashmap().find(near)
        x, idx = g.voxel_coordinates_and_flattened_indices(at[ok].to(o3c.int32))
        x, idx = x.numpy(), idx.numpy()
        p = x @ T[:3, :3].T.astype(np.float32) + T[:3, 3].astype(np.float32)
        z = p[:, 2]
        u = np.round(p[:, 0] / z * K[0, 0] + K[0, 2]).astype(np.int32)
        v = np.round(p[:, 1] / z * K[1, 1] + K[1, 2]).astype(np.int32)
        q = np.flatnonzero((z > 0.1) & (u >= 0) & (u < w) & (v >= 0) & (v < h))
        r = d[v[q], u[q]]
        s = r - z[q]
        m = (r > 0) & (s > -trunc)
        q, s = q[m], np.minimum(s[m] / trunc, 1)
        t, W = g.attribute("tsdf").numpy().reshape(-1), g.attribute("weight").numpy().reshape(-1)
        j = idx[q]
        if decided is not None:
            if len(decided) < len(W):  # the grid grew
                decided = np.r_[decided, np.zeros(len(W) - len(decided), bool)]
            new = ~decided[j]
            q, s, j = q[new], s[new], j[new]
        a = worth(d, K, c)[v[q], u[q]]
        n = W[j] + a
        t[j] = (t[j] * W[j] + s * a) / n
        W[j] = n


def defend(m, frames, poses, bias, far, least, min_views, step=2, front=None):
    """Keep only surface that enough frames saw (where `front` says so: from its front), and that few looked straight through."""
    V = np.asarray(m.vertices, np.float32)
    if front is not None:
        m.compute_vertex_normals()
        N = np.asarray(m.vertex_normals, np.float32)
    hold, through = np.zeros(len(V), np.int32), np.zeros(len(V), np.int32)
    for i in range(0, len(frames), step):
        f = frames[i]
        d, c = f.depth()
        d = clean(d * (1 + bias[0]) + (d > 0) * bias[1], c, far=far, least=least)
        w, h = f.size
        T = np.linalg.inv(f.pose if poses is None else poses[i]).astype(np.float32)
        p = V @ T[:3, :3].T + T[:3, 3]
        z = p[:, 2]
        with np.errstate(all="ignore"):
            u, v = p[:, 0] / z * f.K[0, 0] + f.K[0, 2], p[:, 1] / z * f.K[1, 1] + f.K[1, 2]
        k = np.flatnonzero((z > 0.2) & (u >= 1) & (u < w - 1) & (v >= 1) & (v < h - 1))
        r = d[v[k].astype(np.int32), u[k].astype(np.int32)]
        gap = r - z[k]
        ok = r > 0
        if front is not None:
            to = T[:3, :3].T @ -T[:3, 3] - V[k]
            ok &= ~front[k] | ((to * N[k]).sum(1) > -0.3 * np.linalg.norm(to, axis=1))
        tol = 0.02 + 0.01 * z[k]
        hold[k[ok & (np.abs(gap) < tol)]] += 1
        through[k[ok & (gap > 3 * tol)]] += 1
    good = (hold * step >= min_views) & (through < 2 * hold)
    m.remove_vertices_by_mask(~good)
    return m


def drop_crumbs(m, least=0.01):
    """Remove loose bits of surface smaller than `least` square metres."""
    k, n, a = m.cluster_connected_triangles()
    m.remove_triangles_by_mask(np.asarray(a)[np.asarray(k)] < least)
    m.remove_unreferenced_vertices()
    return m
