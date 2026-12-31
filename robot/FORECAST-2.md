# Forecast for the second round

Written on 31 December 2026, before any test ran on the changed design. Not edited afterwards. The first round's [forecast](FORECAST.md) and the
[marks](REQUIREMENTS.md) stay as they are. No mark moved.

## What changes in the design

- **Form.** The owner's [brand](../brand/README.md) replaces the first form. Seen from the front the robot is the mark: two pillars and a beam make a doorway, a second beam hangs free
  above. The arms fold back along the outsides of the pillars. So the shoulders stand further out and forward, the links are 32 and 43 cm long instead of 40 and 35, and the lifts end
  5 cm lower. Folded it is 53.2 cm wide and sweeps 73.5 cm (before: 52 and 70), measured on the drawing.
- **Suction.** Two soft cups of 12 mm in one finger of the right hand, one looking ahead from the tip, one looking down from its edge. The same idea as York's small ports. That finger is
  14 mm thick up to its tip, the others are 9.
- **A second emergency stop,** on the front of the left pillar, 1.28 m high.
- **Lighter and cheaper:** no steel plate, small servos with a 2 to 1 gear turn the wheels, and a weaker motor (RS02) in the shoulders.
- It now weighs 55.5 kg. Before: 59.6.

## Known when this was written

- With a port in the tip of both hands of the first design, a trial reached 106 of 124 things. That trial had no second cup and no thicker finger.
- In the first design, turning the wheels from standing took 2.5 to 2.9 N·m on average, and all of the 6 N·m that its motor had. In the simulator a wheel touches the floor along a line,
  which makes twisting harder than it should be. A bare servo with 2.9 N·m wouldn't do, so it got the gear.
- By hand, from the middle of its mass: two wheels lift at 112 N. The same sum said 116 for the first design, and 114 came out.
- An arm unfolds without touching anything if shoulder and elbow turn together. It then sweeps out to 59 cm from the robot's middle.

## What I expect of ours

"90 %" is a range that should hold nine times in ten.

| | Test | Before | Forecast | 90 % | Passes |
|---|---|---|---|---|---|
| 4, 12 | All places, two hands | all | all | | 80 % |
| 5 | 3 kg at 60 cm, hardest motor | 33 % | 33 % | 31 to 36 | 99 % |
| 6 | 10 kg in two hands | 62 % | 63 % | 58 to 66 | 98 % |
| 8 | Arm holds a pull of (mark 60 N) | 81 N | 74 N | 48 to 90 | 78 % |
| 8 | Two wheels lift at (mark 90 N) | 114 N | 110 N | 103 to 114 | 98 % |
| 8 | The hinged door | opens | opens | | 75 % |
| 9 | Lightest wheel while braking | 41 N | 33 N | 25 to 40 | 96 % |
| 10 | Leans on the sill | 3.1° | 3.3° | 2.8 to 4.2 | 93 % |
| 11 | Power cut, fastest part | 1.6 cm/s | 1.6 | 1.2 to 3 | 95 % |
| 17 | Picks | 3 of 3 | 3 of 3 | | 75 % |
| 18 | Things within reach, ports in one hand (mark 110) | 94 | 101 | 93 to 107 | 2 % |

**One more check, ours only: steering from standing.** It has no number in the requirements, because the first design had motors to spare. It passes if every wheel points where it should
within 1.0 s (5 degrees of error allowed) and the mean torque at the servo stays below what its maker allows all day, 0.98 N·m. I expect 0.6 s (0.4 to 1.3) and 0.75 N·m (0.5 to 1.15).
Passes: 70 %.

## One change in a test, for both robots

The lift ends lower, so in test 4 the hand may now point up by 20 or 30 degrees. Test 17 has allowed that since the first round. The marks don't mention the hand's tilt there.

## Rules for choosing

- **One hand is enough** if ports in both hands bring at most 2 more things. That is about the difference between two sets of random tries.
- **It is the right hand,** unless the left one brings more than 2 more.
- If the shoulder motor or the steering servo fails its test, the stronger one comes back, and the failure stays in [RESULTS.md](RESULTS.md).

York's robot doesn't change, so I expect the same numbers as before.
