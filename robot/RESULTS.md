# What came out

31 December 2026, second round. **Everything here is simulated or computed. Nothing was built or measured.** MuJoCo 4.2.0, each test with a time step of 2 ms and again with 1 ms.
Marks: [REQUIREMENTS.md](REQUIREMENTS.md), written before the first round and never changed. Forecasts: [first](FORECAST.md), [second](FORECAST-2.md). Raw numbers:
[`results.json`](results.json), [`reach.csv`](reach.csv).

**Two marks still fail: the cost (15) and the reach in the flat (18).** Both are closer than before.

## Against the marks

| | Need | Mark | First round | **Now** | York's |
|---|---|---|---|---|---|
| 1 | Width | 55 cm | 52 | 53.2 | **41** |
| 2 | Turning circle | 80 cm | 71 | 73.5 | **61** |
| 3 | Height | 190 cm | 184 | 189.8 | **175** |
| 4 | Floor, worktop, 1.80 m shelf, dishwasher, washing machine, basket | all | all | all | all |
| 5 | 3 kg at 60 cm all day, hardest motor | 100 % | 33 % | **31 %** (lift) | **127 %, fails** (shoulder; elbow 125 %) |
| 6 | 10 kg in two hands, hardest motor | 100 % | 62 % | **60 %** (lift) | 89 % (shoulder) |
| 7 | Hand sinks under 3 kg (computed) | 10 mm | 2.9 | 3.4 mm | not computed |
| 8 | Arm holds a pull of | 60 N | 81 | 81 N | 88 N |
| 8 | Two wheels lift at | 90 N | 114 | 110 N | **175 N** |
| 8 | Pulls open a door that needs 60 N | 30° | yes | yes | yes |
| 9 | Brakes with 2 × 3 kg, lightest wheel | above 0 | 41 | 28 N | **159 N** |
| 10 | 13 mm sill, leans | 5° | 3.1 | 3.5° | **2.1°** |
| 11 | Power cut with 3 kg in the hand: fastest part | 10 cm/s | 1.6 | **1.4 cm/s, can stays** | **2.4 m/s, can falls. Fails** |
| 12 | Hands 10 cm apart; one 50 cm above the other | both | both | both | both |
| 13 | Heaviest module, whole robot | 20, 60 kg | 19.5, 59.6 | 19.3, **55.1** | 121, fails |
| 14 | Battery ([every load is a guess](STRUCTURE.md#battery)) | 4 h | about 6 | about 6.5 h | not computed |
| 15 | [Parts](BOM.md) | $6,000 | $6,809, failed | **$6,234, fails** | no figure |
| 16 | Needs no machine shop | none | two doubts | none planned, three doubts | many aluminium parts |
| 17 | Picks up a 1 kg can: floor, worktop, 1.80 m | 3 of 3 | 3 of 3 | 3 of 3 | 3 of 3 |
| 18 | Things within reach in the flat, of 124 | York's number | 94, failed | **107, fails** | **110** |
| 19 | Turns its wheels from standing: time, torque (ours only) | 1.0 s, 0.98 N·m | not tested | 0.73 s, 0.72 N·m | not tested |

"%" in 5 and 6 is torque divided by what the maker allows **without a time limit, standing still**. While our wrist bends with 3 kg, its small motor needs 37 % of its rating.
Test 19 is new. Its mark was written down before it ran.

**Without a mark**

- Motors: ours has 16 smart ones, four servos and two small ones. York's has 19 and four in the wheels.
- Noise: nobody has heard it. Ours has gears in 22 motors, two long belts and a worm in each wrist. The seller gives 65 dB for the vacuum pump, about as loud as talk. It sits in a
  lined box and runs only while the cup holds something.
- Fingers can be pinched between the two parts of an arm, where a slide passes the pillar, at the slit beside each rail, and in the jaws. The slide pushes with up to 120 N.
  A guard and a bumper aren't designed.

## The flat

Each robot got 20,000 tries for each of the 124 things. It counts when the hand gets there and nothing else is touched.

| | First round | Now | York's |
|---|---|---|---|
| **Things within reach** | 94 | **107** | **110** |
| Of these, between the jaws | 94 | 93 | 92 |
| Only by suction | none | 14 | 18 |
| The same with other random tries | 97 | 108 | 112 |
| With 2.5 cm kept clear while driving | 94 | 106 | 108 |
| Floor on which it can stand | 1.66 m² | 1.61 m² | 2.12 m² |

- **The suction cup gets 14 things that the jaws can't:** slips of paper, a leaflet, a plaster, an album. Without it, ours reaches 93.
- **Four things only York's robot reaches:** a mesh pad, an envelope, a bag and a white cloth. With 150,000 tries ours still didn't. The nearest place where it can stand is 0.75 to
  1.21 m away, because it is 12 cm wider. **Better hands can't mend that, only a narrower robot.** One thing, a badge holder, only ours reaches. 13 are reached by neither.
- **One hand is enough.** A cup in the right hand gave 107, in the left 107, in both 107. The rule for choosing was written before the run.
- All 14 things that only the cup gets weigh less than the 200 g that [it may carry](STRUCTURE.md#what-the-suction-cup-holds). The heaviest is an album of 170 g, and it must be taken near its
  middle. One is an open mesh, which may leak.
- This says only that a hand gets there. It doesn't check the way there, the grip or the weight. York's own planner, which does more, moved 99 of the 124.

## What failed on the way in the second round

- **The high shelf (4c and 17).** In the first run of the new form the lift ended at 1.856 m, and the hand hit the board's edge. Now the two blocks of a slide stand closer together, and the
  lift goes to 1.89 m. We had planned to let the hand tilt further in test 4. That wasn't needed, so the test is as it was.
- **The steering (19).** With flat wheels the servos took 1.15 to 1.2 seconds (mark 1.0) and 2.1 N·m (0.98 allowed). The count was wrong as well: a turning motor gives less, and we had left that
  out. Counted right it was 1.14 N·m, which still fails. Round skate wheels touch the floor in a point. With them it passes, without a gear.
- **A second suction cup** in the finger's edge was never needed. It is gone.

The failing runs are described in commits 2d6fb65, 86d6a92 and 76c5151.

## What the lintel costs

| | With | Without |
|---|---|---|
| Height | 189.8 cm | 180.9 cm |
| Weight, with its posts and light | 0.4 kg | |
| Two wheels lift at | 110.4 N | 109.6 N |
| Lightest wheel while braking | 27.9 N | 27.4 N |
| Leans on the sill | 3.51° | 3.49° |

It costs 9 cm of height and nothing else worth naming. It tips no earlier, because the lintel sits a little behind the middle. Command: `form.py`.

All covers together weigh 1.58 kg. In the first round it was 1.96.

## Where the emergency stop can be hit

[`stops.py`](stops.py) takes the 108 postures from the reach test. It moves a fist with a forearm towards the button from 35 directions and counts those that no arm blocks.

| Place in front | Postures with no free way | Free directions, average | In the worst tenth |
|---|---|---|---|
| Left pillar, 0.90 m | 0 | 22.5 | 11.7 |
| Left pillar, 1.10 m | **1** | 26.5 | 21.0 |
| **Left pillar, 1.28 m, chosen** | 0 | 28.6 | 26.0 |
| Left pillar, 1.45 m | 0 | 29.1 | 28.7 |
| On the beam, 1.72 m | 0 | 34.7 | 35.0 |

The beam is freest, but too high for many people. Stops usually sit between 0.6 and 1.7 m. A second stop is on the back of the same pillar, 1.18 m high.

## Second forecast against result

| | Forecast | Range | Came out | |
|---|---|---|---|---|
| 5 | 33 % | 31 to 36 | 31 | inside, just |
| 6 | 63 % | 58 to 66 | 60 | inside |
| 8, arm holds | 74 N | 48 to 90 | 81 | inside |
| 8, two wheels lift | 110 N | 103 to 114 | 110 | inside |
| 9 | 33 N | 25 to 40 | 28 | inside |
| 10 | 3.3° | 2.8 to 4.2 | 3.5 | inside |
| 11 | 1.6 cm/s | 1.2 to 3 | 1.4 | inside |
| 18 | 101 | 93 to 107 | 107 | inside, at the edge |
| 4, 17 | pass, 80 and 75 % sure | | **failed first**, then passed | |
| 19, time | 0.6 s | 0.4 to 1.3 | 1.2, **failed**, then 0.73 | inside |
| 19, torque | 0.75 N·m | 0.5 to 1.15 | 1.14 (counted right), **failed**, then 0.72 | inside |

Half the time step moved the tipping force by 0.7 %, the sill by 2 %, the speed in the power cut by 2 %, and no pass or fail.

## The first round

Its numbers stand in the tables above. Its whole text is in commit 89962f0. What failed or missed then:

- **Cost $6,809 and reach 94 of 124.** Both marks failed. The only emergency stop was on the back.
- **The elbow failed.** With an RS02 motor, the bent arm gave way at a pull of 54 N. The mark is 60. It has an RS06 since then (failing run: commit 81d9321).
- **The upper arm twisted.** The hand sank 7.0 mm. The forecast had said 1.2 to 6. The links became tubes.
- **The power cut** was gentler than its forecast: 1.6 cm/s, with 2 to 11 expected.
- The other 11 forecasts, five for ours and six for York's, held.

**The tests were mended too, for both robots alike:**

- Up to 3 mm of overlap doesn't count as touching. York's own planner does it that way.
- The arm that isn't used waits at a free height.
- Wheel loads are means of 0.1 s. Single readings said that our robot tips at 83 N, while it stood firmly.
- The door test drives until it sees the door open by 32°. At first both robots stopped just short.
- At the shelf in test 17 the hand may point up by 20 or 30°.
- In the power cut our jaw screw and worm gear stay where they are. At first the test switched the jaws off like a motor, and our can fell too.

**Read test 11 with care.** That our hand holds rests on two assumptions: the screw and the worm gear can't be pushed back. [The sums](STRUCTURE.md) say so for normal friction, not for very
slippery grease.

## Weak points of these tests

- One robot was designed by the author of the tests, and changed after seeing them. York's wasn't.
- Both robots know where everything is. Real ones have to look, and are off by centimetres.
- Bodies are stiff in the simulator. The real columns will swing, the real gears have play.
- The robot has four wheels and no spring, so on a floor that isn't flat one wheel hangs in the air. In the door test a wheel of either robot lifts for moments.
- The skate wheels are narrow. On carpet they sink in. That isn't simulated.
- York's lift pulley is a guess of ours. It only matters for test 11. His springs are taken from his parts list.
- The push at the door handle comes from a closer with one fixed force. Real doors stick at first and then give.

## Run it again

```sh
git clone https://github.com/york1to/mmpga && git -C mmpga checkout a76ec81 && export MMPGA=$PWD/mmpga
uv venv --python 3.13 env && uv pip install --python env/bin/python mujoco==4.2.0 numpy numba scipy pillow build123d
env/bin/python robot/design.py       # writes robot.xml
env/bin/python robot/bench.py        # all tests, both robots, about 4 minutes
env/bin/python robot/reach.py        # the flat, about 10 minutes
env/bin/python robot/stops.py        # places for the emergency stop
env/bin/python robot/form.py         # what the lintel costs, room to unfold
env/bin/python robot/structure.py    # hand calculations
env/bin/python robot/cad.py          # STEP files
env/bin/python robot/render.py       # pictures
```
