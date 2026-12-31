# What came out

31 December 2026. **Everything here is simulated or computed. Nothing was built or measured.** MuJoCo 4.2.0, each test with a time step of 2 ms and again with 1 ms.
Marks: [REQUIREMENTS.md](REQUIREMENTS.md). Forecast: [FORECAST.md](FORECAST.md). Raw numbers: [`results.json`](results.json), [`reach.csv`](reach.csv).

## Against the marks

| | Need | Mark | **Ours** | York's |
|---|---|---|---|---|
| 1 | Width | 55 cm | 52 | **41** |
| 2 | Turning circle | 80 cm | 71 | **61** |
| 3 | Height | 190 cm | 184 | **175** |
| 4 | Floor, worktop, 1.80 m shelf, dishwasher, washing machine, basket | all | all | all |
| 5 | 3 kg at 60 cm all day, hardest motor | 100 % | **33 %** (lift) | **127 %, fails** (shoulder; elbow 125 %) |
| 6 | 10 kg in two hands, hardest motor | 100 % | **62 %** (lift) | 90 % (shoulder) |
| 7 | Hand sinks under 3 kg (computed) | 10 mm | 2.9 mm | not computed |
| 8 | Arm holds a pull of | 60 N | 81 N | 88 N |
| 8 | Two wheels lift at | 90 N | 114 N | **175 N** |
| 8 | Pulls open a door that needs 60 N | 30° | yes | yes |
| 9 | Brakes with 2 × 3 kg, lightest wheel | above 0 | 41 N | **159 N** |
| 10 | 13 mm sill, leans | 5° | 3.1° | **2.1°** |
| 11 | Power cut with 3 kg in the hand: fastest part | 10 cm/s | **1.6 cm/s, can stays** | **2.4 m/s, can falls. Fails** |
| 12 | Hands 10 cm apart; one 50 cm above the other | both | both | both |
| 13 | Heaviest module, whole robot | 20, 60 kg | 19.5, **59.6** | 121, fails |
| 14 | Battery ([every load is a guess](STRUCTURE.md)) | 4 h | about 6 h | not computed |
| 15 | [Parts](BOM.md) | $6,000 | **about $6,800, fails** | no figure |
| 16 | Needs no machine shop | none | none planned, two doubts | many aluminium parts |
| 17 | Picks up a 1 kg can: floor, worktop, 1.80 m | 3 of 3 | 3 of 3 | 3 of 3 |
| 18 | Things within reach in the flat, of 124 | York's number | **94, fails** | **110** |

"%" in 5 and 6 is torque divided by what the maker allows **without a time limit, standing still**. While our wrist bends with 3 kg, its small motor needs 37 % of its rating.

**Without a mark**

- Smart motors: ours 20 and two small ones, York's 19 and four in the wheels. At the same shop's prices ours cost $2,300, his about $3,600.
- Noise: not known. Ours has gears in 20 motors, two long belts and a worm in each wrist. Nobody has heard it.
- Fingers can be pinched between the two parts of an arm, where a slide passes the column, at the 8 mm slit beside each rail, and in the jaws. The slide pushes with up to 120 N. A guard and a bumper aren't designed.

## The flat

Each robot got 20,000 tries for each of the 124 things. It counts when the hand gets there and nothing else is touched.

| | Ours | York's |
|---|---|---|
| **Things within reach** | **94** | **110** |
| Of these, between the jaws | 94 | 92 |
| The same with other random tries | 97 | 112 |
| With 2.5 cm kept clear while driving | 94 | 108 |
| Floor on which it can stand | 1.66 m² | 2.12 m² |

- **All 16 things that only York's robot reaches are taken by his suction cup** or by the small ports in his finger tips: slips of paper, an envelope, a plaster, an album. Nothing is
  reached only by ours. 14 are reached by neither, for example both bins, the car key and a card under a stand.
- **What if our jaws had such a port?** Then 106 things come within reach. That is a test of an idea, not of the design.
- Ours is 11 cm wider, so it gets to less of the floor. Where York's robot starts, ours stands 7 mm away from a thing on the bed. With 2.5 cm of clearance we let it start beside that place.
- This says only that a hand gets there. It doesn't check the way there, the grip or the weight. York's own planner, which does more, moved 99 of the 124.

## Forecast against result

| | Ours | Range | Came out | |
|---|---|---|---|---|
| 5 | 28 % | 18 to 45 | 33 | inside |
| 6 | 55 % | 42 to 75 | 62 | inside |
| 7 | 2.5 mm | 1.2 to 6 | **7.0**, after a change 2.9 | **missed** |
| 8 | 106 N | 97 to 114 | 114 | inside, just |
| 10 | 2.8° | 1.9 to 5 | 3.1 | inside |
| 11 | 5 cm/s | 2 to 11 | **1.6** | **missed**, better than thought |
| 18 | 80 | 58 to 98 | 94 | inside |
| | **York's** | | | |
| 5 | 165 % | 125 to 220 | 127 | inside, but the shoulder is the hardest, not the wrist |
| 6 | 95 % | 60 to 150 | 90 | inside |
| 8 | 170 N | 145 to 195 | 175 | inside |
| 10 | 2.5° | 1.6 to 5 | 2.1 | inside |
| 11 | 2.5 m/s, with shorted windings 1 | 1.2 to 4.5, 0.4 to 2 | 2.4, and 1.2 | inside. That the can falls out wasn't foreseen |
| 18 | 104 | 85 to 119 | 110 | inside |

All forecasts of "passes" for 4, 8, 9, 10, 12 and 17 came true for the design as it is now. **That flatters the forecast**, because the design and the tests were mended on the way, see below.

Half the time step moved the torques by less than 0.1 %, the tipping force by 1.4 %, the speeds in the power cut by 2 %, and no pass or fail.

## What was changed after a first look

**In the design**

- **The elbow failed.** With an RS02 motor, the bent arm gave way at a pull of 54 N. The mark is 60. It now has an RS06, which costs $130 more for both arms. The failing run is in commit 81d9321.
- **The upper arm twisted.** The first links let the hand sink 7 mm, so they became tubes.
- **The covers came last,** after a complete first run. See below.
- Weights of gears and frame were corrected from the maker's list and the drawings: 56.9 became 59.1 kg. The jaws got slower, 3 cm/s.

**In the tests, the same for both robots**

- Up to 3 mm of overlap doesn't count as touching. York's own planner does it that way: his folded arm brushes his mast by 0.8 mm.
- The arm that isn't used waits at a free height. At first it stood in the way.
- Wheel loads are means of 0.1 s. Single readings said that our robot tips at 83 N. It didn't tip: a sliding wheel jumped clear of the floor by hundredths of a millimetre.
- The door test drives until it sees the door open by 32°. At first it drove a fixed way, and both robots stopped just short: 26° ours, 30° York's.
- At the shelf the hand may point up by 20 or 30°. At first 10° was the most, and our lift ended too low for the can.
- In the power cut, our jaw screw and worm gear stay where they are. At first the test switched the jaws off like a motor, and our can fell too.

**Read test 11 with care.** That our hand holds rests on two assumptions: the screw and the worm gear can't be pushed back. [The sums](STRUCTURE.md) say so for normal friction, not for very slippery grease.

## The covers

The owner's word for the [form](README.md#form) came after the first complete run. I wrote down what I expected (commit 2853934), and then ran everything again.

| | Before | Expected | Came out |
|---|---|---|---|
| 8, two wheels lift at | 112 N | 115 (110 to 119) | 114 |
| 9, lightest wheel | 40 N | 41 (36 to 46) | 41 |
| 10, leans on the sill | 3.3° | 3.2 (2.7 to 3.8) | 3.1 |
| 18, things within reach | 94 | 92 (85 to 96) | 94 |
| 5, 6, 11, 17 | | the same | the same |

No mark moved. The weight went from 59.1 to 59.6 kg, with 60 allowed. The cost went from about $6,700 to about $6,800 and failed before, too.

## Weak points of these tests

- One robot was designed by the author of the tests.
- Both robots know where everything is. Real ones have to look, and are off by centimetres.
- Bodies are stiff in the simulator. The real columns will swing, the real gears have play.
- The robot has four wheels and no spring, so on a floor that isn't flat one wheel hangs in the air. In the door test a wheel of either robot lifts for moments.
- York's lift pulley is a guess of ours. It only matters for test 11. His springs are taken from his parts list.
- The push at the door handle comes from a closer with one fixed force. Real doors stick at first and then give.

## Run it again

```sh
git clone https://github.com/york1to/mmpga && git -C mmpga checkout a76ec81 && export MMPGA=$PWD/mmpga
uv venv --python 3.13 env && uv pip install --python env/bin/python mujoco==4.2.0 numpy numba scipy pillow build123d
env/bin/python robot/design.py       # writes robot.xml
env/bin/python robot/bench.py        # all tests, both robots, about 4 minutes
env/bin/python robot/reach.py        # the flat, about 10 minutes
env/bin/python robot/structure.py    # hand calculations
env/bin/python robot/cad.py          # STEP files
env/bin/python robot/render.py       # pictures
```
