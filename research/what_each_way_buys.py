#!/usr/bin/env python3
"""Two small calculations for "Ways to tackle robotics". Standard library only.

1. One scale for before-and-after tests: which share of the failures did a change remove?
   share = 1 - (failure rate after) / (failure rate before)
2. What is noticing a failure worth in a job of several steps, against a better robot brain?
"""
import csv
import math
import pathlib
import random

HERE = pathlib.Path(__file__).parent


def share_removed(ok0, n0, ok1, n1, z=1.96):
    """Share of failures removed, with its 95% range (log method for a ratio of two rates)."""
    a, b = n1 - ok1, n0 - ok0
    point = 1 - (a / n1) / (b / n0)
    if a == 0:  # half a failure instead of none, so that the range exists
        a, n1 = 0.5, n1 + 0.5
    ratio = (a / n1) / (b / n0)
    se = math.sqrt(1 / a - 1 / n1 + 1 / b - 1 / n0)
    return point, 1 - ratio * math.exp(z * se), 1 - ratio * math.exp(-z * se)


def comparisons(path=HERE / "data" / "ways_compared.csv"):
    for r in csv.DictReader(open(path, encoding="utf-8")):
        if r["n0"]:
            v = [int(r[k]) for k in ("ok0", "n0", "ok1", "n1")]
            r["p0"], r["p1"] = v[0] / v[1], v[2] / v[3]
            r["share"], r["lo"], r["hi"] = share_removed(*v)
        else:  # the pepper robot: rates without counts
            r["p0"], r["p1"] = 0.18, 0.61
            r["share"], r["lo"], r["hi"] = 1 - 0.39 / 0.82, None, None
        yield r


def step(p, caught=0.0, back=0.0, false=0.0, spoil=0.0, retries=2):
    """Chance that one step ends well.

    p       chance that a try works
    caught  share of failures that raise an alarm
    back    chance that the scene can be put back after a real alarm
    false   share of good tries that raise an alarm anyway
    spoil   chance that a needless rescue ruins a good try
    """
    s = p
    for _ in range(retries):
        s = p * (1 - false * spoil) + (1 - p) * caught * back * s
    return s


def simulate(p, caught, back, false, spoil, retries, rounds, rng):
    good = 0
    for _ in range(rounds):
        for left in range(retries, -1, -1):
            if rng.random() < p:
                good += not (left and rng.random() < false and rng.random() < spoil)
                break
            if not (left and rng.random() < caught and rng.random() < back):
                break
    return good / rounds


def break_even(caught, back, false, spoil):
    """A robot better than this is made worse by the alarm: p/(1-p) = caught*back / (false*spoil)."""
    odds = caught * back / (false * spoil)
    return odds / (1 + odds)


# Alarms: two as measured on 100 real runs by REGAIN (arXiv 2612.43849, Table E.3); the contact check is assumed.
# There "balanced accuracy" = (caught + 1 - false) / 2, so false = caught + 1 - 2 * accuracy.
ALARMS = {
    "camera alarm that catches 55%": (0.55, 0.55 + 1 - 2 * 0.74),
    "camera alarm that catches 78%": (0.78, 0.78 + 1 - 2 * 0.66),
    "check by contact (assumed)": (0.95, 0.01),
}
BACK, SPOIL = 0.6, 0.3  # assumed


def self_check():
    p, lo, hi = share_removed(27, 90, 87, 90)
    assert abs(p - (1 - 3 / 63)) < 1e-12 and lo < p < hi
    rng = random.Random(1)
    draws = sorted(1 - (sum(rng.random() < 25 / 310 for _ in range(310)) or 0.5) / max(1, sum(rng.random() < 147 / 310 for _ in range(310))) for _ in range(4000))
    _, lo, hi = share_removed(163, 310, 285, 310)
    assert abs(lo - draws[100]) < 0.03 and abs(hi - draws[3899]) < 0.03, (lo, hi, draws[100], draws[3899])
    for args in ((0.9, 0.55, 0.6, 0.07, 0.3, 2), (0.5, 0.78, 0.6, 0.46, 0.3, 3)):
        assert abs(step(*args) - simulate(*args, 200_000, rng)) < 0.005
    b = break_even(0.78, BACK, 0.46, SPOIL)
    gain = lambda q: (1 - q) * 0.78 * BACK - q * 0.46 * SPOIL  # first alarm: rescued minus spoiled
    assert abs(gain(b)) < 1e-12 and gain(b - 0.01) > 0 > gain(b + 0.01)


if __name__ == "__main__":
    self_check()
    print("Share of failures removed (different tasks, so not a ranking)\n")
    for r in sorted(comparisons(), key=lambda r: -r["share"]):
        rng = f'{r["lo"]*100:4.0f} to {r["hi"]*100:3.0f}%' if r["lo"] is not None else "   not given"
        print(f'{r["way"]:42s}{r["p0"]*100:6.1f} -> {r["p1"]*100:5.1f}%  {r["share"]*100:4.0f}%  {rng}  {r["tester"]}')
    print("\nA job of ten steps, whole job done; two retries; put back 60%, needless rescue spoils 30% (assumed)\n")
    print(f'{"each try works":34s}' + "".join(f"{q:8.0%}" for q in (0.5, 0.8, 0.9, 0.95, 0.99)))
    rows = [("no alarm", (0, 0, 0, 0))] + [(k, (c, BACK, f, SPOIL)) for k, (c, f) in ALARMS.items()]
    for name, a in rows:
        print(f"{name:34s}" + "".join(f"{step(q, *a)**10:8.1%}" for q in (0.5, 0.8, 0.9, 0.95, 0.99)))
    print()
    for k, (c, f) in ALARMS.items():
        print(f"{k}: false alarms {f:.0%}, harms any robot better than {break_even(c, BACK, f, SPOIL):.1%}")
