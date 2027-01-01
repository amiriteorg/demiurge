"""Takes people and pets out of a recording, so that the copy shows the home and not who was in it.

They move, so they would also leave smears, and their places would mislead the drift correction.
RF-DETR (Apache-2.0) finds them in every photo. What it finds is cut out of the photo, out of the depth picture
of the same moment, and out of the depth pictures before and after it. What they hid stays a gap, unless
the camera saw it at another time. Single photos are often wrong, so all photos that show a place vote: `give_back` undoes
finds that were no people, and `leftovers` catches bits of those who were overlooked in a few photos.

It runs on this computer. The photos go nowhere.
"""
import cv2
import numpy as np

from match import patient, upright

NAME, REVISION = "Roboflow/rf-detr-seg-medium", "f9bac6edd3c55fb39f765c3425464dccfde0d503"
WHO = ("person", "cat", "dog")
SIDE = 108  # a mask has this many dots each way, whatever the shape of the photo
MOST = 0.5  # of the photos that show a place must show somebody there
RIM = 3  # dots that are cut out around each of them as well: hair, and a hand that moved on
_MEAN, _STD = np.array([0.485, 0.456, 0.406], np.float32), np.array([0.229, 0.224, 0.225], np.float32)


def finder(sure=0.25):
    """A function from an upright photo to masks, one for each of those in it, True where they are.

    `sure` is low on purpose: a place cut out by mistake is seen in other photos, a forgotten arm stays in the copy.
    """
    import torch
    from transformers import RfDetrForInstanceSegmentation

    dev = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
    net = RfDetrForInstanceSegmentation.from_pretrained(NAME, revision=REVISION).to(dev).eval()
    who = [int(i) for i, name in net.config.id2label.items() if name in WHO]

    def find(photo):
        x = (cv2.resize(photo, (432, 432), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 - _MEAN) / _STD

        def work():
            with torch.no_grad():
                o = net(pixel_values=torch.from_numpy(x.transpose(2, 0, 1)[None].copy()).to(dev))
            return o.logits[0].float().cpu().numpy(), o.pred_masks[0].float().cpu().numpy()

        logits, masks = patient(work)
        hit = logits[:, who].max(1) > np.log(sure / (1 - sure))
        return [cv2.resize((m > 0).astype(np.uint8), (SIDE, SIDE), interpolation=cv2.INTER_NEAREST) > 0 for m in masks[hit]]

    return find


def at(mask, x, y):
    """Is somebody at these places of a picture? x and y are shares of its width and height; outside, nobody is."""
    i = (x >= 0) & (x < 1) & (y >= 0) & (y < 1)
    out = np.zeros(x.shape, bool)
    out[i] = mask[(y[i] * SIDE).astype(int), (x[i] * SIDE).astype(int)]
    return out


def _cut(depth, where):
    def cut():
        d, c = depth()
        return np.where(where(d), 0, d).astype(np.float32), c

    return cut


def take_out(frames, find, log=print, near=0.5):
    """Cuts everybody out of the depth pictures, and leaves `frame.extra["somebody"]`, a mask, for the photos.

    A depth picture without a photo is held against the photos up to `near` seconds before and after it.
    """
    P = [f for f in frames if f._photo is not None]
    for f in P:
        turn = upright(f.pose)  # the model knows upright people best
        _mark(f, [np.rot90(m, -turn) for m in find(np.rot90(f.photo(), turn))])
        f.extra["uncut"] = f._depth
    found = [f for f in P if f.extra["finds"]]
    log(f"people or pets in {len(found)} of {len(P)} photos")
    time = np.array([f.time for f in P])
    for f in frames:
        if f._photo is not None:
            by = [f]
        else:
            i = np.searchsorted(time, f.time)
            by = [P[j] for j in (i - 1, i) if 0 <= j < len(P) and abs(time[j] - f.time) <= near]
        by = [g for g in by if g.extra["finds"]]
        for g in (f, f.fine):
            if by and g is not None:
                g._depth = _cut(g._depth, lambda d, g=g, by=by: _seen_by(by, g, d))
    return frames


def _mark(f, finds):
    finds, k = [m for m in finds if m.any()], np.ones((2 * RIM + 1,) * 2, np.uint8)
    body = np.any(finds, 0) if finds else np.zeros((SIDE, SIDE), bool)
    f.extra = f.extra | {"finds": finds, "body": body, "somebody": cv2.dilate(body.astype(np.uint8), k) > 0}


def _vote(V, frames, poses, bias):
    """For the places `V`: in how many photos that saw them was there somebody, and in how many was there not?"""
    V = np.asarray(V, np.float32)
    body, thing = np.zeros(len(V), np.int32), np.zeros(len(V), np.int32)

    def count(f, pose, which):
        d = f.extra["uncut"]()[0]
        d = d * (1 + bias[0]) + (d > 0) * bias[1]
        w, h = f.size
        p = (V[which] - pose[:3, 3].astype(np.float32)) @ pose[:3, :3].astype(np.float32)
        k = np.flatnonzero(p[:, 2] > 0.2)
        p, z = p[k], p[k, 2]
        u, v = p[:, 0] / z * f.K[0, 0] + f.K[0, 2], p[:, 1] / z * f.K[1, 1] + f.K[1, 2]
        i = (u >= 0) & (u < w) & (v >= 0) & (v < h)
        k, z, u, v = k[i], z[i], u[i], v[i]
        i = np.abs(d[v.astype(int), u.astype(int)] - z) < 0.03 + 0.01 * z
        k, hit = which[k[i]], at(f.extra["body"], u[i] / w, v[i] / h)
        body[k[hit]] += 1
        thing[k[~hit]] += 1

    P = [(f, p) for f, p in zip(frames, poses) if "body" in f.extra]
    for f, p in P:
        if f.extra["finds"]:
            count(f, p, np.arange(len(V)))
    some = np.flatnonzero(body)
    for f, p in P:
        if not f.extra["finds"] and len(some):
            count(f, p, some)
    return body, thing


def give_back(frames, poses, bias=(0, 0), log=print, points=150, seed=0):
    """Undo finds that were no people: a bedspread or a face on a poster is taken for one in some photos, a person in most.

    Call it when the drift is out, because photos from different moments vote about the same place.
    """
    rng, V, of = np.random.default_rng(seed), [], []
    P = [(f, p) for f, p in zip(frames, poses) if f.extra.get("finds")]
    for a, (f, pose) in enumerate(P):
        d = f.extra["uncut"]()[0]
        d = d * (1 + bias[0]) + (d > 0) * bias[1]
        w, h = f.size
        v, u = np.nonzero(d > 0.2)
        for b, m in enumerate(f.extra["finds"]):
            k = np.flatnonzero(at(m, (u + 0.5) / w, (v + 0.5) / h))
            k = rng.choice(k, min(points, len(k)), False)
            x = np.stack([(u[k] + 0.5 - f.K[0, 2]) / f.K[0, 0], (v[k] + 0.5 - f.K[1, 2]) / f.K[1, 1], np.ones(len(k))], 1) * d[v[k], u[k]][:, None]
            V.append(x @ pose[:3, :3].T + pose[:3, 3])
            of += [(a, b)] * len(k)
    if not of:
        return
    body, thing = _vote(np.concatenate(V), frames, poses, bias)
    of, share, n = np.array(of), body / np.maximum(body + thing, 1), 0
    for a, (f, _) in enumerate(P):
        keep = []
        for b, m in enumerate(f.extra["finds"]):
            k = (of == (a, b)).all(1)
            keep.append(not k.any() or np.mean(share[k]) >= MOST)
        n += keep.count(False)
        _mark(f, [m for m, ok in zip(f.extra["finds"], keep) if ok])
    log(f"{n} finds given back, because most photos of the same place show nobody")


def leftovers(V, frames, poses, bias=(0, 0)):
    """Which of the places `V` are bits of somebody who was overlooked in a few photos?"""
    body, thing = _vote(V, frames, poses, bias)
    return (body > 0) & (body >= MOST * (body + thing))


def _seen_by(photos, f, d):
    """For every dot of a depth picture: did one of these photos show somebody there?"""
    h, w = d.shape
    x, y = np.meshgrid((np.arange(w) + 0.5) / w, (np.arange(h) + 0.5) / h)
    out = np.zeros(d.shape, bool)
    for g in photos:
        if g.time == f.time:
            out |= at(g.extra["somebody"], x, y)
            continue
        p = np.stack([(x * w - f.K[0, 2]) / f.K[0, 0], (y * h - f.K[1, 2]) / f.K[1, 1], np.ones(d.shape)], -1) * d[..., None]
        q = (p @ f.pose[:3, :3].T + f.pose[:3, 3] - g.pose[:3, 3]) @ g.pose[:3, :3]
        z = np.maximum(q[..., 2], 1e-3)
        u, v = q[..., 0] / z * g.K[0, 0] + g.K[0, 2], q[..., 1] / z * g.K[1, 1] + g.K[1, 2]
        out |= (d > 0) & (q[..., 2] > 0.05) & at(g.extra["somebody"], u / g.size[0], v / g.size[1])
    return out
