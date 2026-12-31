# A household robot, designed on numbers

![The robot from the front, folded: two white pillars, a beam, and a cyan lintel floating above](pictures/front.png)

Two flat arms, each on its own lift, on a small base that can drive in any direction. **It exists only on paper and in a simulator.** Nothing here was built or
measured, and nothing was ordered.

It answers [York Kang's apartment-tidying robot](https://github.com/york1to/mmpga), which is also only simulated. Both went through [the same tests](RESULTS.md).
This is the second round. What the first one failed stays in the results.

## The idea in four lines

- **The arms move flat, like a door on its hinges.** So bearings carry the weight, not motors.
- **Only the lifts and the wrists work against gravity.** A bought spring balancer takes most of the lift's load.
- **What carries weight locks without power:** a brake at the lift, a worm gear in the wrist, a screw in the hand.
- **No milled parts are planned.** Tubes and plates come from a web shop, housings from a home 3D printer.

## Against York's robot

| | Ours | York's |
|---|---|---|
| Weight | **55 kg**, comes apart into pieces of up to 20 kg | 121 kg, 65 of it steel ballast |
| Holding 3 kg at 60 cm all day, hardest motor | **31 % of what it may** | 127 %, too much |
| Holding 10 kg in two hands | **60 %** | 89 % |
| Power cut with 3 kg in the hand | **Sinks 1 mm, holds on** | Arm drops, the can falls |
| One hand 50 cm above the other | Yes, each arm has its lift | Yes, by bending the arms |
| Large motors | 16, about $1,850, and 4 small servos | 19, about $3,600, and 4 in the wheels |
| Pull at a door handle until it starts to tip | 110 N | **175 N** |
| Width, turning circle | 53 and 73.5 cm | **41 and 61 cm** |
| Things it can reach in his flat, of 124 | 107 | **110** |
| Hand | Two jaws, opens 11 cm. A small suction cup in the right one | **Two jaws, 16 cm, and a large suction cup** |

Both reach the floor, a worktop, a 1.80 m shelf, a dishwasher, a washing machine and a laundry basket. Both open a door that needs 60 N, and both pick a 1 kg can
from floor, worktop and high shelf.

## Where York's robot is better

- **It still gets to more things: 110 against 107.** Before the suction cup it was 94. Four things are left that only his robot reaches. Ours is 12 cm wider, so it can't stand near enough.
- **Its suction cup is a real tool:** his code trusts it with 9.4 kg. Ours holds 200 g.
- It stands more firmly, is narrower, and turns in less space.
- It has a planner that found and moved 99 of the 124 things in his simulation. Ours has none.

![In York Kang's flat](pictures/flat.png)

*Our robot at work in York Kang's scanned flat: the hand is at a black flask on the bed.*

## What ours fails

- **Cost: about $6,230.** The mark is $6,000. Every way that we found to get there [takes something away](BOM.md#what-6000-would-take). A quarter of the sum is our guess.
- **Reach in the flat: 107 of 124.** The mark was York's number, 110.

And what it can't do:

- **Understand what it sees.** To save $270 it has a small computer that only moves it. Another computer on the network must do the thinking. No software exists for either.
- Unfold in a narrow place. An arm swings out while it unfolds, so the robot needs 85 cm of width for that.
- Reach over something and down behind it, or into a bin deeper than about 26 cm below its rim. The arm needs a free layer about 16 cm high.
- Lift much by suction: 200 g hanging, 100 g on an upright face. It is for paper and small packs.
- Scrub hard. Sideways it pushes with about 10 N all day.
- Climb stairs, or stand firmly on an uneven floor. It has no springs. Its narrow wheels will sink into a carpet.

## Form

![At work, a ball in the doorway](pictures/robot.png)

The robot is [the mark](../brand/README.md): two pillars, a beam, an open doorway, and a second beam that hangs free above. What it works on appears in the opening.
[The design language](../docs/design-language.md) has the rules.

- **Two pillars.** Each is an aluminium column with a printed duct beside it. Belt, cables and hose run inside. You see through between them. Battery, computer and pump are in the base, and the
  balancers stand behind the pillars.
- **The beam** joins the pillars and stiffens them.
- **The lintel** is the only cyan part. It stands on two black posts, set back. The depth camera hangs in the gap below it.
- **The arms are the wings.** They fold back along the outsides of the pillars.
- **White body, black arms and base.** We also rendered it all black. On a dark ground the gate then disappears, and only lintel and rails are left. So it is white.

**The proportions.** The mark is 90 wide: lintel 22, gap 10, beam 22, pillar 24, opening 42. The robot keeps all of them. It leaves the mark in two places:

- The pillars are much longer.
- The gate is 36.6 cm wide and not as wide as the robot, because the arms need the rest.

**What the form costs:** the covers weigh 1.58 kg, less than the first ones. The lintel adds 9 cm of height, so the robot is 189.8 cm high with 190 allowed. It doesn't make it
[tip earlier](RESULTS.md#what-the-lintel-costs).

## Light, sound and stop

- **The gap under the lintel is the lamp.** Steady: at rest. Slowly rising and falling: working. Bright: it needs you. It runs all the way round, so it can be seen from every side.
- **A sound does the warning, not the light.** Somebody may look away or stand in another room. So a small speaker is in the parts list, and whatever can hurt a person must also make a sound.
- **Two emergency stops,** red on yellow, on the left pillar: one in front at 1.28 m, one behind at 1.18 m. In all 108 working postures that we tried, a hand gets to the front one
  [from some free direction](RESULTS.md#where-the-emergency-stop-can-be-hit). An arm at work can still be in the way of a person.
- **The vacuum pump is the loud part:** 65 dB by its seller, about as loud as talk. It sits in a lined box and runs only while the cup holds something.

## The weakest assumption

**That the worm gear in the wrist can't be pushed back, and has little play.** It must hold when the power fails, and it saves two large motors. With normal friction it locks.
With very slippery grease it doesn't. [The sums](STRUCTURE.md)

Next come the weights. About 10 of the 55 kg are guessed. The mark leaves 4.9 kg of room.

## What to test first

| | What | Costs | Good if |
|---|---|---|---|
| 1 | **The wrist.** Worm, worm wheel, an EL05 motor, two bearings, printed housing. Hang 3 kg at 21 cm, cut the power, shake it, lift it a thousand times | about $360 | It never creeps, and the play at the hand stays below 2 mm |
| 2 | **The suction.** Pump, two valves, sensor, cup, 3 m of hose. Pick up paper, a card, a cloth, a 200 g pack. Listen to it | about $100 | The 200 g stay for a minute, and you can talk beside it |
| 3 | **One lift.** 1.8 m column, rail, balancer, brake, belt, motor. Cut the power with 9 kg on it. Listen to it | about $600 | It drops less than 1 cm, and you can talk beside it |
| 4 | One whole arm on that lift | about $1,000 more | 3 kg at 60 cm sinks by less than 10 mm |

**Nothing is ordered yet. The owner decides and buys.**

## Files

- [REQUIREMENTS.md](REQUIREMENTS.md): what it must do, written first. [CONCEPTS.md](CONCEPTS.md): three kinds of arm compared.
- [FORECAST.md](FORECAST.md) and [FORECAST-2.md](FORECAST-2.md): what I expected before each round. [RESULTS.md](RESULTS.md): what came out, with everything that failed on the way.
- [STRUCTURE.md](STRUCTURE.md): will it hold? [BOM.md](BOM.md): parts and money. [`cad/`](cad/): shapes as STEP files, not ready to order.
- [`design.py`](design.py): the whole design in one file. It writes [`robot.xml`](robot.xml) for MuJoCo. [`bench.py`](bench.py), [`reach.py`](reach.py), [`stops.py`](stops.py),
  [`form.py`](form.py): the tests.
