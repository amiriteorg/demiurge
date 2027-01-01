"""Test 1, simulated: how wrong are the distances that the surveyor reports for a house front?

    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python surveyor/simulate.py          every case, about two minutes
    ... simulate.py --check                                                                            the doubling test and the full solver

Photos and laser distances are solved together (bundle adjustment). Here the solver's answer is worked out to first order: the errors that we draw go through
the same least squares that the real solver would use. --check compares that with a real, repeated solve.

The solver is told about: noise of a detail in a photo, noise of a laser shot, an unknown lens (9 numbers), a laser with an unknown zero, an unknown small tilt.
It is NOT told about: a wavy lens error that its 9 numbers can't describe, a laser whose scale is off, and a laser beam that has moved against the camera.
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


def plan(away, lens, places=5, walk=1.5, eye=1.7, shots=12, high=(1.7, 2.3)):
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
    """One plan: who sees what, and the least squares behind it. Unknown: 6 per photo, 9 for the lens, 1 zero of the laser, 3 per detail."""

    def __init__(self, away, lens, n=900, targets=160, seed=0, tape=False, max_angle=40, gone=.35, **how):
        rng = np.random.default_rng(seed)
        self.tape, self.lens = tape, LENS0(lens)
        self.cams, self.laser = plan(away, lens, **how)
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
            hit += [np.array([2.0, 0, 1.5]), np.array([12.0, 0, 1.5])]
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
        nc = 6 * m + 9 + 1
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
            extra.append((q / N["laser"], i, d / N["laser"]))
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
        for k in sorted(set(self.place[self.place >= 0])):
            js = np.flatnonzero(self.place == k)
            for a in range(2):
                q = np.zeros(nc)
                for j in js:
                    q[6 * j:6 * j + 3] += self.R[j][:, a] / len(js)
                extra.append((q / N["level"], None, None))
                name.append(("level", k, a))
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
            d = (self.X[b] - self.X[a]) / np.linalg.norm(self.X[b] - self.X[a]) / NOISE["tape"]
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
        for (q, i, b), what in zip(extra, name):
            if what[0] == "laser":
                _, j, h = what
                v = self.X[h] - self.C[j]
                away = np.linalg.norm(v)
                # a beam that points beam[0] aside hits the wall further on: the range changes by the slant of the wall
                c = self.R[j] @ np.array([0, 1.0, 0])
                slant = -(c[0] * beam[0] + c[1] * beam[1]) / c[2] * away
                v = (rng.normal(0, N["laser"]) + zero + scale * away + slant) / N["laser"]
            elif what[0] == "level":
                v = (rng.normal(0, N["level"]) + lean[what[2]]) / N["level"]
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


def distances(X, dx, idx, lo, hi, rng, n=3000):
    a, b = rng.choice(idx, n), rng.choice(idx, n)
    d = np.linalg.norm(X[a] - X[b], axis=1)
    k = (d > max(lo, .2)) & (d < hi)
    a, b = a[k], b[k]
    return np.linalg.norm(X[a] + dx[a] - X[b] - dx[b], axis=1) - d[k]


def lean(X, dx, idx, rng, n=3000):
    """Sideways error between a detail near the ground and one near the top, scaled to 20 m."""
    low, top = idx[X[idx, 2] < 5], idx[X[idx, 2] > 15]
    a, b = rng.choice(low, n), rng.choice(top, n)
    return np.hypot(*((dx[b] - dx[a])[:, :2] * (20 / (X[b] - X[a])[:, 2:])).T)


def run(name, draws=60, seed=1, **how):
    s = Survey(seed=seed, **how).solve()
    rng = np.random.default_rng(seed + 1000)
    e = [[], [], []]
    for _ in range(draws):
        dx = s.draw(rng)
        e[0].append(distances(s.X, dx, s.targets, 0, 3, rng))
        e[1].append(distances(s.X, dx, s.targets, 10, 30, rng))
        e[2].append(lean(s.X, dx, s.targets, rng))
    q = [1000 * np.quantile(abs(np.concatenate(x)), .95) for x in e]
    print(f"{name:58s} {len(s.cams):4d} photos {len(s.laser):3d} shots {len(s.J):6d} seen   95 %: {q[0]:5.1f} {q[1]:6.1f}  lean {q[2]:5.1f} mm", flush=True)
    return q


CASES = [
    ("Street 12 m, 17 mm lens", dict(away=12, lens=.017)),
    ("Street 12 m, 25 mm lens", dict(away=12, lens=.025)),
    ("Courtyard 8 m, 17 mm lens", dict(away=8, lens=.017)),
    ("Rival: same photos, one 10 m tape, no laser", dict(away=12, lens=.017, shots=0, tape=True)),
    ("3 places, not 5", dict(away=12, lens=.017, places=3)),
    ("4 shots at each place, not 12", dict(away=12, lens=.017, shots=4)),
    ("No photos on the walk", dict(away=12, lens=.017, walk=99)),
    ("Far 40 m, 17 mm lens", dict(away=40, lens=.017)),
    ("Far 40 m, 25 mm lens", dict(away=40, lens=.025)),
    ("Far 40 m, 50 mm lens", dict(away=40, lens=.050)),
]

if __name__ == "__main__":
    if "--check" in sys.argv:
        run("Base", draws=60, **CASES[0][1])
        run("Base, twice the details", draws=60, n=1800, **CASES[0][1])
        run("Base, another house and plan of matches", draws=60, seed=7, **CASES[0][1])
        run("Base, twice the draws", draws=120, **CASES[0][1])
    else:
        for name, how in CASES:
            run(name, **how)
