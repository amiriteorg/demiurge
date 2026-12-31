# Rung 0, round 3: what should come out

**Written and committed on 31 December 2026, before either engine has run on these cases.** Everything here is computed.
Nothing is measured in the real world. [Round 1](RESULT-1.md) missed five answers and [round 2](RESULT-2.md) one.

The pass mark is unchanged: both engines agree with every exact answer within **1 %**, and halving the time step moves no
answer by more than **0.1 %**.

## What changed since round 2

Only in MuJoCo. Our engine stays as it is.

| | Round 2 | Now | Why |
|---|---|---|---|
| Friction damping on the slope | 1000 per second | 300 | A fast block hops less |
| Friction damping on the flat | 1000 per second | the same | With less, it stops too late |
| Step on the slope | 0.1 ms, then half | 2 µs, then half | Smaller hops |
| Solver tolerance | As it comes | 0 | It stopped early at 1 µs |

The settings were chosen on both old rounds and a few other practice slopes. The cases of rounds 1 and 2 now pass, which
proves little.

**The limit we set beforehand:** with friction 0.5 at 2.5 m/s MuJoCo's block still hops by a millimetre and more. This round
stays at 0.22 and 2.2 m/s, so a pass says nothing about faster or rougher sliding.

## The cases and their exact answers

| Answer | Exact | MuJoCo should be off by |
|---|---|---|
| pendulum 30°: period, s | 1.079230 |  |
| pendulum 100°: period, s | 1.307104 |  |
| pendulum 150°: period, s | 1.869282 |  |
| pendulum 100°: speed at the bottom, rad/s | 9.074970 |  |
| pendulum with drag from 80°: turning point 1, ° | 72.713662 |  |
| pendulum with drag from 80°: turning point 2, ° | 65.845441 |  |
| pendulum with drag from 80°: turning point 3, ° | 59.308770 |  |
| flat slide: distance, m | 0.331295 |  |
| flat slide: time, s | 0.509684 |  |
| 28° slope: time for 0.9 m, s | 0.816506 |  |
| 28° slope: speed after 0.9 m, m/s | 2.204516 |  |
| bounce 1: moment it lands, s | 0.285569 | +0.000% |
| bounce 1: height afterwards, m | 0.225000 | -0.057% |
| bounce 2: moment it lands, s | 0.713922 | +0.123% |
| bounce 2: height afterwards, m | 0.126562 | -0.134% |
| bounce 3: moment it lands, s | 1.035186 | +0.161% |
| bounce 3: height afterwards, m | 0.071191 | -0.235% |

- **The pendulum:** a 120 g rod of 35 cm with a 150 g ball at 30 cm. "Drag" is 0.03 N·m.
- **Flat slide:** 1.3 m/s, friction 0.26. **Slope:** from rest at 28° with friction 0.22.
- **Bounce:** a ball falls 0.4 m and leaves the floor with 0.75 of the speed it arrived with.

The last column is what MuJoCo's contact of 1 ms costs, as in round 2.

## What we expect, and how sure we are

| Expectation | Chance we give it |
|---|---|
| Our engine passes on all 17 answers | 99 % |
| MuJoCo passes on the seven pendulum answers | 98 % |
| MuJoCo passes on the four slide answers | 92 % |
| MuJoCo passes on the six bounce answers | 97 % |
| Both engines pass everything | 88 % |
| MuJoCo's six bounce errors are within 0.02 points of the last column | 90 % |

**The extra case, outside the pass mark:** a block on a 12° slope with friction 0.25 for 10 s. From the two creeps so far,
4.47 mm at 10° and 6.91 mm at 15°, we expect 5.3 to 5.7 mm in MuJoCo as it comes (85 %), less than 0.1 mm with no-slip, and
exactly 0 in ours.

**If this round misses too,** the plan's rule applies: three rounds without closing the gap means that we rethink the approach
and leave the pass mark alone.
