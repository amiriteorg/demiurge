"""Test 1, simulated: how wrong are the distances that the surveyor reports for a house front?

    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python surveyor/simulate.py          the design: a light stand, about two minutes
    ... simulate.py --first, --second, --third, --fourth                                               the rounds before
    ... simulate.py --check                                                                            everything doubled, and other houses

Photos and laser distances are solved together (bundle adjustment). Here the solver's answer is worked out to first order: the errors that we draw go through
the same least squares that the real solver would use.

The solver is told about: noise of a detail in a photo, noise of a laser shot, an unknown lens (9 numbers), a laser with an unknown zero. In the second round also
that the beam and the level may sit crooked on the camera, and it finds both. It is NOT told about a wavy lens error that its 9 numbers can't describe, nor about
a laser whose scale is off. In the first round it wasn't told that the beam can move either.
Metres and radians. x along the front, y away from it, z up. The wall is y = 0 and the camera looks towards -y.
"""

import sys

import numpy as np
from scipy.spatial.transform import Rotation

WIDE, HIGH = 24.0, 20.0  # the assumed house
W, H, PIXEL = 6000, 4000, 3.9e-6  # 24 MP, APS-C

NOISE = dict(
    photo=0.5,      # px, one detail in one photo
    wave=0.25,      # px, rms of the lens error that the solver doesn't know
    laser=0.00075,  # m, one shot. The maker says typically +-1.5 mm; we read that as two sigma (our reading)
    zero=0.001,     # m, common to all shots, after a check against a tape
    scale=20e-6,    # part, common to all shots
    beam=0.3e-3,    # rad, the beam has moved against the camera since it was calibrated
    spot=1.0,       # px, how well the spot's place on the wall is tied to the other photos
    level=np.radians(0.015),       # rad, each place, after the head has turned once round
    level_all=np.radians(0.005),   # rad, common to all places
    tape=0.003,     # m, the rival's one distance by tape, 10 m long
    sway_laser=0.0015,             # m, one shot from a pole that stands on small feet
    sway_level=np.radians(0.05),   # rad, each stop of the pole
    crooked=np.radians(0.1),       # rad, the level has moved against the camera since the last survey
    bent=np.radians(0.01),         # rad, the level reads wrong by this much over its range, in the fifth round
    lost=0.3,       # share of laser shots that hit glass or an edge
)


def house(rng, n):
    """Details on the front. Most on the wall, some in the window recesses, some on the cornice and on a bay."""
    p = np.c_[rng.uniform(0, WIDE, n), np.zeros(n), rng.uniform(0.3, HIGH, n)]
    kind = rng.random(n)
    p[kind < .25, 1] = -.12
    bay = (abs(p[:, 0] - 17) < 1.4) & (p[:, 2] > 4) & (p[:, 2] < 17)
    p[bay, 1] = .6
    p[p[:, 2] > 19.3, 1] = .4
    return p


def look(centre, pan, tilt):
    """World to camera. Pan 0 looks at the wall. Camera x right, y down, z forward."""
    f = np.array([np.sin(pan) * np.cos(tilt), -np.cos(pan) * np.cos(tilt), np.sin(tilt)])
    r = np.cross(f, [0, 0, 1.0])
    r /= np.linalg.norm(r)
    return np.stack([r, np.cross(f, r), f])


def plan(away, lens, places=5, walk=1.5, eye=1.7, shots=12, high=(1.7, 2.3), **_):
    """Where photos are taken. Returns (centre, R, place or -1) for each photo, and the photos that carry a laser shot."""
    fov_w, fov_h = 2 * np.arctan(W * PIXEL / 2 / lens), 2 * np.arctan(H * PIXEL / 2 / lens)
    top, low = np.arctan2(HIGH - eye, away), -np.arctan2(eye, away)
    cams, laser = [], []
    xs = np.linspace(1.0, WIDE - 1.0, places) if places else []

    def tilts(step):
        span = max(top + .08 - (low - .05) - fov_h, 0)
        n = int(np.ceil(span / (step * fov_h))) + 1
        return np.linspace(low - .05 + fov_h / 2, low - .05 + fov_h / 2 + span, n)

    for k, x in enumerate(xs):
        side = np.arctan2(WIDE - x, away), -np.arctan2(x, away)
        left, right = max(side[1], -1.0), min(side[0], 1.0)
        n = max(int(np.ceil((right - left) / (.6 * fov_w))), 2)
        for t in tilts(.55):
            for pan in np.linspace(left + fov_w / 3, right - fov_w / 3, n) if right - left > fov_w * .7 else [(left + right) / 2]:
                cams.append((np.array([x, away, eye]), look(None, pan, t), k))
        for i in range(shots):  # a photo goes with every shot, so the shot's direction is known from the photo
            pan, t = (left + right) / 2 + (right - left) * .42 * np.cos(2.4 * i), low + (top - low) * (.25 + .6 * ((i * .618) % 1))
            laser.append(len(cams))
            cams.append((np.array([x, away, eye]), look(None, pan, t), k))
    for i, x in enumerate(np.arange(.5, WIDE, walk)):  # on the walk: two or three tilts, carried a little higher, a little crooked
        for t in tilts(.7):
            wobble = Rotation.from_rotvec(.05 * np.array([np.sin(i * 7.), np.sin(i * 3.), np.sin(i * 5.)])).as_matrix()
            cams.append((np.array([x, away + .3 * np.sin(i), high[i % 2]]), wobble @ look(None, .35 * (-1) ** i, t), -1))
    return cams, laser


def pole(away, lens, step=1.5, heights=(1.8, 2.8), flips=2, every=0, turns=False, shots=True, ground=WIDE, free=False, **_):
    """The pole is set down every step, there and back. At each stop the camera nods, with a photo and a shot at every tilt. At the first and last stop of each
    way the pole is turned half round and the camera swings over the top: the same view, upside down. every=3: the same at every third stop.
    turns: no stop twice, but every second stop is upside down."""
    fov_h = 2 * np.arctan(H * PIXEL / 2 / lens)
    cams, laser, stop = [], [], 0
    for way, eye in enumerate(heights):
        xs = np.arange(.4 + way * step / 2, ground - .3, step) + (WIDE - ground) / 2
        for i, x in enumerate(xs):
            top, low = np.arctan2(HIGH - eye, away) + .06, -np.arctan2(eye, away) - .03
            span = max(top - low - fov_h, 0)
            tilts = low + fov_h / 2 + np.linspace(0, span, int(np.ceil(span / (.6 * fov_h))) + 1)
            faces = (1, -1) if (every and i % every == 0) or (flips and i in (0, len(xs) - 1)) else (1,)
            if turns:
                faces = ((-1) ** stop,)
            for face in faces:
                for t in tilts:
                    R = look(None, .3 * (-1) ** (i // 2 if free else i) + .05 * np.sin(5 * i), t)
                    R = Rotation.from_rotvec([.01 * np.sin(3 * i), .01 * np.cos(4 * i), .02 * np.sin(7 * i)]).as_matrix() @ R
                    if shots and t < np.radians(62):
                        laser.append(len(cams))
                    cams.append((np.array([x, away + .15 * np.sin(2.3 * i), eye]), np.diag([face, face, 1]) @ R, stop))
                stop += 1
    return cams, laser


# --- what a photo shows ------------------------------------------------------------------------------------------------------------------------
LENS0 = lambda f: np.array([f / PIXEL, f / PIXEL, W / 2, H / 2, -.05, .02, 0, 0, 0])  # fx fy cx cy k1 k2 k3 p1 p2


def project(Xc, k):
    x, y = Xc[..., 0] / Xc[..., 2], Xc[..., 1] / Xc[..., 2]
    r2 = x * x + y * y
    d = 1 + k[4] * r2 + k[5] * r2**2 + k[6] * r2**3
    return np.stack([k[0] * (x * d + 2 * k[7] * x * y + k[8] * (r2 + 2 * x * x)) + k[2], k[1] * (y * d + k[7] * (r2 + 2 * y * y) + 2 * k[8] * x * y) + k[3]], -1)


def wave(uv, rng):
    """A smooth error over the picture, the same in every photo, that the lens model can't describe."""
    a = rng.normal(size=(2, 4, 4))
    u, v = np.pi * uv[:, 0] / W, np.pi * uv[:, 1] / H
    basis = np.stack([np.cos((i + 1) * u) * np.cos(j * v) for i in range(4) for j in range(4)], -1)
    e = np.stack([basis @ a[0].ravel(), basis @ a[1].ravel()], -1)
    return e / np.sqrt((a**2).sum() / 2 * .25)  # about 1 px rms


class Survey:
    """One plan: who sees what, and the least squares behind it. Unknown: 6 per photo, 9 for the lens, the laser's zero, 2 for its beam, 3 for the level,
    3 per detail."""

    def __init__(self, away, lens, n=900, targets=160, seed=0, tape=False, max_angle=40, gone=.35, head="pole", find=True, each=False, **how):
        rng = np.random.default_rng(seed)
        self.tape, self.lens, self.head, self.find, self.each = tape, LENS0(lens), head, find, each
        self.cams, self.laser = (pole if head == "pole" else plan)(away, lens, free=each, **how)
        if find:  # the first round forgot that some shots hit a window
            self.laser = [j for j in self.laser if rng.random() > NOISE["lost"]]
        self.R = np.stack([c[1] for c in self.cams])
        self.C = np.stack([c[0] for c in self.cams])
        self.place = np.array([c[2] for c in self.cams])
        X = house(rng, n + targets)
        self.targets = np.arange(n, n + targets)
        hit = []  # where the laser meets the front: one more detail per shot
        for j in self.laser:
            d = self.R[j][2]
            s = self.C[j][1] / -d[1]
            p = self.C[j] + s * d
            hit.append(p)
        if tape:
            hit += [np.array([2.0, 0, 1.5]), np.array([2.0 + tape, 0, 1.5])]
        self.hit = np.arange(len(X), len(X) + len(hit))
        self.X = np.vstack([X, np.array(hit).reshape(-1, 3)])
        # seen: in the picture, in front, and from a direction close enough to that of other photos to be recognised
        Xc = np.einsum("jab,jnb->jna", self.R, self.X[None] - self.C[:, None])
        uv = project(Xc, self.lens)
        ok = (Xc[..., 2] > 1) & (abs(uv[..., 0] - W / 2) < W / 2 - 20) & (abs(uv[..., 1] - H / 2) < H / 2 - 20)
        ray = self.X[None] - self.C[:, None]
        cos = -ray[..., 1] / np.linalg.norm(ray, axis=-1)
        ok &= cos > np.cos(np.radians(72))
        ok &= rng.random(ok.shape) > gone  # cars, trees, and details that simply aren't matched
        for i in range(len(self.X)):  # only photos within max_angle of the middle direction
            js = np.flatnonzero(ok[:, i])
            if len(js):
                u = ray[js, i] / np.linalg.norm(ray[js, i], axis=1)[:, None]
                m = u.mean(0) / np.linalg.norm(u.mean(0))
                ok[js[u @ m < np.cos(np.radians(max_angle))], i] = False
        few = ok.sum(0) < 3
        ok[:, few] = False
        self.J, self.I = np.nonzero(ok)
        self.good = ~few
        self.targets = self.targets[self.good[self.targets]]
        self.uv = uv[self.J, self.I]

    def jac(self):
        """Rows: 2 per photo detail, then laser shots, level, and weak ties that fix where the whole thing sits. Weighted by what the solver believes."""
        N, P, m = NOISE, len(self.X), len(self.cams)
        nc = 6 * m + 9 + 1 + 2 + 3
        beam, level = 6 * m + 10, 6 * m + 12
        on_pole = self.head == "pole"
        s_laser = N["sway_laser"] if on_pole else N["laser"]
        s_level = N["sway_level"] if on_pole else N["level"]
        self.slant = {}
        rows = 2 * len(self.J)
        A, B = np.zeros((rows, nc), np.float64), np.zeros((rows, 3))  # B is the block of the detail seen in that row
        Xc = np.einsum("nab,nb->na", self.R[self.J], self.X[self.I] - self.C[self.J])
        eps = 1e-6
        D = np.stack([(project(Xc + eps * np.eye(3)[a], self.lens) - project(Xc - eps * np.eye(3)[a], self.lens)) / 2 / eps for a in range(3)], -1)  # 2x3
        dRot = np.stack([np.cross(np.eye(3)[a], Xc) for a in range(3)], -1)  # a small turn in the camera's own axes
        Jr, Jx = D @ dRot, D @ self.R[self.J]
        r = np.arange(len(self.J))
        for a in range(3):
            A[2 * r, 6 * self.J + a], A[2 * r + 1, 6 * self.J + a] = Jr[:, 0, a], Jr[:, 1, a]
            A[2 * r, 6 * self.J + 3 + a], A[2 * r + 1, 6 * self.J + 3 + a] = -Jx[:, 0, a], -Jx[:, 1, a]
            B[2 * r, a], B[2 * r + 1, a] = Jx[:, 0, a], Jx[:, 1, a]
        for a in range(9):
            h = np.array([1, 1, 1, 1, 1e-5, 1e-5, 1e-5, 1e-6, 1e-6])[a]
            d = (project(Xc, self.lens + h * np.eye(9)[a]) - project(Xc, self.lens - h * np.eye(9)[a])) / 2 / h
            A[2 * r, 6 * m + a], A[2 * r + 1, 6 * m + a] = d[:, 0], d[:, 1]
        A /= N["photo"]
        B /= N["photo"]
        who = np.repeat(self.I, 2)
        extra = []  # (row over cameras, detail, its block)
        name = []
        tied = self.hit[:len(self.laser)]
        for j, i in zip(self.laser, tied):
            if not self.good[i]:
                continue
            d = (self.X[i] - self.C[j]) / np.linalg.norm(self.X[i] - self.C[j])
            q = np.zeros(nc)
            q[6 * j + 3:6 * j + 6], q[6 * m + 9] = -d, 1
            # a beam that points aside hits the wall elsewhere: the range changes by the slant of the wall
            c, away = self.R[j] @ np.array([0, 1.0, 0]), np.linalg.norm(self.X[i] - self.C[j])
            self.slant[j] = -away * c[:2] / c[2]
            if self.find:
                q[beam:beam + 2] = self.slant[j]
            extra.append((q / s_laser, i, d / s_laser))
            name.append(("laser", j, i))
            # the beam is fixed in the camera: the detail it hits stays on the camera's axis, as well as the other photos can find it
            Xci = self.R[j] @ (self.X[i] - self.C[j])
            for a in range(2):
                q, b = np.zeros(nc), self.R[j][a] / Xci[2]
                q[6 * j:6 * j + 3] = np.cross(np.eye(3), Xci)[:, a] / Xci[2]
                q[6 * j + 3:6 * j + 6] = -b
                s = N["spot"] / self.lens[0]
                extra.append((q / s, i, b / s))
                name.append(("beam", j, i, a))
        if self.tape:
            a, b = self.hit[-2:]
            self.tape_pair = (a, b)
        # level: at each place the head has turned once round, so the camera's lean there is known
        for js in [[j] for j in range(m)] if self.each else [np.flatnonzero(self.place == k) for k in sorted(set(self.place[self.place >= 0]))]:
            for a in range(2):
                q = np.zeros(nc)
                for j in js:
                    q[6 * j:6 * j + 3] += self.R[j][:, a] / len(js)
                    if self.find and on_pole:
                        q[level:level + 3] += self.R[j][:, a] / len(js)
                extra.append((q / s_level, None, None))
                name.append(("level", js, a))
        if not (self.place >= 0).any():  # the rival has a spirit level on a few photos
            q = np.zeros((2, nc))
            for j in range(m):
                for a in range(2):
                    q[a, 6 * j:6 * j + 3] += self.R[j][:, a] / m
            extra += [(q[a] / N["level"], None, None) for a in range(2)]
            name += [("level", 0, a) for a in range(2)]
        for a in range(3):  # where it stands on the map and which way it faces don't matter here
            q = np.zeros(nc)
            q[3 + a::6][:m] = 1 / m / .01
            extra.append((q, None, None))
            name.append(("where",))
        q = np.zeros(nc)
        for j in range(m):
            q[6 * j:6 * j + 3] += self.R[j][:, 2] / m / .01
        extra.append((q, None, None))
        name.append(("where",))
        q = np.zeros(nc)
        q[6 * m + 9] = 1 / .002  # the laser's zero is known to 2 mm before the survey
        extra.append((q, None, None))
        name.append(("zero",))
        for a, far in [(beam, .003), (beam + 1, .003), (level, .02), (level + 1, .02), (level + 2, .02)]:  # hardly known before the survey
            q = np.zeros(nc)
            q[a] = 1 / (far if self.find else 1e-9)
            extra.append((q, None, None))
            name.append(("crooked",))
        return A, B, who, extra, name, nc, P

    def solve(self):
        A, B, who, extra, name, nc, P = self.jac()
        V = np.zeros((P, 3, 3))
        np.add.at(V, who, np.einsum("na,nb->nab", B, B))
        Wm = np.zeros((P, 3, nc))
        order = np.argsort(who, kind="stable")
        bounds = np.searchsorted(who[order], np.arange(P + 1))
        for i in range(P):
            o = order[bounds[i]:bounds[i + 1]]
            Wm[i] = B[o].T @ A[o]
        U = A.T @ A
        for q, i, b in extra:
            nz = np.flatnonzero(q)
            U[np.ix_(nz, nz)] += np.outer(q[nz], q[nz])
            if i is not None:
                V[i] += np.outer(b, b)
                Wm[i][:, nz] += np.outer(b, q[nz])
        if self.tape:  # one distance between two details
            a, b = self.tape_pair
            d = (self.X[b] - self.X[a]) / np.linalg.norm(self.X[b] - self.X[a]) / (NOISE["tape"] if self.tape < 15 else .002)
            # joins two details: carry it as one extra unknown-free row by letting the pair share a slack unknown with no cost
            self._tape = (a, b, d)
        good = np.flatnonzero(self.good)
        Vi = np.zeros_like(V)
        Vi[good] = np.linalg.inv(V[good])
        S = U - np.einsum("iab,iac,icd->bd", Wm[good], Vi[good], Wm[good], optimize=True)
        self.parts = A, B, who, extra, name, nc, P, Vi, Wm, good
        if self.tape:
            # rank-one update for the tape: work on the reduced system, with g = the tape row after the details are taken out
            a, b, d = self._tape
            g = -(d @ Vi[b] @ Wm[b] - d @ Vi[a] @ Wm[a])
            s2 = 1 + d @ Vi[a] @ d + d @ Vi[b] @ d
            S = S + np.outer(g, g) / s2
            self._g, self._s2 = g, s2
        self.Sf = np.linalg.cholesky(S + 1e-9 * np.diag(np.diag(S)))
        return self

    def draw(self, rng):
        """One made-up survey: the error of every detail, and what the solver thinks of itself isn't used."""
        A, B, who, extra, name, nc, P, Vi, Wm, good = self.parts
        N = NOISE
        e = rng.normal(0, N["photo"], (len(self.J), 2)) + N["wave"] * wave(self.uv, rng)
        e = (e / N["photo"]).ravel()
        gc, gx = A.T @ e, np.zeros((P, 3))
        np.add.at(gx, who, B * e[:, None])
        zero, scale, beam, lean = rng.normal(0, N["zero"]), rng.normal(0, N["scale"]), rng.normal(0, N["beam"], 2), rng.normal(0, N["level_all"], 2)
        on_pole = self.head == "pole"
        s_laser, s_level = (N["sway_laser"], N["sway_level"]) if on_pole else (N["laser"], N["level"])
        crooked = rng.normal(0, N["crooked"], 3) if on_pole else np.zeros(3)
        bend = rng.normal(0, N["bent"], (2, 2)) if self.each else np.zeros((2, 2))
        for (q, i, b), what in zip(extra, name):
            if what[0] == "laser":
                _, j, h = what
                away = np.linalg.norm(self.X[h] - self.C[j])
                v = (rng.normal(0, s_laser) + zero + scale * away + self.slant[j] @ beam) / s_laser
            elif what[0] == "level":
                turned = np.mean([self.R[j][:, what[2]] @ crooked for j in np.atleast_1d(what[1])])
                if self.each:  # bends with the angle between the sensor and the vertical
                    up = self.R[what[1][0]][:, 2]
                    turned += self.R[what[1][0]][0, what[2]] * bend[0] @ up[1:] + self.R[what[1][0]][2, what[2]] * bend[1] @ up[1:]
                v = (rng.normal(0, s_level) + lean[what[2]] + turned) / s_level
            elif what[0] == "beam":
                v = rng.normal()
            else:
                v = 0 if what[0] == "where" else 0
            gc = gc + q * v
            if i is not None:
                gx[i] += b * v
        t = 0
        if self.tape:
            a, b, d = self._tape
            t = rng.normal()
        rhs = gc - np.einsum("iab,iac,ic->b", Wm[good], Vi[good], gx[good], optimize=True)
        if self.tape:
            resid = t - (d @ Vi[b] @ gx[b] - d @ Vi[a] @ gx[a])
            rhs = rhs + self._g * resid / self._s2
        dc = np.linalg.solve(self.Sf.T, np.linalg.solve(self.Sf, rhs))
        dx = np.einsum("iab,ib->ia", Vi, gx - np.einsum("iab,b->ia", Wm, dc))
        if self.tape:
            lam = (t - d @ (dx[b] - dx[a])) / self._s2
            dx[b] += Vi[b] @ d * lam
            dx[a] -= Vi[a] @ d * lam
        self.last = dc
        return dx


    def own_range(self, a, b):
        """What the solver itself says about the distance between details a and b: one sigma."""
        A, B, who, extra, name, nc, P, Vi, Wm, good = self.parts
        u = (self.X[b] - self.X[a]) / np.linalg.norm(self.X[b] - self.X[a], axis=1)[:, None]
        g = np.einsum("na,nab,nbc->nc", u, Vi[b], Wm[b]) - np.einsum("na,nab,nbc->nc", u, Vi[a], Wm[a])
        own = np.einsum("na,nab,nb->n", u, Vi[a] + Vi[b], u)
        return np.sqrt(own + (np.linalg.solve(self.Sf, g.T) ** 2).sum(0))


def distances(X, dx, idx, lo, hi, rng, n=3000, pairs=False):
    a, b = rng.choice(idx, n), rng.choice(idx, n)
    d = np.linalg.norm(X[a] - X[b], axis=1)
    k = (d > max(lo, .2)) & (d < hi)
    a, b = a[k], b[k]
    e = np.linalg.norm(X[a] + dx[a] - X[b] - dx[b], axis=1) - d[k]
    return (e, a, b) if pairs else e


def lean(X, dx, idx, rng, n=3000):
    """Sideways error between a detail near the ground and one near the top, scaled to 20 m."""
    low, top = idx[X[idx, 2] < 5], idx[X[idx, 2] > 15]
    a, b = rng.choice(low, n), rng.choice(top, n)
    return np.hypot(*((dx[b] - dx[a])[:, :2] * (20 / (X[b] - X[a])[:, 2:])).T)


def run(name, draws=60, seed=1, noise=None, **how):
    keep = dict(NOISE)
    NOISE.update(noise or {})
    try:
        return measure(name, draws, seed, how)
    finally:
        NOISE.update(keep)


def measure(name, draws, seed, how):
    s = Survey(seed=seed, **how).solve()
    rng = np.random.default_rng(seed + 1000)
    e, inside = [[], [], []], []
    for _ in range(draws):
        dx = s.draw(rng)
        e[0].append(distances(s.X, dx, s.targets, 0, 3, rng))
        err, a, b = distances(s.X, dx, s.targets, 10, 30, rng, pairs=True)
        e[1].append(err)
        e[2].append(lean(s.X, dx, s.targets, rng))
        inside.append(abs(err[:200]) / s.own_range(a[:200], b[:200]))
    q = [1000 * np.quantile(abs(np.concatenate(x)), .95) for x in e]
    r = np.concatenate(inside)
    print(f"{name:52s} {len(s.cams):4d} photos {len(s.laser):3d} shots  95 %: {q[0]:5.1f} {q[1]:6.1f}  lean {q[2]:5.1f} mm   own 90 % range holds {100 * np.mean(r < 1.645):3.0f} %, "
          f"needs x{np.quantile(r, .9) / 1.645:.1f}", flush=True)
    return q


TURN = dict(head="turning")
FIRST = [(a, dict(TURN, find=False, **b)) for a, b in [
    ("Street 12 m, 17 mm lens", dict(away=12, lens=.017)),
    ("Street 12 m, 25 mm lens", dict(away=12, lens=.025)),
    ("Courtyard 8 m, 17 mm lens", dict(away=8, lens=.017)),
    ("Rival: same photos, one 10 m tape, no laser", dict(away=12, lens=.017, shots=0, tape=10)),
    ("3 places, not 5", dict(away=12, lens=.017, places=3)),
    ("4 shots at each place, not 12", dict(away=12, lens=.017, shots=4)),
    ("No photos on the walk", dict(away=12, lens=.017, walk=99)),
    ("Far 40 m, 17 mm lens", dict(away=40, lens=.017)),
    ("Far 40 m, 25 mm lens", dict(away=40, lens=.025)),
    ("Far 40 m, 50 mm lens", dict(away=40, lens=.050)),
]]
SECOND = [
    ("POLE, street 12 m, 17 mm lens", dict(away=12, lens=.017)),
    ("Turning head, beam found by the solver", dict(TURN, away=12, lens=.017)),
    ("Rival: pole's photos, one 20 m by hand, no laser", dict(away=12, lens=.017, shots=False, tape=20)),
    ("Pole, courtyard 8 m", dict(away=8, lens=.017)),
    ("Pole, one way only", dict(away=12, lens=.017, heights=(2.3,))),
    ("Pole, a stop every 3 m", dict(away=12, lens=.017, step=3)),
    ("Pole, never turned half round", dict(away=12, lens=.017, flips=0)),
    ("Pole, 25 mm lens", dict(away=12, lens=.025)),
    ("Pole, far 40 m, 17 mm lens", dict(away=40, lens=.017)),
    ("Pole, far 40 m, 25 mm lens", dict(away=40, lens=.025)),
    ("Pole, far 40 m, 50 mm lens", dict(away=40, lens=.050)),
    ("Pole, far 40 m, 50 mm lens, 40 m of walk", dict(away=40, lens=.050, ground=40)),
]

STAND = dict(away=12, lens=.017, shots=False, tape=20, every=3)  # the design: a light stand, no laser on it, one 20 m distance by hand
STEADY = dict(sway_level=np.radians(.025))
MAP = dict(STEADY, wave=.125)
THIRD = [
    ("STAND, street 12 m, 17 mm lens, lens map", dict(STAND, noise=MAP)),
    ("The same without the lens map", dict(STAND, noise=STEADY)),
    ("The same, sways like a pole", dict(STAND, noise=dict(wave=.125))),
    ("The same, half turn only at the ends", dict(STAND, noise=MAP, every=0)),
    ("The same, a stop every 3 m", dict(STAND, noise=MAP, step=3, every=2)),
    ("Courtyard 8 m", dict(STAND, noise=MAP, away=8)),
    ("Narrow courtyard 5 m", dict(STAND, noise=MAP, away=5)),
    ("Far 40 m, 50 mm lens, 40 m of walk", dict(STAND, noise=MAP, away=40, lens=.050, ground=40)),
    ("Turning head on a tripod, with lens map", dict(TURN, away=12, lens=.017, noise=MAP)),
]

DESIGN = dict(away=12, lens=.017, shots=False, tape=20, turns=True, each=True)
FOURTH = [("Level once at each stop, street 12 m, 17 mm lens", dict(DESIGN, each=False, noise=MAP))]
FIFTH = [
    ("DESIGN, street 12 m, 17 mm lens", dict(DESIGN, noise=MAP)),
    ("Without the lens map", dict(DESIGN, noise=STEADY)),
    ("Sways like a pole, 0.05 degrees", dict(DESIGN, noise=dict(wave=.125))),
    ("Without the lens map, and it sways", DESIGN),
    ("One way only, camera at 2.3 m", dict(DESIGN, noise=MAP, heights=(2.3,))),
    ("A stop every 3 m", dict(DESIGN, noise=MAP, step=3)),
    ("Half of what it could see is hidden", dict(DESIGN, noise=MAP, gone=.6)),
    ("Courtyard 8 m", dict(DESIGN, noise=MAP, away=8)),
    ("Narrow courtyard 5 m", dict(DESIGN, noise=MAP, away=5)),
    ("Far 40 m, 17 mm lens, 40 m of walk", dict(DESIGN, noise=MAP, away=40, ground=40)),
    ("Far 40 m, 50 mm lens, 40 m of walk", dict(DESIGN, noise=MAP, away=40, lens=.050, ground=40)),
]

if __name__ == "__main__":
    if "--first" in sys.argv:
        for name, how in FIRST:
            run(name, **how)
    elif "--second" in sys.argv:
        for name, how in SECOND:
            run(name, **how)
    elif "--check" in sys.argv:
        how = FIFTH[0][1]
        run("Stand", **how)
        run("Stand, twice the details", n=1800, **how)
        run("Stand, twice the draws", draws=120, **how)
        for seed in (7, 8, 9):
            run(f"Stand, another house and other matches, {seed}", seed=seed, **how)
    elif "--third" in sys.argv:
        for name, how in THIRD:
            run(name, **how)
    elif "--fourth" in sys.argv:
        for name, how in FOURTH:
            run(name, **how)
    else:
        for name, how in FIFTH:
            run(name, **how)
