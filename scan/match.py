"""Finds the same detail in two photos. Everything runs on this computer."""
import time

import cv2
import numpy as np


def upright(pose):
    """Quarter turns that bring the top of a photo up, from how the camera was held."""
    up = pose[2, :3]  # the world's up, as the camera sees it: x right, y down
    return int(np.argmax([-up[1], up[0], up[1], -up[0]]))


class Sift:
    """The classic way. It needs corners and print, so it finds little on plain walls."""

    def __init__(self):
        self.find, self.pair = cv2.SIFT_create(3000, contrastThreshold=0.01), cv2.BFMatcher(cv2.NORM_L2)

    def prepare(self, grey, pose):
        kp, de = self.find.detectAndCompute(grey, None)
        if de is None:
            return np.zeros((0, 2)), np.zeros((0, 128), np.float32)
        de = np.sqrt(de / (np.abs(de).sum(1, keepdims=True) + 1e-9)).astype(np.float32)
        return (np.array([k.pt for k in kp]) + 0.5) / grey.shape[1], de

    def __call__(self, a, b):
        if min(len(a[0]), len(b[0])) < 2:
            return np.zeros((0, 2)), np.zeros((0, 2))
        k = [(m[0].queryIdx, m[0].trainIdx) for m in self.pair.knnMatch(a[1], b[1], 2) if m[0].distance < 0.8 * m[1].distance]
        k = np.array(k, int).reshape(-1, 2)
        return a[0][k[:, 0]], b[0][k[:, 1]]


def patient(work, tries=6, wait=5.0):
    """Does `work`, and once more after a pause if the graphics chip was busy: macOS breaks a calculation off when the screen needs the chip."""
    for i in range(tries):
        try:
            return work()
        except RuntimeError as e:
            if "MPS" not in str(e) or i == tries - 1:
                raise
            time.sleep(wait * 2**i)


class Learned:
    """Efficient LoFTR (Apache-2.0): compares whole pictures, so it also works on walls and cupboards without print."""

    NAME, REVISION = "zju-community/efficientloftr", "face1a79050ffa3e9da28720d1cf93aaf2e8f421"

    def __init__(self, sure=0.2):
        import torch
        from transformers import EfficientLoFTRForKeypointMatching

        self.torch, self.sure = torch, sure
        self.dev = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
        self.net = EfficientLoFTRForKeypointMatching.from_pretrained(self.NAME, revision=self.REVISION).to(self.dev).eval()

    def prepare(self, grey, pose):
        k = upright(pose)
        return np.rot90(cv2.resize(grey, (640, 480), interpolation=cv2.INTER_AREA), k), k

    def __call__(self, a, b):
        h, w = np.maximum(a[0].shape, b[0].shape)
        x = np.zeros((1, 2, 3, h, w), np.float32)
        for i, (im, _) in enumerate((a, b)):
            x[0, i, :, : im.shape[0], : im.shape[1]] = im / 255

        def work():
            with self.torch.no_grad():
                o = self.net(pixel_values=self.torch.from_numpy(x).to(self.dev))
            return [t[0].float().cpu().numpy() for t in (o.matches, o.matching_scores, o.keypoints)]

        m, s, p = patient(work)
        ok = (m[0] >= 0) & (s[0] > self.sure)
        return tuple(_turn_back(q * [w, h], k) / 640 for q, k in ((p[0][ok], a[1]), (p[1][m[0][ok].astype(int)], b[1])))


def _turn_back(p, k, w=640, h=480):
    """Where a place in a picture that was turned by k quarters (np.rot90) lies in the picture as it was, w wide and h high."""
    x, y = p[:, 0], p[:, 1]
    return np.stack([(x, y), (w - y, x), (w - x, h - y), (y, h - x)][k], 1)
