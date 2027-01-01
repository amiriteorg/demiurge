"""Sharper depth: what the photo shows about shapes, at the distances that the depth sensor measured.

The phone's depth picture has 256 by 192 dots, so a cable, a knob or a chair leg falls between them.
Prompt Depth Anything (Apache-2.0) looks at the photo and the sensor's depth together and draws a depth
picture eleven times as fine. It gets shapes right, but not distances: in our test rooms all of its pictures
lay about 2 cm too far. So `tie` moves every one of them back onto the sensor's sure readings.

It runs on this computer. The photos go nowhere.
"""
import cv2
import numpy as np

from load import Frame
from match import patient, upright

SMALL = "depth-anything/prompt-depth-anything-vits-hf", "6f3768a5383d95a904ec00d2a7ca3bd186f8797e"
LARGE = "depth-anything/prompt-depth-anything-vitl-hf", "abfaa0958bbe7382633e90ffb6373cfee61239ed"
LOOK, KEEP = (1008, 756), (672, 504)  # what the model sees, and what we keep of its answer
_MEAN, _STD = np.array([0.485, 0.456, 0.406], np.float32), np.array([0.229, 0.224, 0.225], np.float32)


def model(which=LARGE):
    import torch
    from transformers import PromptDepthAnythingForDepthEstimation

    dev = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
    net = PromptDepthAnythingForDepthEstimation.from_pretrained(which[0], revision=which[1]).to(dev).eval()

    def guess(photo, depth):
        x = (photo.astype(np.float32) / 255 - _MEAN) / _STD

        def work():
            with torch.no_grad():
                y = net(
                    pixel_values=torch.from_numpy(x.transpose(2, 0, 1)[None].copy()).to(dev),
                    prompt_depth=torch.from_numpy(depth[None, None].copy()).to(dev),
                ).predicted_depth[0]
            return y.float().cpu().numpy()

        return patient(work)

    return guess


def tie(d, read, trust, reach=6):
    """Move the model's depth `d` onto the sensor's sure readings, smoothly, and say where there were any nearby."""
    h, w = read.shape
    a = cv2.resize(d, (w, h), interpolation=cv2.INTER_AREA)
    k = np.ones((5, 5), np.uint8)
    calm = lambda x: cv2.dilate(x, k) - cv2.erode(x, k) < 0.03 + 0.05 * x
    sure = (trust >= 2) & (read > 0.25) & calm(read) & calm(a)
    if sure.sum() < 50:
        return d, np.zeros(d.shape, np.uint8)
    gap = read - a
    middle = float(np.median(gap[sure]))
    sure &= np.abs(gap - middle) < 0.08
    blur = lambda x: cv2.GaussianBlur(x.astype(np.float32), (0, 0), reach)
    move = (blur(np.where(sure, gap, 0)) + 0.02 * middle) / (blur(sure) + 0.02)
    near = cv2.dilate((trust >= 2).astype(np.uint8), np.ones((7, 7), np.uint8))
    size = d.shape[::-1]
    return d + cv2.resize(move.astype(np.float32), size), np.where(cv2.resize(near, size, interpolation=cv2.INTER_NEAREST) > 0, 2, 1).astype(np.uint8)


def sharpen(frames, guess, log=print):
    """Gives every frame with a photo a second, finer depth picture: `frame.fine`."""
    n = 0
    for f in frames:
        if f._photo is None or not f.extra.get("sharp_photo"):
            continue
        read, trust = f.depth()
        turn = upright(f.pose)  # the model knows upright rooms best
        im = cv2.resize(f.photo(), LOOK, interpolation=cv2.INTER_AREA)
        d = np.rot90(guess(np.rot90(im, turn), np.rot90(read, turn)), -turn)
        d = cv2.resize(d.copy(), KEEP, interpolation=cv2.INTER_NEAREST)
        d, t = tie(d, read, trust)
        d = np.where((d > 0) & (d < 20), d * 1000, 0).astype(np.uint16)
        s = KEEP[0] / f.size[0]
        f.fine = Frame(f.time, f.pose, f.K * np.array([[s, 1, s], [1, s, s], [1, 1, 1]]), KEEP,
                       lambda d=d, t=t: (d.astype(np.float32) / 1000, t), f._photo, f.ev, f.extra)
        n += 1
    log(f"sharpened {n} depth pictures")
    return frames
