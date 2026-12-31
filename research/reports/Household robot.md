# Start with the cutlery, end on wheels

31 December 2026, updated the same day with the owner's requirements for the body. The goal is a robot for household chores:
dishes, laundry, sorting and cleaning, in rooms built for people. This report asks which chore comes first, what body it needs, and
what to buy now. "Makers" means the people who built the thing also tested it. Sources and sums are in the notes on [chores](../research_notes/Household%20robot/21_the_chores.md),
[bodies](../research_notes/Household%20robot/22_the_body.md), the
[SO-101 and the printers](../research_notes/Household%20robot/23_so101_and_printers.md), and
[doors, driving and lifting](../research_notes/Household%20robot/24_doors_driving_lifting_tau.md).

## In short

- **First job: sort clean cutlery into a tray**, with the right to skip a piece. An SO-101 arm can do it, a miss costs seconds, and
  each load gives about 30 results. It saves four minutes a week, so it's a test and not yet a help.
- **Then towels and socks**, with a second arm.
- **Then a body on wheels** with a lift and two arms, about $5,800 in parts, designed to open doors, find its way and lift
  3 kg in one hand. Legs are out, because the home needs no stairs climbed.
- **A person steers it first.** Tau Robotics already cleans homes that way, so the hands are good enough. The deciding isn't.
- **Buy about $270 of cameras, light, scales and spares now**, and no bigger robot.

## What the arm can lift decides the order

![Weights of household things against what an SO-101 can lift](loads.svg)

The lines are for the 12 V version, 30 cm out, computed from the arm's published model by
[`so101_payload.py`](../so101_payload.py). The 7.4 V version lifts about 120 g. Being light enough isn't enough either: a glass is
slippery, and a mug swings.

So plates, pans, wet laundry and dishwasher doors are out. One door took [49 N](https://arxiv.org/abs/2611.32967) to open, and this
arm gives under 10 N at that reach. No software changes that.

It also isn't precise. Across 280 public arms, a typical tip lands within
[3.6 mm if it always comes from the same side, and 9.2 mm if it doesn't](https://github.com/CyberNative-AI/holdcheck). First chores
have to forgive that.

## Where robots stand on these chores

| Chore | Two people, per week | Best result we found | Who tested |
|---|---|---|---|
| Laundry | 140 min | Folding: [99.1 %](https://www.sunday.ai/blog/act-2-preview) of 785 garments, without socks and underwear | Makers |
| Sorting, tidying | Part of cleaning | [56 %](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization) of whole jobs in 30 strange homes: toys, towels, beds | Makers, graded blind |
| Dishes | 126 min | Loading a dishwasher: [7 of 10](https://arxiv.org/html/2412.10447). Six humanoids: [videos only](https://www.originofbots.com/articles/which-humanoid-robots-can-do-the-dishes-six-compared-for) | Makers |
| Cleaning | 252 min | Floors are solved by robot vacuums. Tau's humanoid, steered by a person, did a kitchen and toilet, [left taps dripping and knocked over a bottle](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/) | A reporter |

The minutes come from [European diaries](https://ec.europa.eu/eurostat/databrowser/view/tus_20age/default/table) (2020 round, the
median of 11 countries). They include homes that already own a dishwasher and a washing machine. What is left is mostly carrying
things between machines and cupboards, which is work for an arm.

**We found no independent success rate for any home robot on dishes or laundry.** That gap is where a small team can add something:
odds stated beforehand, and every wrong and skipped piece counted.

## Why cutlery first

Folding saves more time. But it needs a second arm, and companies with [billions of dollars of
computing](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization) are racing for it. Cutlery fits what we want to test:

- **A mistake is cheap.** At our guess of the times, a robot sorting forks still saves time with one in five wrong. With glasses, one
  broken in 28 wipes out the gain.
- **Every piece is a separate try**, and a camera and a scale can judge it.
- **It has one hard part.** Thin, shiny, overlapping metal is hard to see. A common depth camera saw [no fork at all: 0 of
  30](https://arxiv.org/html/2509.02530), and 30 of 30 once its picture was corrected. That was one fork lying free. Nobody has
  published a rate for a heap.

The stages add one unknown each: pieces laid flat, then a loose heap, then the real basket. Sharp knives stay out.

A person steering the arm goes first. If they can't sort 18 of 20, the hand is the problem and not the software.

Borrowed skills are fragile, so the bench matters. One model folded a towel [15 times in 15, and 6 in 15 after its wrist camera had
moved 2 cm](https://arxiv.org/html/2605.20774).

## The body: human-sized, not human-shaped

The owner's requirements: **no stairs, but it opens doors, finds its way, and lifts more than 2 kg.** Without stairs, legs have
nothing left to add. Sources and sums are in [note 24](../research_notes/Household%20robot/24_doors_driving_lifting_tau.md).

### Someone already sells this, with a person steering

[Tau Robotics](https://www.tau-robotics.com/) sends two humanoids to clean homes in San Francisco and Los Angeles, for [$50 per robot and
hour](https://www.tau-robotics.com/service-terms). Its terms say: "The robot is not autonomous. A person is controlling it."

- **The hands are good enough.** Two printed claws vacuum, mop, wipe and clean a toilet. In one hour, two robots did [about 80 % of one
  floor](https://read.corematter.com/p/tau-robotics-humanoid-house-cleaning-review-san-francisco).
- **Soft and small things are slow:** [four minutes for a towel](https://humanoid.guide/tau-robotics-humanoids-clean-homes-for-30-an-hour-with-help/).
- **Stairs are where it fails**, and the battery lasts about an hour. Wheels avoid the first and help the second.

So the missing part is deciding and touch, which is what this project is about. We take over their order: a person steers first, and each
job goes over to the robot when its odds are good enough. The number to beat is 60 minutes of steering per hour of work.

### What the three requirements cost

| Requirement | What it takes (computed) |
|---|---|
| Open doors | A pull of 60 N at the handle, so **about 48 kg of weight**, low down, on four wheels at the corners. The wheels pull, the arm only holds on |
| Find its way | A laser scanner, a depth camera and ready-made mapping software. A small printed ramp at high thresholds |
| Lift more than 2 kg | We read it as 3 kg in one hand at 60 cm. That is 30 N·m at the shoulder, **or 9 with a spring** |

It should also be 55 cm wide or little more, for a 75 cm door, and reach 70 cm, for a cupboard above a counter.

**A payload on a data sheet is a lift of minutes.** The maker of the arm we would buy says 2.5 kg. From its own model we compute that
this takes twice what the shoulder motor may do all day, even with a bent arm. A smaller sister of that arm, at the same multiple,
[overheated after 18 minutes, and after 3 stretched out](https://github.com/Seeed-Projects/reBot-DevArm/blob/main/hardware/reBot_B601_DM/performance_testing/Performance_Testing.md).
A spring that carries the arm and half the load should turn those minutes into a working day. We test that on one motor before anyone
buys an arm.

### Two robots that an AI designed for a scanned flat

[York Kang's](https://github.com/york1to/mmpga) tidies a whole flat by planning alone, in simulation: 125 things in 5 h 33 min, the bed made, the floor
vacuumed, no dishes. We ran the code. Its body is close to ours: wheels, a lift, two arms, springs, plain jaws. It weighs 121 kg, because it stands on a
very narrow base. It is told exactly where everything is, and nobody has built it. [homebody](https://github.com/neomorrison/homebody) is a $1,200 design
with one arm, also not built.

We take over two things: the planner, and the habit of **trying a body in a copy of the home before buying it**. In
[our test](../scanned_home/RESULT.md) its grips still worked 88 % of the time with the hand 1 cm off, and half the time at 2 cm (simulated). More in
[note 25](../research_notes/Household%20robot/25_planning_in_a_scanned_home.md).

### What to build

| Step | What | Cost |
|---|---|---|
| 1. Shoulder test, once one small joint has passed | The arm's own shoulder motor on a bench, 3 kg at 60 cm, an hour, with and without a spring | $210 for the motor, about $70 for its power supply |
| 2. The body | [HEI ReBot Lift](https://github.com/lipengdong/hei-rebot-lift) as an open design: four wheels, 70 cm of lift. With the 2.5 kg version of its arms, springs and ballast | About $5,800 in parts, before springs, ballast and shipping |
| Instead, if building takes too long | [Unitree R1-A7-D](https://www.roboticscenter.ai/store/product/unitree-r1-a7-d-without-hand), ready made, 3 to 5 kg per arm | $8,790 without hands. At 32 kg it is too light for a 60 N pull with margin. No independent test found |

The [AlohaMini2](https://github.com/liyiteng/AlohaMini) for about $1,100, which we suggested before, is out as a step: its arms lift 1 kg.

In the US, [new foreign-made robots that drive or walk can't be approved for sale](https://www.fcc.gov/covered-list-faqs-robots-inverters) since July
2026. Older approvals stay valid. Check that before buying a whole robot there.

**Don't buy a walking humanoid.** We found none with a published success rate for chores.

## What to buy now

About $270, before shipping. Prices from the [notes](../research_notes/Household%20robot/23_so101_and_printers.md#7-the-bench-two-shopping-lists).

| | Price | Why |
|---|---|---|
| Power meter, switchable plug, spare servo | $57 | Rung 2 needs the meter. One burnt servo stops everything |
| Wrist camera and overhead camera | $74 | A hand hides what it holds |
| Two lamps | $50 | Daylight changes the pictures |
| Weighing tray | $17 | Proof that a piece landed, without asking the model |
| Soft and tough filament | About $51 | Fingers that give way, brackets |
| Touch sensor and microphones | $12 | Feels contact |
| Clamps | $9 | |

Read the label on a follower servo first: [C001 is 7.4 V, C018 and C047 are 12
V](https://wiki.seeedstudio.com/robotics/soarm_physical_ai_course_chapter_6/). The power supply and the spare must match it. With
12 V the arm lifts about three times as much.

## What we don't know

- Whether an SO-101 can pick cutlery out of a heap. Our 65 % is a guess.
- How long servos, desk-leg lifts and printed parts last in daily use.
- How many minutes each step really takes. We split the survey's totals ourselves. Two weeks with a stopwatch would settle it.
- Whether the arm lifts what we computed. A bag of rice and a scale will tell.
- **How hard the real doors are.** A luggage scale at each handle, the clear width and the threshold decide the weight of the body.

**We would change course** if fewer than 60 % of 200 pieces from the heap come out right, or more than 10 % wrong. Then towels come
first. If the spring can't keep the shoulder cool for an hour, the body gets a bigger motor.
