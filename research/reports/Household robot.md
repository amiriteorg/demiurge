# Start with the cutlery, end on wheels

31 December 2026. The goal is a robot for household chores: dishes, laundry, sorting and cleaning, in rooms built for
people. This report asks which chore comes first, what body it needs, and what to buy now. "Makers" means the people who built
the thing also tested it. Sources and sums are in the notes on [chores](../research_notes/Household%20robot/21_the_chores.md),
[bodies](../research_notes/Household%20robot/22_the_body.md) and the
[SO-101 and the printers](../research_notes/Household%20robot/23_so101_and_printers.md).

## In short

- **First job: sort clean cutlery into a tray**, with the right to skip a piece. An SO-101 arm can do it, a miss costs seconds, and
  each load gives about 30 results. It saves four minutes a week, so it's a test and not yet a help.
- **Then towels and socks**, with a second arm.
- **Then a body on wheels** with a lift and two arms. It fits through the same doors as a person. Legs would add only stairs.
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
| Cleaning | 252 min | Floors are solved by robot vacuums. A remote-controlled humanoid did a kitchen and toilet, [left taps dripping and knocked over a bottle](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/) | A reporter |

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

| | Wheels, lift, two arms | Legs |
|---|---|---|
| Rooms on one floor | Yes | Yes |
| Stairs | No. About [half of US homes](https://demomemo.blogspot.com/2016/11/most-homes-do-not-have-inside-stairs.html) have them inside | Sometimes |
| When the power goes | Stands still | Falls, with about 240 J at 35 kg (computed) |
| Running time (makers) | 6 to 8 hours, a small one 1.5 | 1 to 4 hours |

Several teams working apart arrived at almost the same machine: 50 to 56 cm wide, two arms, a column that moves them up and down.
Four numbers set the design, from our own geometry:

- **55 cm wide at most**, for a 75 cm door.
- **70 cm of reach** from the shoulder to the thing it holds. With 60 cm, a cupboard above a counter stays out of reach.
- **2 kg at that reach**, which takes 24 N·m at the shoulder, or 7 with a spring.
- **30 kg of weight at least**, low down. A 15 kg robot tips before it has opened a stiff door.

| Step | What | Cost |
|---|---|---|
| Later in the ladder | [AlohaMini2](https://github.com/liyiteng/AlohaMini): printed parts, wheels, a lift, two light arms. For learning, not for daily work | [About $1,100](https://raw.githubusercontent.com/liyiteng/AlohaMini/main/AlohaMini2/docs/BOM.md) in parts |
| After that | [HEI ReBot Lift](https://github.com/lipengdong/hei-rebot-lift): four wheels at the corners, 80 cm of lift, 1.5 kg per arm | [About $4,400](https://raw.githubusercontent.com/lipengdong/hei-rebot-lift/main/hardware/HEI_ReBot_Lift_BOM.md) in parts |
| Instead, if building takes too long | [Unitree R1-A7-D](https://www.roboticscenter.ai/store/product/unitree-r1-a7-d-without-hand), ready made | $8,790 without hands. No independent test found |

**Don't buy a walking humanoid now.** We found none with a published success rate for chores.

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

**We would change course** if fewer than 60 % of 200 pieces from the heap come out right, or more than 10 % wrong. Then towels come
first. An outside test of a walking robot doing chores for weeks in ordinary homes would reopen the question of legs.
