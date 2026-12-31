# Rung 0, the ruler: what should come out

**Written and committed on 31 December 2026, before either engine has run on these cases.** Everything here is computed.
Nothing is measured in the real world.

## The question

Is our own arithmetic right?

## The pass mark, from [the plan](../../PLAN.md#the-ladder)

1. Two independent engines agree with every exact answer below within **1 %**.
2. Halving the time step moves no answer by more than **0.1 %**.

If one answer of one engine misses, the rung hasn't passed. Then we write down why, change that, and commit new cases.

## The cases and their exact answers

The formulas are in [`exact.py`](exact.py), which prints this table. The period was checked a second way, by adding up the
integral in 200,000 slices; all three agree to twelve digits.

| Answer | Exact |
|---|---|
| pendulum 10°: period, s | 0.992884 |
| pendulum 90°: period, s | 1.169711 |
| pendulum 170°: period, s | 2.417395 |
| pendulum 90°: speed at the bottom, rad/s | 8.966514 |
| pendulum with drag from 60°: turning point 1, ° | 55.161497 |
| pendulum with drag from 60°: turning point 2, ° | 50.459282 |
| pendulum with drag from 60°: turning point 3, ° | 45.873875 |
| flat slide: distance, m | 0.169895 |
| flat slide: time, s | 0.339789 |
| 30° slope: time for 1 m, s | 0.848025 |
| 30° slope: speed after 1 m, m/s | 2.358420 |
| bounce 1: moment it lands, s | 0.319275 |
| bounce 1: height afterwards, m | 0.245000 |
| bounce 2: moment it lands, s | 0.766261 |
| bounce 2: height afterwards, m | 0.120050 |
| bounce 3: moment it lands, s | 1.079151 |
| bounce 3: height afterwards, m | 0.058824 |

- **The pendulum** is the one planned for rung 2: a 50 g rod of 30 cm with a 200 g ball at 25 cm. "Drag" is 0.02 N·m of dry
  friction in the hinge.
- **Flat slide:** a block starts at 1 m/s with friction 0.30. **Slope:** it starts from rest at 30° with friction 0.25.
- **Bounce:** a ball falls 0.5 m and leaves the floor with 0.7 of the speed it arrived with.

## The two engines

| | Ours | MuJoCo 4.2.0 |
|---|---|---|
| Idea of contact | Hard: it works out the moment of an impact or a stop, and changes the motion there | Soft: things sink in slightly and are pushed out |
| Time step, then halved | 1 ms, 0.5 ms | 0.1 ms, 0.05 ms |
| Method | Fourth-order Runge-Kutta | The same |
| Bounciness | Given as a number | Has none. We give it a stiff spring with a damper: a contact of 2 ms, and damping ratio −ln e ÷ √(π² + ln² e). Derived, not fitted |
| Friction | Given as a number | Given as a number, elliptic friction cone |

These settings are fixed now. Changing one after a miss counts as a new round.

## What we expect, and how sure we are

| Expectation | Chance we give it |
|---|---|
| Our engine passes on all 17 answers | 90 % |
| MuJoCo passes on the seven pendulum answers | 95 % |
| MuJoCo passes on the four slide answers | 75 % |
| MuJoCo passes on the six bounce answers | 60 % |
| Both engines pass everything the first time | 45 % |

**One extra case, outside the pass mark.** A block on a 10° slope with friction 0.30 must stay where it is for 10 s. MuJoCo's
manual says its soft contact lets such a block creep. We expect 5 to 30 mm with the settings it comes with, and less than
0.1 mm with its no-slip option switched on. Ours should show exactly 0.
