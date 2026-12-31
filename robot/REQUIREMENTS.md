# What the robot must do

Written on 31 December 2026, before any sum or test on a design of ours. The numbers come from the
[household report](../research/reports/Household%20robot.md) and its notes. **Every pass mark is proposed** by the designer. The owner can change
them, but not after seeing a result.

Already known when this was written: the published design of [York Kang's robot](https://github.com/york1to/mmpga) (commit a76ec81), the output of its own
check, and what our [note 25](../research/research_notes/Household%20robot/25_planning_in_a_scanned_home.md) says about it. Both robots get the same tests.

"Hand" means the middle of the grip, between the fingers. "Shoulder" means the arm's first turning axis.

## Pass marks

| | Need | Test | Pass mark (*proposed*) |
|---|---|---|---|
| 1 | Fits a 75 cm door | Widest point while driving, arms folded | At most 55 cm |
| 2 | Turns in a 90 cm hall | Circle it sweeps when it turns on the spot, arms folded | At most 80 cm across |
| 3 | Fits under a door | Highest point while driving | At most 190 cm |
| 4a | Floor | Hand 1.5 cm above the floor, 10 and 40 cm in front of the base | Both reached, touching nothing |
| 4b | Worktop | 91 cm high, 60 cm deep, cupboard 38 cm above it. Hand 50 cm behind the front edge, 8 cm above the top | Reached |
| 4c | High shelf | Board at 1.80 m in a cupboard above that worktop, front 25 cm behind the worktop's edge. Hand 10 cm behind the cupboard's front, 5 cm above the board | Reached |
| 4d | Dishwasher | Open door 20 cm high in front of the base, rack walls to 40 cm. Hand pointing down, 33 cm high, 20 and 55 cm in front of the base | Both reached |
| 4e | Washing machine | Round opening of 30 cm, middle 50 cm high. Hand 30 cm behind the front, 10 cm below the middle | Reached |
| 4f | Laundry basket | 60 × 40 cm, 27 cm deep, on the floor. Hand 4 cm above its bottom | Reached |
| 5 | A working day with 3 kg | 3 kg in one hand, 60 cm from the shoulder, hand level | No motor above its rating without a time limit |
| 6 | A basket of wet laundry | 10 kg in both hands, 30 cm in front of the shoulders | The same |
| 7 | Stiff enough | How far the hand sinks when 3 kg is put into it at 60 cm (computed) | At most 10 mm |
| 8 | Opens doors | Pull at a handle 1.0 m high, base braked | Holds 60 N, and doesn't tip below 90 N |
| 9 | Loaded and braking | 3 kg in each hand, 60 cm in front of the shoulders, 1.0 m high, braking at 1 m/s² | No wheel lifts |
| 10 | Threshold | Square sill, 13 mm high, at 0.3 m/s or less | Crosses it, leans at most 5° |
| 11 | Power cut | All power off with 3 kg in one hand at 60 cm, hand level | No part and no load goes down faster than 10 cm/s. The load stays in the hand |
| 12 | Two hands | Both hands 10 cm apart in front of the body, and one hand 50 cm higher than the other | Both possible |
| 13 | A person can carry it in parts | Heaviest single module, and the whole robot | 20 kg, and 60 kg |
| 14 | Battery | Mixed housework, with the load written down | 4 hours |
| 15 | Cost | All parts, before shipping and tax | $6,000 |
| 16 | Can be made here | Parts that are neither bought, nor printed in a 256 mm cube, nor cut from flat sheet or tube by a web shop | None |
| 17 | Picks things up | A 1 kg can taken from the floor, the worktop and the 1.80 m shelf, lifted 10 cm and held 2 s (3 cm at the shelf) | 3 of 3 |
| 18 | A real flat | Share of the 124 things in [the scanned flat](../research/scanned_home/plain.csv) that a hand can reach without touching anything else | At least as many as York's robot |

Reported without a pass mark: noise, places that can pinch a finger, number of motors.

## How to read the harder ones

- **5 and 6 use the lowest figure that a maker publishes.** Where a data sheet says 40 N·m "rated" and the manual says 28.5 without a time limit,
  28.5 counts. The same figure is used for both robots.
- **4f is in the list because laundry is a chore.** It hurts arms that work from above.
- **8 is a margin of 1.5** on the 60 N that note 24 chose, about 20 % more than the hardest door found there (a dishwasher, 49 N).
- **11 counts a real loss of power**, not an orderly stop with the computer still running.
- **13:** 20 kg is our choice, close to what one adult can lift from the floor without a special rule. A person who can't lift 20 kg needs help.

## What isn't asked

Stairs, lifting people or pets, working while children are in the room, outdoor use, and being cheap to make in numbers.
