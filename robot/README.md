# A household robot, designed on numbers

![The robot](pictures/robot.png)

Two flat arms, each on its own lift, on a small base that can drive in any direction. **It exists only on paper and in a simulator.** Nothing here was built or
measured, and nothing was ordered.

It answers [York Kang's apartment-tidying robot](https://github.com/york1to/mmpga), which is also only simulated. Both went through [the same tests](RESULTS.md).

## The idea in four lines

- **The arms move flat, like a door on its hinges.** So bearings carry the weight, not motors.
- **Only the lifts and the wrists work against gravity.** A bought spring balancer takes most of the lift's load.
- **What carries weight locks without power:** a brake at the lift, a worm gear in the wrist, a screw in the hand.
- **No milled parts are planned.** Tubes and plates come from a web shop, housings from a home 3D printer.

## Against York's robot

| | Ours | York's |
|---|---|---|
| Weight | **60 kg**, comes apart into pieces of up to 20 kg | 121 kg, 65 of it steel ballast |
| Holding 3 kg at 60 cm all day, hardest motor | **33 % of what it may** | 127 %, too much |
| Holding 10 kg in two hands | **62 %** | 90 % |
| Power cut with 3 kg in the hand | **Sinks 1 mm, holds on** | Arm drops, the can falls |
| One hand 50 cm above the other | Yes, each arm has its lift | Yes, by bending the arms |
| Smart motors | 20, about $2,300 | 19, about $3,600, and 4 in the wheels |
| Pull at a door handle until it starts to tip | 114 N | **175 N** |
| Width, turning circle | 52 and 71 cm | **41 and 61 cm** |
| Things it can reach in his flat, of 124 | 94 | **110** |
| Hand | Two jaws, opens 11 cm | **Two jaws, 16 cm, and a suction cup** |

Both reach the floor, a worktop, a 1.80 m shelf, a dishwasher, a washing machine and a laundry basket. Both open a door that needs 60 N, and both pick a 1 kg can
from floor, worktop and high shelf.

## Where York's robot is better

- **It gets to more things: 110 against 94.** The 16 that only his robot reaches need his suction cup: sheets, cards, small flat things. Between the jaws it is 92 against 94.
  A small suction port in our jaws would bring us to 106. It isn't in the design.
- It stands more firmly, is narrower, and turns in less space.
- It has a planner that found and moved 99 of the 124 things in his simulation. Ours has none.

![In York Kang's flat](pictures/flat.png)

*Our robot at work in York Kang's scanned flat: the hand is at a black flask on the bed.*

## What ours fails

- **Cost: about $6,800.** The mark was $6,000. A third of that sum is our guess. [Parts list](BOM.md)
- **Reach in the flat:** fewer things than York's, 94 of 124. The mark was his number, 110.

And what it can't do:

- Reach over something and down behind it, or into a bin deeper than about 26 cm below its rim. The arm needs a free layer about 16 cm high.
- Scrub hard. Sideways it pushes with about 13 N all day.
- Climb stairs, or stand firmly on an uneven floor. It has no springs, so one wheel would hang in the air.
- See. The cameras are in the parts list, but no software exists.

## Form

![Folded and at rest](pictures/folded.png)

It should stand in a room like a piece of quiet architecture. [The design language](../docs/design-language.md) names the models.

- **Two slabs and a slot.** A printed wall beside each column makes one slab with it. Between them is a slot 28 mm wide. Belts, cables and wires are meant to run inside the slabs.
- **One light.** A warm line, 6 mm wide and 75 cm high, stands in the slot. Steady: at rest. Slowly rising and falling: working. Bright: it needs you. There is no face and no screen.
- **Few materials.** Chalk white and concrete grey stand still. Black moves, or hides in the slot. Metal is bare where something slides. Ochre is only on the jaws and on the collar of the emergency stop.
- **Folded, the arms lie low,** so that they don't cross the light.

**It weighs 1.96 kg and costs about $113**, and about 40 hours of printing (a guess). The steel plate in the base became 1.3 kg lighter, because the covers stand behind the middle and
do part of its work. All tests were run again: it tips a little later than before (114 N, before 112), and nothing that passed now fails.

What the form takes away:

- You see the light only from in front and from behind, up to about 50° to either side. So the parts list has a buzzer too.
- The depth camera stands upright in the slot. It sees 65° from side to side. Lying flat, it would see 90°.
- The emergency stop is on the back, away from the arms. From in front you have to reach round.

## The weakest assumption

**That the worm gear in the wrist can't be pushed back, and has little play.** It must hold when the power fails, and it saves two large motors. With normal friction it locks.
With very slippery grease it doesn't. [The sums](STRUCTURE.md)

Next come the weights. About a third is guessed, and the battery alone could be 6 kg heavier.

## What to test first

| | What | Costs | Good if |
|---|---|---|---|
| 1 | **The wrist.** Worm, worm wheel, an EL05 motor, two bearings, printed housing. Hang 3 kg at 21 cm, cut the power, shake it, lift it a thousand times | about $360 | It never creeps, and the play at the hand stays below 2 mm |
| 2 | **One lift.** 1.8 m column, rail, balancer, brake, belt, motor. Cut the power with 9 kg on it. Listen to it | about $600 | It drops less than 1 cm, and you can talk beside it |
| 3 | One whole arm on that lift | about $1,000 more | 3 kg at 60 cm sinks by less than 10 mm |

**Nothing is ordered yet. The owner decides and buys.**

## Files

- [REQUIREMENTS.md](REQUIREMENTS.md): what it must do, written first. [CONCEPTS.md](CONCEPTS.md): three kinds of arm compared.
- [FORECAST.md](FORECAST.md): what I expected. [RESULTS.md](RESULTS.md): what came out, with everything that failed on the way.
- [STRUCTURE.md](STRUCTURE.md): will it hold? [BOM.md](BOM.md): parts and money. [`cad/`](cad/): shapes as STEP files, not ready to order.
- [`design.py`](design.py): the whole design in one file. It writes [`robot.xml`](robot.xml) for MuJoCo. [`bench.py`](bench.py), [`reach.py`](reach.py): the tests.
