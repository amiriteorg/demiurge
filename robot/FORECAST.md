# Forecast: how the new design and York's robot will do in the tests

Written on 31 December 2026, before any of these tests ran on either robot. Not edited afterwards. Everything is simulated or computed.

**Known when this was written.** The new design loads in MuJoCo, weighs 56.9 kg and folds without touching itself. A hand calculation says where its weight
sits. York's robot has printed its own check (121 kg, an arm of 8.6 kg, 14 times 0.27 m to stop, falls over when both loaded arms are thrown out).
The [requirements](REQUIREMENTS.md) were fixed before the design.

"90 %" is a range that should hold nine times in ten. A percentage alone is the chance that the pass mark is met.

## How the tests are run

- MuJoCo 4.2.0, step 2 ms, then the same with 1 ms. Both robots stand on the same floor, get the same loads at the middle of the grip, and the same gentle
  speeds. York's robot moves with its own controller, taken from its repository at test time.
- **Reach (4a to 4f, 12):** the best of all joint positions, checked for contact with the furniture and with the robot itself. "Pointing down" is 60 to 90 degrees below
  level. The robot may stand further to the left or right. Its front stays at the distance that the requirement names, or 2 cm from the worktop.
- **Torque (5, 6):** the robot holds still, and each motor's torque is divided by what the maker allows without a time limit while standing still. The posture is the best one the arm has.
- **Door (8):** a pull at the hand, forward and level, 1.0 m high, 60 cm in front of the shoulder, rising slowly until a pair of wheels lifts. Then a real hinged door with a handle and a closer
  that needs 60 N, pulled open by 30 degrees by driving back.
- **Power cut (11):** all motors go limp. Friction stays: no-load current times torque constant, from the makers' manuals. The brake at our lift closes after 30 ms, the worm and the screw
  hold. York's motors get a second try with perfectly shorted windings, which brakes them as well as physics allows.
- **Flat (18):** all 124 things stay where the scan has them. The robot may stand wherever it can drive to from the start without touching anything. The hand may come from
  any side that its thing leaves free. Our own simple check, the same for both. York's hand may also use its suction cup.

## Our design

| | Test | Forecast | 90 % | Passes |
|---|---|---|---|---|
| 4a | Floor, 10 and 40 cm | Both | | 93 % |
| 4b | Worktop | Reached | | 93 % |
| 4c | Shelf at 1.80 m | Reached, with the hand tilted up a little | | 70 % |
| 4d | Dishwasher | Near one yes, far one barely | | 75 % |
| 4e | Washing machine | Reached | | 70 % |
| 4f | Basket | Reached | | 80 % |
| 5 | 3 kg at 60 cm, hardest motor | 28 % of its rating (the lift) | 18 to 45 % | 97 % |
| 6 | 10 kg in two hands | 55 % (the lift) | 42 to 75 % | 93 % |
| 7 | The hand sinks | 2.5 mm | 1.2 to 6 | 97 % |
| 8 | Tips at | 106 N | 97 to 114 | 93 % |
| 8 | The hinged door | Opens | | 75 % |
| 9 | Braking, loaded | No wheel lifts | | 90 % |
| 10 | Threshold, leans | 2.8 degrees | 1.9 to 5 | 85 % |
| 11 | Power cut, fastest part | 5 cm/s | 2 to 11 | 82 % |
| 12 | Two hands | Both | | 95 % |
| 17 | Picks | 3 of 3 | | 65 % |
| 18 | Things within reach, of 124 | 80 | 58 to 98 | |

## York's robot

| | Test | Forecast | 90 % | Passes |
|---|---|---|---|---|
| 4a to 4f | Reach | Five or six of six | 4 to 6 | |
| 5 | 3 kg at 60 cm, hardest motor | 165 % (the wrist) | 125 to 220 % | 3 % |
| 6 | 10 kg in two hands | 95 % | 60 to 150 % | 55 % |
| 8 | Tips at | 170 N | 145 to 195 | 98 % |
| 8 | The hinged door | Opens | | 80 % |
| 9 | Braking, loaded | No wheel lifts | | 95 % |
| 10 | Threshold, leans | 2.5 degrees | 1.6 to 5 | 75 % |
| 11 | Power cut, fastest part | 2.5 m/s, and 1 m/s with shorted windings | 1.2 to 4.5, and 0.4 to 2 | 1 % |
| 12 | Two hands | Both | | 85 % |
| 17 | Picks | 3 of 3 | | 75 % |
| 18 | Things within reach, of 124 | 104 | 85 to 119 | |

**18, ours at least as many as York's: 8 %.** His robot was designed for this very flat, is narrower and has a longer arm. I expect ours to lose here.

With half the time step I expect torques and tipping forces to move by less than 1 %, speeds in the power cut by less than 10 %, and no pass or fail to change.
