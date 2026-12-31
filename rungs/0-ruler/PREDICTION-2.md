# Rung 0, round 2: what should come out

**Written and committed on 31 December 2026, before either engine has run on these cases.** Everything here is computed.
Nothing is measured in the real world. [Round 1](RESULT-1.md) didn't pass, so this is a new round with new cases.

The pass mark is unchanged: both engines agree with every exact answer within **1 %**, and halving the time step moves no
answer by more than **0.1 %**.

## What changed since round 1

- **MuJoCo's bounce** uses the right formula for its spring and damper: they can push, not pull.
- **The contact lasts 1 ms instead of 2**, and the ball moves in steps of 0.5 µs, then 0.25 µs. Everything else in MuJoCo keeps
  its 0.1 ms and 0.05 ms, and our engine its 1 ms and 0.5 ms.
- Both settings were chosen on round 1's cases and one other practice ball (0.6 m, bounciness 0.65). Round 1's cases now
  pass, which proves little, because that is where the fault was found.

## The cases and their exact answers

| Answer | Exact | MuJoCo should be off by |
|---|---|---|
| pendulum 45°: period, s | 1.185609 |  |
| pendulum 120°: period, s | 1.565136 |  |
| pendulum 160°: period, s | 2.288635 |  |
| pendulum 120°: speed at the bottom, rad/s | 9.545994 |  |
| pendulum with drag from 75°: turning point 1, ° | 67.982594 |  |
| pendulum with drag from 75°: turning point 2, ° | 61.324022 |  |
| pendulum with drag from 75°: turning point 3, ° | 54.953140 |  |
| flat slide: distance, m | 0.593087 |  |
| flat slide: time, s | 0.741359 |  |
| 25° slope: time for 0.7 m, s | 1.163557 |  |
| 25° slope: speed after 0.7 m, m/s | 1.203208 |  |
| bounce 1: moment it lands, s | 0.403855 | +0.000% |
| bounce 1: height afterwards, m | 0.288000 | -0.093% |
| bounce 2: moment it lands, s | 0.888481 | +0.087% |
| bounce 2: height afterwards, m | 0.103680 | -0.249% |
| bounce 3: moment it lands, s | 1.179257 | +0.119% |
| bounce 3: height afterwards, m | 0.037325 | -0.507% |

- **The pendulum:** an 80 g rod of 40 cm with a 350 g ball at 33 cm. "Drag" is 0.06 N·m.
- **Flat slide:** 1.6 m/s, friction 0.22. **Slope:** from rest at 25° with friction 0.35.
- **Bounce:** a ball falls 0.8 m and leaves the floor with 0.6 of the speed it arrived with.

**MuJoCo should be wrong by a known amount.** Its contact takes 1 ms, while the exact answer takes none. The last column says
what that costs, from a formula in [`exact.py`](exact.py). We expect to find these six numbers within 0.05 percentage points.

## What we expect, and how sure we are

| Expectation | Chance we give it |
|---|---|
| Our engine passes on all 17 answers | 98 % |
| MuJoCo passes on the seven pendulum answers | 97 % |
| MuJoCo passes on the four slide answers | 95 % |
| MuJoCo passes on the six bounce answers | 93 % |
| Both engines pass everything | 88 % |
| MuJoCo's six bounce errors are within 0.05 points of the last column | 88 % |

**The extra case, outside the pass mark:** a block on a 15° slope with friction 0.35 for 10 s. The creep should grow with the
pull along the slope, so 4.47 mm × sin 15° ÷ sin 10° = 6.7 mm in MuJoCo as it comes. We expect 6.3 to 7.0 mm (80 %), less
than 0.2 mm with no-slip, and exactly 0 in ours.
