"""Rung 0: run both engines at two time steps and hold them against the exact answers.

Usage: python check.py ROUND        (needs `cargo` and the Python package `mujoco`; takes a few minutes)
"""
import pathlib
import subprocess
import sys

import exact
import mujoco_engine

HERE = pathlib.Path(__file__).parent
ENGINE = HERE.parent.parent / "engine"
NEAR, STEADY = 0.01, 0.001          # the pass mark


def ours(n, dt):
    out = subprocess.run(["cargo", "run", "-q", "--release", "--", "rung0", str(n), str(dt)], cwd=ENGINE, capture_output=True, text=True, check=True).stdout
    return {k: float(v) for k, v in (line.split("\t") for line in out.splitlines())}


def judge(name, right, coarse, fine):
    """Print one engine's table and return the answers that miss."""
    print(f"\n### {name}\n\n| Answer | Exact | Engine | Off by | Half the step moves it | |\n|---|---|---|---|---|---|")
    missed = []
    for k, x in right.items():
        off, moved = coarse[k] / x - 1, fine[k] / coarse[k] - 1
        good = abs(off) <= NEAR and abs(moved) <= STEADY
        if not good:
            missed.append(k)
        print(f"| {k} | {x:.6f} | {coarse[k]:.6f} | {off:+.4%} | {moved:+.4%} | {'pass' if good else '**miss**'} |")
    print(f"\n{len(right) - len(missed)} of {len(right)} pass.")
    return missed


if __name__ == "__main__":
    n = int(sys.argv[1])
    case = exact.ROUNDS[n]
    right = exact.answers(case)
    a = ours(n, 0.001), ours(n, 0.0005)
    m = mujoco_engine.answers(case), mujoco_engine.answers(case, 0.5)
    missed = judge("Ours, 1 ms and 0.5 ms", right, *a) + judge("MuJoCo, 0.1 ms and half (slope 2 µs, ball 0.5 µs, and half)", right, *m)

    print("\n### MuJoCo's bounces against what a 1 ms contact should give\n\n| Answer | Should be off by | Is off by |\n|---|---|---|")
    for k, v in exact.soft_bounces(case).items():
        print(f"| {k} | {v / right[k] - 1:+.3%} | {m[1][k] / right[k] - 1:+.3%} |")

    print(f"\n### Extra: a block that must stay put for 10 s on a {case.hold}° slope\n")
    print(f"- Ours: {a[0]['extra: creep in 10 s, mm']:.3f} mm")
    for label, dt, noslip, shipped in (("as it comes", 0.002, 0, True), ("as it comes, with the no-slip option", 0.002, 10, True), ("our stiff contact", 0.0001, 0, False)):
        print(f"- MuJoCo, {label}: {mujoco_engine.creep(case, dt, noslip, shipped):.3f} mm")
    print("\n**" + ("Everything passes." if not missed else f"Misses: {len(missed)}.") + "**")
    sys.exit(bool(missed))
