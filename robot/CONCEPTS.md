# Which arm and which lift?

31 December 2026. All computed by [`concepts.py`](concepts.py), nothing measured. The [requirements](REQUIREMENTS.md) were committed first.

**Short answer.** We take the flat arm (b), each arm on its own lift. Weight then goes into bearings, not into motors. The arm gets lighter, cheaper and
needs no springs. The price is a tall lift, a taller robot, and an arm that can't lean over or down into things.

## The three

| 3 kg in one hand, 60 cm out, hand level | (a) Like a person's arm | (a) with springs | **(b) Flat, own lift** | (c) Telescope |
|---|---|---|---|---|
| Shoulder has to hold | 31 N·m | 9 N·m | **0** | 0 |
| Elbow has to hold | 14 N·m | 5 N·m | **0** | none |
| Bending joint of the wrist | 6.5 N·m | 6.5 | 6.5 | 6.5 |
| Hardest motor, share of what it holds all day | 108 % | 86 % | **81 %** | 81 % |
| Motors in one arm, without lift and grip | 6 | 6 | **5** | 4 |
| Their price | $1,155 | $1,015 | **$725** | $515 |
| What hangs on the lift | 7.1 kg | 6.1 | **4.5** | 5.0 |
| Springs that must match the load | none | 2 | **none** | none |
| Joints that need a lock for a power cut, with the lift | 4 | 4 | **2** | 2 |
| Hand sinks under 3 kg (without the motors' own give) | not computed | not computed | **about 1 mm** | about 3 mm, from play alone |
| Reach to the side | yes | yes | **yes** | only by turning the whole robot |

**Read the motor's small print.** The makers' manuals have two tables. [RobStride's RS06](https://github.com/RobStride/Product_Information) holds 11 N·m without a time limit while
it turns, and **8 while it stands still**. The RS03 falls from 20 to 13, the RS04 from 40 to 28.5. An arm that holds something stands still. So we use the
second table, for York's robot too.

## Attacks on (b)

| Attack | What the numbers say |
|---|---|
| It sags | About 1 mm in links, column and bearings. The [structure sheet](STRUCTURE.md) does it properly for the chosen sizes |
| Bearings and lift take big moments | 30 N·m, so 300 N on each of two blocks. A 15 mm block [bears 9,110 N](https://www.lily-bearing.com/products/mgn15h2r190z0c/) |
| It can't reach the floor | It can: the hand points down and the lift goes low. That costs 1.8 m of rail and about 1.86 m of robot |
| Both hands at one spot | Possible, and one arm can work above the other. With one shared lift it can't |
| It doesn't fold up | It does, across the front, but only with the two arms at different heights |
| Pushing sideways | 13 N all day, 60 N for a second. An arm like a person's has the same motor there, so no difference. **Hard scrubbing is out for both** |
| Pulling a door | 60 N with the elbow 10 cm beside the line of pull is 6 N·m, fine. The wheels pull, the arm holds on nearly straight |
| A floor that isn't level | 0.5 N·m at 1 degree. No problem |
| **Reaching over a thing, or down into a deep one** | **The real weakness.** The arm needs a free layer about 16 cm high to work in. The hand gets about 26 cm below a rim. A person's arm leans over |

## The lift

An arm alone weighs little enough that a plain belt, a small motor and a brake could carry it. We still add a balancer:

| | Motor holds | Everything lets go, brake too | Adds for each arm |
|---|---|---|---|
| Brake only | 1.2 N·m | 7.6 kg fall | 0.3 kg |
| Counterweight | 0.2 | 1.5 kg up or down | 6.6 kg, half of it high up |
| **Spring balancer, bought** | **0.2** | **1.5 kg up or down** | **2.6 kg, low down** |

The balancer is the thing that holds a screwdriver above an assembly line: a drum with a spring, 2 m of cable, [6 to 8 kg,
2.28 kg heavy](https://www.balansery.pl/en/product/balancer-with-air-hose-tecna-6-8kg-2000mm-handle-9323-p932x). It carries the arm and half of 3 kg. So a small motor is enough, it can feel what the hand touches, and
the arm can't press on a finger with its whole weight.

## What exists already

- **Flat arms on a lift are old and proven.** Laboratories use the [PreciseFlex](https://www.automate.org/news/precise-automation-announces-the-acceptance-of-the-pf400-as-the-first-collaborative-scara-robot), one flat arm on a column, next to people.
- **[AhaRobot](https://arxiv.org/abs/2503.10070) did it for a home robot in 2025**: two flat arms on one belt lift, 1.5 kg per arm, 51 kg, 75 cm of reach. Our idea is not new.
  Ours differs in one lift per arm, 3 kg all day, and locks for a power cut.
- **[Stretch](https://docs.hello-robot.com/stretch4-hardware-guide/stretch-4-hardware-guide.md)** is the telescope: one arm, 55 cm out, 2.5 kg, sold and used for years.
- **Two arms with a lift each** exist in research: [Clearpath](https://clearpathrobotics.com/blog/2025/03/raising-the-bar-adding-height-and-versatility-to-mobile-manipulator-robots/) put two industrial arms on two lifts. We found no home robot with it. That is one search, not proof.

## What would change the choice

- Much of the work turns out to be in deep bins or behind things. Then (a) with springs wins.
- The bought balancer or the tall belt lift is loud or shaky in a real test.

## What changed after this comparison

Added later on the same day. The numbers above were left as they were.

- **The wrist bends through a worm gear** with a small EL05, not directly with a larger motor. A brake would close too late for the power cut test.
- The hand is 21 cm long, not 19.5. The columns are 1.84 m high. The rails are HGR15, which are sturdier and cheap.
- **"It sags about 1 mm" was wrong.** It left out the twist of a bent arm. The [structure sheet](STRUCTURE.md) has the full sum: 7 mm for the first links, 2.9 for the present ones.
- **The elbow got a stronger motor**, an RS06 in place of the RS02. In the first test the bent arm gave way at a pull of 54 N ([results](RESULTS.md)).
- An arm on its lift weighs 6.0 kg, not 4.5.
