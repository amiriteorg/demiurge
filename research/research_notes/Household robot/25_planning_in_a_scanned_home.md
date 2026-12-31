# Planning in a scanned home, and two robots that an AI designed for one

Research note, 31 December 2026. The owner pointed to [a post by York Kang](https://x.com/york1to/status/2138310778579198407): a flat scanned with an
iPhone, a robot designed by an AI model, and a simulated clean-up without any learning. We read and ran the code. "Simulated" is their
simulator, "computed" our sums. Nobody has built either robot.

**Short answer.** It is real work, and its code runs. It shows that *finding out how* is no longer the hard part when everything is known. It leaves out
what our ladder is about: seeing, touch, and whether the simulator is right. We borrow the planner, and we let a body work in a copy of the home
before anyone buys it.

## 1. What it does

- [The code](https://github.com/york1to/mmpga) is free to use (MIT). Every move is tried many ways in parallel copies of the simulator, and one that works is
  carried out.
- The published run lasts **5 h 33 min of robot time**. From its data: 125 of 347 loose things end up more than 15 cm from where they were. The
  typical one weighs 80 g and the heaviest is the duvet, 2.3 kg. The robot also vacuums, makes the bed and hangs up a pan.
- **No dishes and no laundry.** The plate by the sink isn't touched in the whole run.
- We ran it on 4 processors without a graphics card. Putting headphones away was planned from scratch in 12 seconds, hanging the pan in 17.

## 2. What it leaves out

| Left out | How the code handles it |
|---|---|
| Seeing | Positions are read from the simulator. The author says so |
| Cloth | Rigid, and fixed to the hand once held |
| The duvet | A simulation of its own. The arm doesn't feel it |
| Suction | A fixed joint that breaks above a force. The limits are marked "to be measured" |
| Doors the hand can't hold | The simulator moves them. In the published run nearly all door movement happened with the robot at the door |
| A real robot | "Nobody has built it yet" |

The deepest gap: **the robot rehearses in a perfect copy of its world.** A real one rehearses in a guess. How good the guess has to be is what
we tested.

## 3. Our test: how good must the guess be?

[Forecast](../../scanned_home/PREDICTION.md), then [result](../../scanned_home/RESULT.md), simulated. With the hand 10 mm off, the jaws pick 88 % at the
first try, at 20 mm 54 %, and with retries 97 and 88 %. The suction cup falls to 44 % at 10 mm. Our forecast for the jaws was too gloomy.

This fits what others saw on real robots: of 55 failures of a planning robot, [5 were the planner's and 31 the
grasp's](https://arxiv.org/abs/2603.09971) ([note 04](../Ways%20to%20tackle%20robotics/04_planning_and_written_skills.md)).

## 4. The body it arrived at

An AI model designed it for one flat, without knowing our sums. It ends up close to ours:

| | York's robot | Our plan |
|---|---|---|
| Moves on | Four steered wheels, 46 × 40 cm | Four wheels, about 58 cm across |
| Height | Lift with 1.17 m of travel, springs carry the arms' weight | Lift with 70 cm |
| Arms | Two, 84 cm from shoulder to wrist, home-made | Two, 75 cm, bought |
| Hands | Jaws to 16 cm, a suction cup beside them | Soft jaws |
| Shoulder motor | RobStride 04 | RobStride 06 with a spring, or 04 |
| Weight | **121 kg, of which 65 kg is steel** | 45 to 50 kg |
| Motors | 19, about $3,400 without the two small ones in the hands | In the $5,800 |

- **The steel is the price of a narrow base** with 5 kg in each outstretched hand. Two people can't easily carry 121 kg. A wider base is the cheaper cure.
- **3 kg at 60 cm needs 36 N·m at its shoulder** (computed from its model). The author counts on 40 without a time limit, the
  [shop's sheet](https://www.seeedstudio.com/Robostride-04-Actuator-p-6775.html) says 28.5. By the lower figure this arm needs a spring too. Its wrist is at 1.2
  times its rating.
- Prices: [RS04](https://www.seeedstudio.com/Robostride-04-Actuator-p-6775.html) $255, [RS03](https://files.seeedstudio.com/Bazaar/product_pdf/100081690.pdf) $225,
  [RS06](https://www.seeedstudio.com/Robostride-06-Actuator-p-6668.html) $210, [RS02](https://files.seeedstudio.com/Bazaar/product_pdf/100064875.pdf) $145.

**A second one:** [homebody](https://github.com/neomorrison/homebody), for about $1,200 in parts, 26 kg, with one arm that slides out sideways. It too was tested in a
copy of a scanned flat. Its author lists what doesn't work yet: a cardboard box, shirts and jeans, loading the washer. Also not built.

## 5. A copy of the owner's home

Worth having: a body, a door or a shelf can be tried before money is spent. Two ways to get there:

| | What the phone gives | What leaves the owner's machines |
|---|---|---|
| Sizes only | Walls, doors, windows and 16 kinds of furniture as boxes. [Apple's RoomPlan](https://machinelearning.apple.com/research/roomplan) works this out on the phone. It needs one with a LiDAR scanner | Numbers, if an AI model builds the copy |
| Full scan | Every object with its picture, as in York's flat | Pictures of the home, if an AI model builds the copy |

**Sizes only is enough to choose a body.** The owner chose the full scan on 31 December 2026: Claude may see it, other AI services may not, and it stays on the
owner's machines.

## What would change this

- Rung 4: if positions from a real camera are worse than 10 mm, or if the real arm fails where the copy succeeds.
- Somebody building one of the two robots.
