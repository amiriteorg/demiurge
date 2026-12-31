# Rung 0, round 3: what came out

**31 December 2026. Computed, nothing measured. The rung has passed.** Both engines agree with all 17 exact answers. The
[prediction](PREDICTION-3.md) was committed before either engine ran, and hasn't been changed since.

| | Pass mark | Ours | MuJoCo |
|---|---|---|---|
| Furthest from an exact answer | 1 % | 0.0015 % | 0.24 % |
| Most that half the step moves an answer | 0.1 % | 0.0015 % | 0.017 % |

## Our odds against what happened

| Expectation | Chance we gave | Came true |
|---|---|---|
| Our engine passes on all 17 answers | 99 % | yes |
| MuJoCo passes on the seven pendulum answers | 98 % | yes |
| MuJoCo passes on the four slide answers | 92 % | yes |
| MuJoCo passes on the six bounce answers | 97 % | yes |
| Both engines pass everything | 88 % | yes |
| MuJoCo's six bounce errors are within 0.02 points of what we said | 90 % | yes, within 0.017 |
| The block creeps 5.3 to 5.7 mm in MuJoCo as it comes | 85 % | **no**, 5.72 mm |
| It creeps less than 0.1 mm with no-slip, and not at all in ours | | yes |

## What the three rounds taught us

1. **Give an impact to our own engine.** It is exact there. MuJoCo needs a tuned spring, steps of half a microsecond, and is
   still off by an amount we can calculate.
2. **Don't trust the speed of a sliding thing in MuJoCo at one moment.** Trust times and distances. With friction × speed
   above about 1 m/s and stiff contacts, trust neither.
3. **Something at rest creeps in MuJoCo as it comes**, about half a millimetre a second on a gentle slope. That matters for
   anything a gripper holds. Its no-slip option cures most of it.
4. **At very short steps set MuJoCo's solver tolerance to zero.**
5. **Practise away from the case you'll be judged on.** The worst faults showed up only in practice runs on other slopes.

## What this doesn't show

That either engine is right about the world. The formulas leave out air, bending, dirt, and friction that changes with speed.
Rung 1 is the first measurement.

## The tables

Printed by `check.py 3` as it was in the commit of the prediction.

### Ours, 1 ms and 0.5 ms

| Answer | Exact | Engine | Off by | Half the step moves it | |
|---|---|---|---|---|---|
| pendulum 30°: period, s | 1.079230 | 1.079230 | +0.0000% | -0.0000% | pass |
| pendulum 100°: period, s | 1.307104 | 1.307104 | +0.0000% | -0.0000% | pass |
| pendulum 150°: period, s | 1.869282 | 1.869282 | +0.0000% | -0.0000% | pass |
| pendulum 100°: speed at the bottom, rad/s | 9.074970 | 9.074962 | -0.0001% | -0.0000% | pass |
| pendulum with drag from 80°: turning point 1, ° | 72.713662 | 72.713662 | +0.0000% | -0.0000% | pass |
| pendulum with drag from 80°: turning point 2, ° | 65.845441 | 65.845441 | +0.0000% | -0.0000% | pass |
| pendulum with drag from 80°: turning point 3, ° | 59.308770 | 59.308770 | +0.0000% | -0.0000% | pass |
| flat slide: distance, m | 0.331295 | 0.331295 | +0.0000% | -0.0000% | pass |
| flat slide: time, s | 0.509684 | 0.509684 | +0.0000% | -0.0000% | pass |
| 28° slope: time for 0.9 m, s | 0.816506 | 0.816506 | -0.0000% | +0.0000% | pass |
| 28° slope: speed after 0.9 m, m/s | 2.204516 | 2.204515 | -0.0000% | +0.0000% | pass |
| bounce 1: moment it lands, s | 0.285569 | 0.285569 | +0.0000% | +0.0000% | pass |
| bounce 1: height afterwards, m | 0.225000 | 0.225000 | -0.0001% | +0.0000% | pass |
| bounce 2: moment it lands, s | 0.713922 | 0.713922 | -0.0000% | -0.0000% | pass |
| bounce 2: height afterwards, m | 0.126562 | 0.126562 | -0.0005% | +0.0005% | pass |
| bounce 3: moment it lands, s | 1.035186 | 1.035186 | -0.0000% | -0.0000% | pass |
| bounce 3: height afterwards, m | 0.071191 | 0.071190 | -0.0015% | +0.0015% | pass |

17 of 17 pass.

### MuJoCo, 0.1 ms and half (slope 2 µs, ball 0.5 µs, and half)

| Answer | Exact | Engine | Off by | Half the step moves it | |
|---|---|---|---|---|---|
| pendulum 30°: period, s | 1.079230 | 1.079230 | +0.0000% | -0.0000% | pass |
| pendulum 100°: period, s | 1.307104 | 1.307104 | -0.0000% | +0.0000% | pass |
| pendulum 150°: period, s | 1.869282 | 1.869282 | +0.0000% | +0.0000% | pass |
| pendulum 100°: speed at the bottom, rad/s | 9.074970 | 9.074969 | -0.0000% | +0.0000% | pass |
| pendulum with drag from 80°: turning point 1, ° | 72.713662 | 72.722060 | +0.0116% | -0.0000% | pass |
| pendulum with drag from 80°: turning point 2, ° | 65.845441 | 65.861795 | +0.0248% | +0.0000% | pass |
| pendulum with drag from 80°: turning point 3, ° | 59.308770 | 59.332793 | +0.0405% | +0.0000% | pass |
| flat slide: distance, m | 0.331295 | 0.331295 | +0.0001% | -0.0001% | pass |
| flat slide: time, s | 0.509684 | 0.509500 | -0.0361% | -0.0098% | pass |
| 28° slope: time for 0.9 m, s | 0.816506 | 0.816484 | -0.0027% | -0.0008% | pass |
| 28° slope: speed after 0.9 m, m/s | 2.204516 | 2.204540 | +0.0011% | -0.0023% | pass |
| bounce 1: moment it lands, s | 0.285569 | 0.285569 | +0.0000% | -0.0000% | pass |
| bounce 1: height afterwards, m | 0.225000 | 0.224860 | -0.0624% | -0.0051% | pass |
| bounce 2: moment it lands, s | 0.713922 | 0.714788 | +0.1213% | -0.0015% | pass |
| bounce 2: height afterwards, m | 0.126562 | 0.126385 | -0.1404% | -0.0102% | pass |
| bounce 3: moment it lands, s | 1.035186 | 1.036826 | +0.1584% | -0.0026% | pass |
| bounce 3: height afterwards, m | 0.071191 | 0.071025 | -0.2332% | -0.0167% | pass |

17 of 17 pass.

### MuJoCo's bounces against what a 1 ms contact should give

| Answer | Should be off by | Is off by |
|---|---|---|
| bounce 1: moment it lands, s | +0.000% | +0.000% |
| bounce 1: height afterwards, m | -0.057% | -0.067% |
| bounce 2: moment it lands, s | +0.123% | +0.120% |
| bounce 2: height afterwards, m | -0.134% | -0.151% |
| bounce 3: moment it lands, s | +0.161% | +0.156% |
| bounce 3: height afterwards, m | -0.235% | -0.250% |

### Extra: a block that must stay put for 10 s on a 12° slope

- Ours: 0.000 mm
- MuJoCo, as it comes: 5.716 mm
- MuJoCo, as it comes, with the no-slip option: 0.057 mm
- MuJoCo, our stiff contact: 0.001 mm

