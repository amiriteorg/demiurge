# Rung 0, round 1: what came out

**31 December 2026. Computed, nothing measured. The rung hasn't passed: 5 of MuJoCo's 17 answers miss.** Our own engine passes
all 17. The [prediction](PREDICTION.md) was committed before either engine ran, and hasn't been changed since.

## Our odds against what happened

| Expectation | Chance we gave | Came true |
|---|---|---|
| Our engine passes on all 17 answers | 90 % | yes |
| MuJoCo passes on the seven pendulum answers | 95 % | yes |
| MuJoCo passes on the four slide answers | 75 % | yes |
| MuJoCo passes on the six bounce answers | 60 % | **no** |
| Both engines pass everything the first time | 45 % | **no** |
| The block creeps 5 to 30 mm in MuJoCo as it comes | | **no**, 4.5 mm |
| It creeps less than 0.1 mm with no-slip, and not at all in ours | | yes |

## Why the bounces missed

**Our formula was wrong, not MuJoCo.** MuJoCo has no bounciness, so we worked out a spring and a damper for it. That formula
lets the floor pull the ball back at the end of the contact. A floor can only push, so the ball leaves earlier and keeps more
speed. The right formula has been known since [2007](https://arxiv.org/abs/cond-mat/0701278) (Schwager and Pöschel).

With our setting the right formula gives a bounciness of 0.718 instead of 0.7. The heights are then 5.3 %, 10.8 % and 16.7 %
too high. MuJoCo said 5.7 %, 10.6 % and 16.8 %.

The steps were too long as well: halving them still moved the bounce answers by 0.2 to 1.4 %.

## What this taught us

- A second engine did its job: it caught a mistake of ours that looked right on paper.
- A block at rest creeps in MuJoCo as it comes, about half a millimetre a second. Anything we rest or hold there needs the no-slip
  option or stiffer contacts.

## The tables

Printed by `check.py` as it was in this commit.

### Ours, 1 ms and 0.5 ms

| Answer | Exact | Engine | Off by | Half the step moves it | |
|---|---|---|---|---|---|
| pendulum 10°: period, s | 0.992884 | 0.992884 | +0.0000% | -0.0000% | pass |
| pendulum 90°: period, s | 1.169711 | 1.169711 | +0.0000% | -0.0000% | pass |
| pendulum 170°: period, s | 2.417395 | 2.417395 | +0.0000% | -0.0000% | pass |
| pendulum 90°: speed at the bottom, rad/s | 8.966514 | 8.966481 | -0.0004% | +0.0004% | pass |
| pendulum with drag from 60°: turning point 1, ° | 55.161497 | 55.161497 | +0.0000% | -0.0000% | pass |
| pendulum with drag from 60°: turning point 2, ° | 50.459282 | 50.459282 | +0.0000% | -0.0000% | pass |
| pendulum with drag from 60°: turning point 3, ° | 45.873875 | 45.873875 | +0.0000% | -0.0000% | pass |
| flat slide: distance, m | 0.169895 | 0.169895 | -0.0000% | +0.0000% | pass |
| flat slide: time, s | 0.339789 | 0.339789 | -0.0000% | +0.0000% | pass |
| 30° slope: time for 1 m, s | 0.848025 | 0.848025 | -0.0000% | +0.0000% | pass |
| 30° slope: speed after 1 m, m/s | 2.358420 | 2.358420 | -0.0000% | +0.0000% | pass |
| bounce 1: moment it lands, s | 0.319275 | 0.319275 | +0.0000% | +0.0000% | pass |
| bounce 1: height afterwards, m | 0.245000 | 0.244999 | -0.0005% | +0.0005% | pass |
| bounce 2: moment it lands, s | 0.766261 | 0.766261 | -0.0000% | -0.0000% | pass |
| bounce 2: height afterwards, m | 0.120050 | 0.120049 | -0.0008% | +0.0008% | pass |
| bounce 3: moment it lands, s | 1.079151 | 1.079151 | -0.0000% | -0.0000% | pass |
| bounce 3: height afterwards, m | 0.058824 | 0.058823 | -0.0020% | +0.0020% | pass |

17 of 17 pass.

### MuJoCo, 0.1 ms and 0.05 ms

| Answer | Exact | Engine | Off by | Half the step moves it | |
|---|---|---|---|---|---|
| pendulum 10°: period, s | 0.992884 | 0.992884 | -0.0000% | +0.0000% | pass |
| pendulum 90°: period, s | 1.169711 | 1.169711 | -0.0000% | +0.0000% | pass |
| pendulum 170°: period, s | 2.417395 | 2.417395 | +0.0000% | -0.0000% | pass |
| pendulum 90°: speed at the bottom, rad/s | 8.966514 | 8.966514 | -0.0000% | -0.0000% | pass |
| pendulum with drag from 60°: turning point 1, ° | 55.161497 | 55.168855 | +0.0133% | -0.0000% | pass |
| pendulum with drag from 60°: turning point 2, ° | 50.459282 | 50.473800 | +0.0288% | +0.0000% | pass |
| pendulum with drag from 60°: turning point 3, ° | 45.873875 | 45.895410 | +0.0469% | +0.0000% | pass |
| flat slide: distance, m | 0.169895 | 0.169895 | +0.0005% | +0.0001% | pass |
| flat slide: time, s | 0.339789 | 0.340000 | +0.0620% | -0.0000% | pass |
| 30° slope: time for 1 m, s | 0.848025 | 0.848043 | +0.0021% | -0.0020% | pass |
| 30° slope: speed after 1 m, m/s | 2.358420 | 2.358339 | -0.0034% | -0.0287% | pass |
| bounce 1: moment it lands, s | 0.319275 | 0.319275 | -0.0000% | +0.0000% | pass |
| bounce 1: height afterwards, m | 0.245000 | 0.258925 | +5.6837% | +0.6983% | **miss** |
| bounce 2: moment it lands, s | 0.766261 | 0.780787 | +1.8957% | +0.2051% | **miss** |
| bounce 2: height afterwards, m | 0.120050 | 0.132721 | +10.5548% | +1.3845% | **miss** |
| bounce 3: moment it lands, s | 1.079151 | 1.111774 | +3.0230% | +0.3482% | **miss** |
| bounce 3: height afterwards, m | 0.058824 | 0.068729 | +16.8369% | +0.4931% | **miss** |

12 of 17 pass.

### Extra: a block that must stay put for 10 s on a 10° slope

- Ours: 0.000 mm
- MuJoCo, as it comes: 4.469 mm
- MuJoCo, as it comes, with the no-slip option: 0.046 mm
- MuJoCo, our stiff contact: 0.001 mm

