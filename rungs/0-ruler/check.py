"""Rung 0: run both engines at two time steps and hold them against the exact answers.

Usage: python check.py          (needs `cargo` and the Python package `mujoco`)
"""
import pathlib
import subprocess
import sys

import exact
import mujoco_engine

HERE = pathlib.Path(__file__).parent
ENGINE = HERE.parent.parent / "engine"
NEAR, STEADY = 0.01, 0.001          # the pass mark


def ours(dt):
    out = subprocess.run(["cargo", "run", "-q", "--release", "--", "rung0", str(dt)], cwd=ENGINE, capture_output=True, text=True, check=True).stdout
    return {k: float(v) for k, v in (line.split("\t") for line in out.splitlines())}


def judge(name, coarse, fine):
    """Print one engine's table and return the answers that miss."""
    print(f"\n### {name}\n\n| Answer | Exact | Engine | Off by | Half the step moves it | |\n|---|---|---|---|---|---|")
    missed = []
    for k, x in exact.answers().items():
        off, moved = coarse[k] / x - 1, fine[k] / coarse[k] - 1
        good = abs(off) <= NEAR and abs(moved) <= STEADY
        if not good:
            missed.append(k)
        print(f"| {k} | {x:.6f} | {coarse[k]:.6f} | {off:+.4%} | {moved:+.4%} | {'pass' if good else '**miss**'} |")
    print(f"\n{len(coarse.keys() & exact.answers().keys()) - len(missed)} of {len(exact.answers())} pass.")
    return missed


if __name__ == "__main__":
    a = ours(0.001), ours(0.0005)
    m = mujoco_engine.answers(0.0001), mujoco_engine.answers(0.00005)
    missed = judge("Ours, 1 ms and 0.5 ms", *a) + judge("MuJoCo, 0.1 ms and 0.05 ms", *m)
    print("\n### Extra: a block that must stay put for 10 s on a 10° slope\n")
    print(f"- Ours: {a[0]['extra: creep on a 10° slope in 10 s, mm']:.3f} mm")
    for label, dt, noslip, shipped in (("as it comes", 0.002, 0, True), ("as it comes, with the no-slip option", 0.002, 10, True), ("our stiff contact", 0.0001, 0, False)):
        print(f"- MuJoCo, {label}: {mujoco_engine.creep(dt, noslip, shipped):.3f} mm")
    print("\n**Rung 0 " + ("has passed.**" if not missed else f"hasn't passed: {len(missed)} misses.**"))
    sys.exit(bool(missed))
