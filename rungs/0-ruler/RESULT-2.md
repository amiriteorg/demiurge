# Rung 0, round 2: what came out

**31 December 2026. Computed, nothing measured. The rung hasn't passed: 1 of MuJoCo's 17 answers misses.** Our own engine
passes all 17 again. The [prediction](PREDICTION-2.md) was committed before either engine ran, and hasn't been changed since.

## Our odds against what happened

| Expectation | Chance we gave | Came true |
|---|---|---|
| Our engine passes on all 17 answers | 98 % | yes |
| MuJoCo passes on the seven pendulum answers | 97 % | yes |
| MuJoCo passes on the four slide answers | 95 % | **no** |
| MuJoCo passes on the six bounce answers | 93 % | yes |
| Both engines pass everything | 88 % | **no** |
| MuJoCo's six bounce errors are within 0.05 points of what we said | 88 % | yes, within 0.004 |
| The block creeps 6.3 to 7.0 mm in MuJoCo as it comes | 80 % | yes, 6.9 mm |
| It creeps less than 0.2 mm with no-slip, and not at all in ours | | yes |

The bounce that failed in round 1 is now understood: we can say how far off MuJoCo will be before it runs.

## What missed

The speed at the end of the slope. It was 0.33 % off, which is allowed, but halving the step moved it by 0.63 % and the limit
is 0.1 %.

**The block doesn't slide in MuJoCo, it hops.** It leaves the slope by up to 0.1 mm and lands again, many times a second. Its
speed at any one moment is up to 6 mm/s off. The average is right: the time over the same 0.7 m is off by 0.001 %.

Practice runs on other slopes, after the miss, showed why. MuJoCo ties the push of the floor to the slip, so a fast block is
pushed up until it leaves the floor.

| What we changed, on a 30° slope with friction 0.25 | Jitter of the speed | Greatest hop |
|---|---|---|
| Nothing | 5.1 mm/s | 165 µm |
| Block that can't turn | 7.1 mm/s | 295 µm |
| A third of the friction damping | 1.1 mm/s | 13 µm |
| A tenth | 0.4 mm/s | 2 µm |
| A hundredth of the step | 0.2 mm/s | 0.5 µm |

Those runs showed three more things that would have caught us later:

- **Weak friction damping makes a block stop too late**, by 1.3 to 3 %. So sliding fast and stopping need different settings.
- **MuJoCo's solver stops early at steps of 1 µs** with the tolerance it comes with. The friction was then too weak, and one
  time came out 1.9 % short. With the tolerance at zero the error is 0.015 %.
- With friction 0.5 at 2.5 m/s the block hops 1.4 mm or more with every setting we tried but the weakest friction, where it
  still hops 0.3 mm. We don't trust MuJoCo with stiff contacts there.

## The tables

Printed by `check.py 2` as it was in the commit of the prediction.

### Ours, 1 ms and 0.5 ms

| Answer | Exact | Engine | Off by | Half the step moves it | |
|---|---|---|---|---|---|
| pendulum 45°: period, s | 1.185609 | 1.185609 | +0.0000% | -0.0000% | pass |
| pendulum 120°: period, s | 1.565136 | 1.565136 | +0.0000% | -0.0000% | pass |
| pendulum 160°: period, s | 2.288635 | 2.288635 | +0.0000% | -0.0000% | pass |
| pendulum 120°: speed at the bottom, rad/s | 9.545994 | 9.545982 | -0.0001% | +0.0001% | pass |
| pendulum with drag from 75°: turning point 1, ° | 67.982594 | 67.982594 | +0.0000% | -0.0000% | pass |
| pendulum with drag from 75°: turning point 2, ° | 61.324022 | 61.324022 | +0.0000% | -0.0000% | pass |
| pendulum with drag from 75°: turning point 3, ° | 54.953140 | 54.953140 | +0.0000% | -0.0000% | pass |
| flat slide: distance, m | 0.593087 | 0.593087 | +0.0000% | -0.0000% | pass |
| flat slide: time, s | 0.741359 | 0.741359 | +0.0000% | -0.0000% | pass |
| 25° slope: time for 0.7 m, s | 1.163557 | 1.163556 | -0.0000% | +0.0000% | pass |
| 25° slope: speed after 0.7 m, m/s | 1.203208 | 1.203207 | -0.0000% | +0.0000% | pass |
| bounce 1: moment it lands, s | 0.403855 | 0.403855 | +0.0000% | +0.0000% | pass |
| bounce 1: height afterwards, m | 0.288000 | 0.288000 | -0.0002% | +0.0001% | pass |
| bounce 2: moment it lands, s | 0.888481 | 0.888481 | -0.0000% | -0.0000% | pass |
| bounce 2: height afterwards, m | 0.103680 | 0.103679 | -0.0007% | +0.0007% | pass |
| bounce 3: moment it lands, s | 1.179257 | 1.179257 | -0.0000% | -0.0000% | pass |
| bounce 3: height afterwards, m | 0.037325 | 0.037325 | -0.0007% | -0.0000% | pass |

17 of 17 pass.

### MuJoCo, 0.1 ms and 0.05 ms, the ball 0.5 µs and 0.25 µs

| Answer | Exact | Engine | Off by | Half the step moves it | |
|---|---|---|---|---|---|
| pendulum 45°: period, s | 1.185609 | 1.185609 | +0.0000% | +0.0000% | pass |
| pendulum 120°: period, s | 1.565136 | 1.565136 | -0.0000% | +0.0000% | pass |
| pendulum 160°: period, s | 2.288635 | 2.288635 | +0.0000% | +0.0000% | pass |
| pendulum 120°: speed at the bottom, rad/s | 9.545994 | 9.545994 | -0.0000% | +0.0000% | pass |
| pendulum with drag from 75°: turning point 1, ° | 67.982594 | 67.989890 | +0.0107% | +0.0000% | pass |
| pendulum with drag from 75°: turning point 2, ° | 61.324022 | 61.338273 | +0.0232% | +0.0000% | pass |
| pendulum with drag from 75°: turning point 3, ° | 54.953140 | 54.974121 | +0.0382% | +0.0000% | pass |
| flat slide: distance, m | 0.593087 | 0.593087 | -0.0000% | -0.0000% | pass |
| flat slide: time, s | 0.741359 | 0.740800 | -0.0753% | -0.0067% | pass |
| 25° slope: time for 0.7 m, s | 1.163557 | 1.163565 | +0.0007% | -0.0011% | pass |
| 25° slope: speed after 0.7 m, m/s | 1.203208 | 1.207207 | +0.3324% | -0.6272% | **miss** |
| bounce 1: moment it lands, s | 0.403855 | 0.403855 | +0.0000% | -0.0000% | pass |
| bounce 1: height afterwards, m | 0.288000 | 0.287772 | -0.0791% | -0.0097% | pass |
| bounce 2: moment it lands, s | 0.888481 | 0.889287 | +0.0907% | -0.0026% | pass |
| bounce 2: height afterwards, m | 0.103680 | 0.103445 | -0.2263% | -0.0263% | pass |
| bounce 3: moment it lands, s | 1.179257 | 1.180731 | +0.1250% | -0.0052% | pass |
| bounce 3: height afterwards, m | 0.037325 | 0.037151 | -0.4653% | -0.0438% | pass |

16 of 17 pass.

### MuJoCo's bounces against what a 1 ms contact should give

| Answer | Should be off by | Is off by |
|---|---|---|
| bounce 1: moment it lands, s | +0.000% | -0.000% |
| bounce 1: height afterwards, m | -0.093% | -0.089% |
| bounce 2: moment it lands, s | +0.087% | +0.088% |
| bounce 2: height afterwards, m | -0.249% | -0.253% |
| bounce 3: moment it lands, s | +0.119% | +0.120% |
| bounce 3: height afterwards, m | -0.507% | -0.509% |

### Extra: a block that must stay put for 10 s on a 15° slope

- Ours: 0.000 mm
- MuJoCo, as it comes: 6.912 mm
- MuJoCo, as it comes, with the no-slip option: 0.071 mm
- MuJoCo, our stiff contact: 0.001 mm

