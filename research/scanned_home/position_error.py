"""How wrong may a planner be about where a thing is before its picks fail? Simulated only.

Uses the public project york1to/mmpga (MIT, commit a76ec81): a robot that tidies a scanned flat and reads every position
exactly from the simulator. We leave its planner alone and add one thing: the hand goes to a place that is off by a few
millimetres, as it would if a camera had measured the position. Or the jaws' pads are made more slippery.

    python position_error.py MMPGA_DIR OUT.csv --only plain                 which things it picks at the first try
    python position_error.py MMPGA_DIR OUT.csv --from PLAIN.csv             those again, with errors
    ... --half                                                              with half the time step

The things are the ones that its published run moved by more than 15 cm. Every try starts from the flat as scanned.
"""
import argparse
import csv
import multiprocessing
import os
import signal
import sys
import time

import numpy as np

ERRORS_MM = 5, 10, 20, 30
DIRECTIONS = 2  # random ones in space for each thing, the same for all sizes of error
PAD_FRICTION = 0.5, 0.3  # the model has 1.0
CPU_SECONDS = 150  # after that a try counts as failed
FIELDS = "item kg condition direction how first_try in_the_end tries knocked_over robot_seconds cpu_seconds reason".split()


def things(mmpga):
    """What the published run moved by more than 15 cm, and one hand can carry."""
    from robot_tools import MOST, Robot
    from run import Run

    run, robot = Run(), Robot()
    before, after = run.at(0), run.at(run.n - 1)
    out = []
    for name in sorted(robot.items):
        body = robot.body(name)
        if robot.m.body_dofnum[body] != 6 or name == "bed-duvet":
            continue
        at = robot.m.jnt_qposadr[robot.m.body_jntadr[body]]
        if np.linalg.norm(after[at : at + 3] - before[at : at + 3]) > 0.15 and robot.m.body_subtreemass[body] <= MOST:
            out.append(name)
    return out


def start(half):
    global ROBOT, SCANNED, PADS
    import tries

    class Off(tries.Copy):
        error = np.zeros(3)
        calls = ()

        def take(self, item, c, p, *more):
            why = super().take(item, c, p + self.error, *more)
            self.calls.append((int(more[3]), why))
            return why

    ROBOT = Off(at=tries.START)
    if half:
        ROBOT.m.opt.timestep /= 2
    SCANNED = tries.state(ROBOT)
    names = [ROBOT.m.body(b).name for b in ROBOT.m.geom_bodyid]
    PADS = np.array(["-finger-" in n and n.endswith(("-a", "-b")) for n in names])


def attempt(job):
    import tries

    item, condition, direction = job
    r = ROBOT
    kind, _, size = condition.partition(" ")
    tries.enter(r, SCANNED)
    r.brief, r.calls, r.error = True, [], np.zeros(3)
    # one hand, no second plan: we ask about the pick itself
    r.pick_both = lambda i: dict(ok=False, reason="one hand only")
    if kind == "error":
        v = np.random.default_rng([sum(map(ord, item)), direction]).normal(size=3)
        r.error = v / np.linalg.norm(v) * float(size) / 1000
    friction = r.m.geom_friction.copy()
    if kind == "friction":
        r.m.geom_friction[PADS, 0] = float(size)
    was = r.d.xpos.copy(), r.d.xmat.copy()
    t, cpu = r.d.time, time.process_time()

    def late(*_):
        raise TimeoutError

    signal.signal(signal.SIGPROF, late)
    signal.setitimer(signal.ITIMER_PROF, CPU_SECONDS)
    ok, why, knocked = False, "", 0
    try:
        out = r.pick(item, clear=0)
        ok, why = out["ok"], out["reason"] or ""
        if ok:
            r.run(2.0)
            ok = bool(r.held(out["hand"]))
            why = "" if ok else "dropped within two seconds"
        knocked = len(tries.upset(r, was, {item}))
    except TimeoutError:
        why = "out of time"
    except Exception as e:
        why = f"{type(e).__name__}: {e}"
    finally:
        signal.setitimer(signal.ITIMER_PROF, 0)
        r.m.geom_friction[:] = friction
    first = bool(r.calls) and r.calls[0][1] is None
    how = ("jaws", "cloth", "cup", "slide")[r.calls[0][0]] if r.calls else "none"
    kg = float(r.m.body_subtreemass[r.body(item)])
    return [item, round(kg, 3), condition, direction, how, int(first and (ok or len(r.calls) > 1)), int(ok), len(r.calls),
            knocked, round(r.d.time - t, 1), round(time.process_time() - cpu, 1), str(why)[:90]]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mmpga")
    p.add_argument("out")
    p.add_argument("--only")
    p.add_argument("--from", dest="plain")
    p.add_argument("--half", action="store_true")
    p.add_argument("--first", type=int, default=10**6, help="only so many things")
    a = p.parse_args()
    sys.path.insert(0, a.mmpga)
    os.environ["PYTHONPATH"] = a.mmpga
    if a.plain:
        items = [r["item"] for r in csv.DictReader(open(a.plain)) if r["first_try"] == "1"]
    else:
        items = things(a.mmpga)
    items = items[: a.first]
    print(len(items), "things", flush=True)
    jobs = [(i, "plain", 0) for i in items] if a.only == "plain" or a.half else []
    if a.only != "plain":
        jobs += [(i, f"error {e}", k) for e in ERRORS_MM for k in range(DIRECTIONS) for i in items]
        jobs += [(i, f"friction {f}", 0) for f in PAD_FRICTION for i in items] if not a.half else []
    with multiprocessing.get_context("spawn").Pool(os.cpu_count(), start, (a.half,)) as pool, open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        t = time.time()
        for n, row in enumerate(pool.imap_unordered(attempt, jobs), 1):
            w.writerow(row)
            f.flush()
            if n % 50 == 0 or n == len(jobs):
                print(f"{n} of {len(jobs)} after {time.time() - t:.0f} s", flush=True)


if __name__ == "__main__":
    main()
