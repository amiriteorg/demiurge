# Forecast: how wrong may a planner be about where a thing is?

Written on 31 December 2026, after the error-free run and before any run with errors. Not edited afterwards. Simulated only.

**The question.** A [robot that tidies a scanned flat](https://github.com/york1to/mmpga) by planning alone reads every position exactly from the
simulator. A real one gets positions from a camera. How large may the error be?

**What is known already** ([`plain.csv`](plain.csv)): without errors, 87 of 124 things are picked at the first try: 34 with the jaws, 45 as cloth,
8 with the suction cup. In that model cloth is rigid and is fixed to the hand once it is held, and a cup is a fixed joint with a limit on
its force. So only the jaws test real gripping.

**The test** ([`position_error.py`](position_error.py)): the same 87 things. The hand goes to a place that is off by 5, 10, 20 or 30 mm in a random direction
in space, two directions for each thing. Then once without error but with more slippery pads: friction 0.5 and 0.3 instead of 1.0.

**Forecast**, share picked at the first try and still held two seconds later, with a 90 % range:

| | Jaws | Cloth | Cup |
|---|---|---|---|
| 5 mm off | 88 % (75 to 97) | 97 % (90 to 100) | 85 % (60 to 100) |
| 10 mm off | 65 % (45 to 82) | 92 % (80 to 99) | 65 % (35 to 90) |
| 20 mm off | 30 % (12 to 50) | 75 % (55 to 92) | 35 % (10 to 65) |
| 30 mm off | 15 % (3 to 30) | 55 % (30 to 80) | 20 % (0 to 45) |
| Pads at 0.5 | 85 % (60 to 97) | no change | no change |
| Pads at 0.3 | 35 % (10 to 65) | no change | no change |

With half the time step I expect every share to move by less than 5 points.

**What it decides.** If the jaws still manage 80 % at 10 mm, planning on a camera's positions is good enough to try at rung 4 as it is. If
not, the plan needs a second look from close up, or touch, before the jaws close.
