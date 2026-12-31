# 21. The chores: dishes, laundry, sorting and tidying, cleaning

Notes from 2026-12-31. How to read the evidence: **Measured** means a number I read on the linked page. **Claim** means the maker says so.
**Estimate** means my own figure, with no source. "Teleoperated" means a person steers the robot from a distance.

**Short answer.** Two people spend about 8.6 hours a week on dishes, cleaning and laundry. Robots are furthest with folding
dry laundry: one maker reports 99.1% over 785 garments, though nobody independent has checked. Dishes are the reverse:
polished videos and no published success rate for the whole job. A small table arm such as the SO-101 (a five-joint hobby arm) cannot lift a
dinner plate safely, pull open a dishwasher or handle wet jeans. The first real job it could do is to **sort clean cutlery
from the dishwasher basket into a tray, with the right to skip a piece**. That saves only about four minutes a week, so its
value is as an honest test. Folding small towels with a second arm comes next.

## 1. What each step demands

### Takeaway

Most household objects are light. The hard parts are thin rims, wet cloth, doors that need 25 to 50 newtons (N; 10 N is about
the weight of one kilogram), and contact so gentle that a glass isn't pushed over before it is gripped.

### Cited Findings

**Time.** European diary surveys, 2020 round, 11 countries, average over everyone asked
([Eurostat](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/tus_20age?format=JSON&lang=EN&sex=T&age=TOTAL)):

| Chore | Median country | Range | Germany | Two people, per week (median × 2 × 7) |
|---|---|---|---|---|
| Dishes | 9 min/day | 4–22 | 9 | 126 min |
| Cleaning the home | 18 min/day | 9–25 | 24 | 252 min |
| Laundry, ironing, mending | 10 min/day | 8–12 | 9 | 140 min |
| Sum | 37 min/day | | 42 | **518 min, or 8.6 hours** |

"Dishes" includes clearing the table, drying and putting away. "Cleaning" includes floors, beds, windows and tidying
([survey rules](https://ec.europa.eu/eurostat/documents/3859598/11597606/KS-GQ-20-011-EN-N.pdf)). In the 2010 round Germans
spent 6 minutes a day on laundry and 4 on ironing; Italians 4 and 8
([Eurostat](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/tus_00age?format=JSON&lang=EN&sex=T&age=TOTAL&time=2010)).

**Dishes.**

- Dinner plate 798 g, 27 × 3 cm; glass 402 g, 9 × 15 cm; wine glass 268 g, 8 × 20 cm; mug 351 g, 8 × 10 cm; fork or spoon
  47.6 g, 18 × 4 × 1 cm; skillet 987.5 g ([Matheus and Dollar 2010](https://www.eng.yale.edu/grablab/pubs/Matheus_IROS2010.pdf)).
  Shop figures agree: [plate 0.77 kg](https://www.ikea.com/gb/en/p/ikea-365-plate-white-70258949/),
  [28 cm pan 1.05 kg and 49 cm long](https://www.ikea.com/gb/en/p/ikea-365-frying-pan-stainless-steel-non-stick-coating-70580703/),
  [5-litre pot 1.30 kg empty](https://www.ikea.com/gb/en/p/ikea-365-pot-with-lid-stainless-steel-60484250/).
- They are slippery. Friction (sideways force it resists, divided by the pressing force) was 0.22–0.35 for the plate and
  0.13–0.25 for the glass. To leave half of the tested objects where they stand, contact must stay under 0.46 N; for 90% of
  them, under 0.05 N ([same study](https://www.eng.yale.edu/grablab/pubs/Matheus_IROS2010.pdf)).
- A dishwasher [59.8 cm wide, 55.5 deep, 82 high](https://www.ikea.com/gb/en/p/rengoera-integrated-dishwasher-ikea-300-80475607/)
  holds 13 place settings.
- Opening forces read from a luggage scale on real kitchen objects: **dishwasher door 49.0 N**, oven 47.1 N, freezer drawer 28.9 N,
  fridge 25.5 N. A larger gripper data set gives a median of 14.6 N for drawers (58 pulls; the middle 80% lie between 5.9 and
  26.9 N) and 13.2 N for cupboards ([VidForce, tables 16 and 48](https://arxiv.org/abs/2611.32967)).
- Short programmes wash at [45–50 °C](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11826111/), so items can be warm and wet.

**Laundry.**

- Bath towel about 0.75 kg, large sweatshirt about 0.5 kg, machines take 7–9 kg
  ([Samsung](https://www.samsung.com/uk/support/home-appliances/how-much-laundry-can-i-put-in-my-washing-machine/)). Hand towel
  100 g, men's shirt 200 g
  ([Blomberg manual](https://cellphone.manualsonline.com/manuals/mfg/blomberg_international/wmt_7310.html?p=43)).
- A machine in spin class B leaves water worth [45–54% of the dry weight](https://legislation.gov.uk/en/eur/2019/2014/annexes/adopted?view=plain).
  So 8 kg of dry laundry comes out at 8 × 1.45 to 8 × 1.54 = 11.6 to 12.3 kg.
- A front-loading washer is [59.5 × 62.8 × 85.5 cm](https://www.ikea.com/gb/en/p/uddarp-washing-machine-ikea-500-50525468/).

**Tidying.** In a scan of [30 lived-in homes](https://arxiv.org/abs/2610.12069) there were 13,366 objects, 1,585 of them with
moving parts: about 446 objects and 53 moving things per home.

### Inferences

- **A plate by its rim twists the wrist.** 0.77 kg × 9.81 × 0.135 m = 1.0 newton metre (N·m, turning force). The pinch needed at
  friction 0.3 is 0.77 × 9.81 ÷ (2 × 0.3) = 13 N, and more when wet.
- **What the SO-101 can hold.** Its 12 V motor stalls at 30 kg·cm (2.9 N·m) and its 7.4 V motor at 16.5 kg·cm (1.6 N·m)
  ([parts list](https://raw.githubusercontent.com/TheRobotStudio/SO-ARM100/main/README.md)). A plate held 35 cm out needs
  0.77 × 9.81 × 0.35 = 2.6 N·m before counting the arm itself: at or over the limit. A fork needs 0.16 N·m. At 30 cm reach the
  stronger motor gives under 10 N when stalled, against 49 N for the dishwasher door.
- Demands per step (minutes are my split of the weekly totals; section 7 uses them):

| Step | Min/week | Load and opening | Where | Main difficulty |
|---|---|---|---|---|
| Load dishwasher | 41 | to 1 kg, 9 cm | knee to worktop | food, order in the rack, 49 N door |
| Empty: plates, bowls | 14 | 0.5–0.8 kg, rim | knee to overhead | twist, breakage |
| Empty: glasses, mugs | 12 | 0.2–0.4 kg, 8–9 cm | same | hard to see, breakage |
| Empty: cutlery | 8 | 0.05 kg, thin | table, if a person lifts the basket out | tangled shiny metal |
| Empty: plastic, lids, pots | 6 | to 1.3 kg | same | odd shapes |
| Pans by hand | 25 | 1 kg plus water | sink | scrubbing force, wet, slippery |
| Clear table, wipe | 20 | to 0.8 kg | 75–90 cm | liquids, reach |
| Start washer | 10 | 4–8 kg in all | floor to 85 cm | door, dosing, pockets |
| Hang or move to dryer | 24 | wet, 0.1–1.2 kg each | 30–180 cm | heavy, tangled, two hands |
| Fold | 36 | 0.05–0.8 kg | table | unknown shape, two hands |
| Put laundry away | 14 | stacks 1–2 kg | to overhead | drawers, reach |
| Iron | 56 | hot tool | board | burns |
| Floors | 90 | – | floor | mostly solved |
| Tidy | 55 | mostly under 0.5 kg | floor to 150 cm | knowing where things belong |
| Bathroom, toilet | 40 | tool, 5–20 N | floor to 200 cm | wet, chemicals, dirt |
| Stove, kitchen surfaces | 30 | tool, 5–20 N | 90 cm | grease, scratches |
| Beds 17; windows, dust, rest 20 | 37 | duvet 1–3 kg | 50–200 cm | reach |

### Gaps

I found no measured force for pulling a dishwasher **rack** or a washing-machine door, none for household scrubbing (5–20 N is
an estimate from earlier notes), and no time study that splits "dishes" or "laundry" into steps. The step minutes add up to the
survey totals, but the split itself is a guess.

## 2. What a machine already does, and what is left

### Takeaway

Machines took over the washing. What remains is mostly **moving things between machines and cupboards**, which is a robot arm's
work. My judgement: ordinary appliances still save more minutes for the money than any robot arm on sale.

### Cited Findings

- Dishwasher: Bosch says 15 minutes to fill and empty per cycle against 60 by hand, at 280 cycles a year
  ([Bosch](https://www.bosch-home.com/ae/en/specials/dishwasher-vs-handwashing); a maker's figure). 280 ÷ 52 × 15 = 81 minutes a
  week remain.
- Some dishwashers [open their own door](https://www.ikea.com/gb/en/p/rengoera-integrated-dishwasher-ikea-300-80475607/) at the
  end (£399). That removes much of the 49 N step without a robot.
- Floors: [32.7 million home cleaning robots](https://www.idc.com/resource-center/blog/global-home-cleaning-robot-market-2025/) were
  shipped in 2025. They run on average [1 hour 47 minutes a day](https://bath.ac.uk/announcements/dont-resent-your-robot-vacuum-cleaner-for-its-idle-hours-work-it-harder/),
  which says nothing about time saved.

### Inferences

| Chore | Taken by machine | Left for people, two-person home |
|---|---|---|
| Dishes | washing, drying | about 80 min moving, 45 min pans, table and wiping |
| Laundry | washing, spinning, drying with a dryer | 84 min moving and folding, 56 min ironing (less if you skip it) |
| Floors | most vacuuming, some mopping | clearing the floor first, emptying, corners |
| Other cleaning | almost nothing | about 160 min |

The diaries already include homes that own these machines, so the 518 minutes are mostly what is left.

### Gaps

No independent measurement of minutes saved by a robot vacuum; every figure I found came from sellers. I found only a
search-page mention of a consumer toilet robot and no independent test, and I didn't look into window robots properly.

## 3. What robots have shown in real homes and kitchens

### Takeaway

Folding is close to a product. Tidying works about half the time in strange homes. Dishwasher work has been filmed often and
measured almost never. I found no independent test of any home robot that puts a success rate on dishes or laundry.

### Cited Findings

| Job | Robot, date | Result | Tries | Who says so |
|---|---|---|---|---|
| Fold | [Sunday ACT-2](https://www.sunday.ai/blog/act-2-preview), July 2026 | 99.1%; median 2 min 13 s each | 785 garments, unseen rooms | maker |
| Fold and sort | [Sunday Memo](https://www.sunday.ai/blog/beta), Dec 2026 | no human control for 99.8% of task time | 1,860 garments, 20 homes | maker |
| Fold | [π*0.6](https://arxiv.org/abs/2511.14759), 2025 | 97% on one known T-shirt; varied laundry below 90% | not noted | maker |
| Fold | [Weave Isaac 0](https://www.weaverobotics.com/isaac-0), on sale | "blend of autonomy and teleoperation", share not given | 2,000+ hours | maker |
| Fold towels, pick up 13–15 toys, make bed | [Figure Helix 2.5](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization), Sept 2026 | **56%** complete | 30 unseen homes; count not given | maker, blind graders |
| Unload and reload dishwasher | [Figure Helix 02](https://www.figure.ai/news/helix-02), Jan 2026 | one 4-minute run, 61 actions | 1 shown | maker, video |
| Dishwasher, round the clock | [Figure "The Loop"](https://www.figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale), Dec 2026 | 400 robots practising; no rate | – | maker |
| Plate into rack | [Choice Policy](https://arxiv.org/abs/2512.25072) | 7 of 10 (the other method 3 of 10) | 10 | paper, own test |
| Rinse a pan; wipe spilled wine | [Mobile ALOHA](https://arxiv.org/abs/2401.02117), 2024 | 80%; 95% | 20 each | paper, own test, known room |
| Put one fork, then one plate, into boxes | [Camera depth models](https://arxiv.org/abs/2509.02530), 2025 | with corrected depth **fork 30 and 24 of 30** (two cameras), plate 14 and 22; **with raw depth 0 of 30** | 30 each | paper, own test, lab arm |
| Put objects away | [TidyBot](https://arxiv.org/abs/2305.05658), 2023 | 85% of objects | 8 scenes | paper, own test |
| Pick and drop in strange homes | [OK-Robot](https://arxiv.org/abs/2401.12202), 2024 | 58.5%; 82% when uncluttered | 171, in 10 homes | paper, own test |
| Clean toilet, take out rubbish and others | [BEHAVIOR Robot Suite](https://arxiv.org/abs/2503.05652) | 58% average | 15 each | paper, own test |

**Independent looks, all sobering.**

- A reporter had their flat cleaned by a teleoperated humanoid. The first visit stopped early on an equipment fault. On the
  second, one hour covered the kitchen without the stove, and the toilet. The toilet wand's head fell off three times, taps were
  left dripping and a bottle of olive oil was knocked over
  ([MIT Technology Review](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/)).
- The Roborock Z70 is a robot vacuum with a small arm. One reviewer got **one** paper ball into the box in more than 40 tests, and
  no slippers at all ([Gizmodo](https://gizmodo.com/roborock-saros-z70-review-this-robovacs-robotic-arm-is-a-swing-and-a-miss-2000607909)).
  Another saw [about 75%](https://tech.yahoo.com/home/articles/roborock-saros-z70-review-first-173336395.html).
- A comparison of six humanoids for dishes: "Every run we found is a company demo in one kitchen, and none was tested by an outside
  lab"; none showed scrubbing in a sink
  ([Origin of Bots](https://www.originofbots.com/articles/which-humanoid-robots-can-do-the-dishes-six-compared-for)).

**For sale or announced.** Weave Isaac 0 costs [$3,999 plus $49 a month, or $249 a month](https://www.weaverobotics.com/isaac-0).
Isaac 1 costs $8,000 or $449 a month and [may need teleoperation](https://newatlas.com/robotics/weave-robot-isaac1-laundry-bed/).
1X NEO has gone only to [friends and family](https://www.1x.tech/discover/1x-2026-update) of the company; "Task success still
varies with complexity and environment", and no rates are given.

### Inferences

- Memo's beta comes to 1,860 ÷ 121 missions = 15 garments per mission. At ACT-2's mean of 2 min 19 s that is about 36 minutes.
  Slow, but nobody has to stand there.
- **What the best number leaves out:** ACT-2's test excludes socks, bras, underwear and accessories. "99.1%" means "of tops, trousers
  and similar". Memo's 99.8% is a share of *time* without human control, not a share of garments folded well.
- 58.5% per object (OK-Robot) and 56% per whole job (Helix 2.5) look alike, but the second is far harder: one missed toy fails the job.
  If tidying alone also scored 56%, that would mean about 96% per toy (0.96^14 = 0.56). Real progress, if the claim holds.
- In commercial kitchens, Dishcraft judged human-style scrubbing of slippery, varied dishes
  [not viable for robots](https://spectrum.ieee.org/dishcraft-robotics-takes-over-dishwashing-from-humans) and built a special
  machine with special plates. Change the job, not only the robot.

### Gaps

No breakage rate anywhere, no independent review of Memo, Isaac 0 or NEO, no teleoperation share for Isaac 0, and no success rate
for picking cutlery out of a heap or basket.

## 4. Benchmarks and data sets

### Takeaway

Benchmarks rank methods well and predict homes badly. On the SO-101, simulation ran 9 to 31 points above the real robot, and long jobs
collapse because small errors multiply.

### Cited Findings

- **BEHAVIOR** (simulated household jobs): the 2025 winner scored [26%](https://arxiv.org/abs/2512.06951) with partial credit on 50
  tasks, and dexterity caused about a third of the failures. In 2026, on 100 tasks, the best entry finished
  [48.2%](https://arxiv.org/abs/2612.14377) completely, using scripts written per task; an independent team reached
  [27.3%](https://arxiv.org/abs/2611.14432), with runs about 17 times slower than real time.
- **PAIR** (simulated): trained policies finished [0 of 120](https://arxiv.org/abs/2611.23070); over 90% of failures were at
  driving, grasping or doors.
- **HomeRobot** (real): [20%](https://arxiv.org/abs/2306.11565) in 2023.
- **RobotAgentBench** (same tasks real and simulated, 30 each): best agent [31.9 real against 34.2 simulated](https://arxiv.org/abs/2610.34649);
  on open requests such as "a guest is coming", 6.0 against 8.7 out of 100.
- **On the SO-101 itself:**
  - [SO-101 Bench](https://arxiv.org/abs/2610.36420), real, unseen setting, 45 tries: the best system 64% (84% in simulation), a
    widely used general policy, π0.5, 18%. The best one took a median 197 s per task, against 38 s for the runner-up at 53%.
  - [ArmnetBench](https://arxiv.org/abs/2607.24481), 2,518 real runs with 50 demonstrations per task: best policy 47.6% overall, but
    70% for folding a tea towel with two arms and 67–70% for small items into a basket. Threading a cable clip: 0.
  - [LeHome Challenge](https://arxiv.org/abs/2606.27163): folding children's clothes with **two SO-101 arms**. 79.6% in simulation; in
    the real final the top teams scored 895 and 865 of 1,080 points. Garments started flat.

### Inferences

The LeHome runner-up used 500 supplied and about 800 own recordings, and just over a week, for one job in one place. A small team can
do that. A home that keeps changing is another matter.

### Gaps

No benchmark measures water, breakage, hygiene or minutes of human help, which are what decide whether a home robot is useful.

## 5. Where half a job still pays

### Takeaway

It pays where a **skip is free and a mistake is cheap**. Folding, cutlery and tidying qualify. Glasses, taps, stoves and anything
carried from toilet to kitchen don't, whatever the average success rate.

### Cited Findings

Folding fails cheaply: when Memo got stuck, a remote operator stepped in for
[under 3 minutes](https://www.sunday.ai/blog/beta) on average (claim). Cleaning can fail dearly: the reporter's robot
[repeatedly left taps dripping](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/).

### Inferences

Split the outcomes in three: done right, skipped, done wrong. A skip costs nothing extra, because the person does what they would
have done anyway. So:

    seconds saved per item = (chance right × seconds a person needs) − (chance wrong × seconds to repair the damage)

All inputs below are estimates; "break-even" is the share of wrong results at which the robot saves nothing (no skips).

| Item | Person needs | A wrong result costs | Break-even |
|---|---|---|---|
| One fork (8 min ÷ 162 pieces a week) | 3 s | 10 s, pick up and rewash | 23% wrong |
| One garment (36 min ÷ 68 pieces) | 32 s | 32 s, refold | 50% wrong |
| One glass (12 min ÷ 32 pieces) | 22 s | 600 s, sweep up shards | **3.6% wrong** |

Fork at 80% right, 15% skipped, 5% wrong: 0.8 × 3 − 0.05 × 10 = +1.9 s. Glass at 90% right and 1% broken: 0.9 × 22 − 6 = +14 s; at 5%
broken: 20 − 30 = **−10 s**. One flood a year that costs five hours is 300 ÷ 52 = 5.8 minutes a week, more than half of what
starting the washer saves.

- **Cheap misses:** sock left over, crooked fold, fork skipped, toy left on the floor, crumbs left.
- **Expensive:** broken glass, running tap, burned pan, stove left on, bleach on clothes, a toilet cloth in the kitchen, a sharp
  knife in motion, a child's or pet's fingers.

### Gaps

No source for how often people themselves break dishes, or for injuries from glass; both would give a fair yardstick.

## 6. Hygiene, water, food and breakage: demands on gripper and arm

### Takeaway

Start with **dry, clean and unbreakable**. Every step away from that adds hardware: sealing, washable fingers, separate tools, touch.

### Cited Findings

- Even the machine isn't sterile: door seals of [30 home dishwashers](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6924085/) carried
  bacteria. Fingers that touch seals and then forks spread them.
- Ordinary depth cameras (cameras that measure distance) didn't see a slim fork at all and saw a microwave's glass door as a hole.
  With raw depth the robot failed all 30 tries; a correction model fixed much of it ([paper](https://arxiv.org/abs/2509.02530)).
- Whiteboard wiping rose from [16% to 92%](https://arxiv.org/abs/2601.09988) (25 tries each) when the arm gave way to force instead of
  only following positions.
- A sponge pressed with controlled force removed [99.25%](https://arxiv.org/abs/2608.00730) of sticky stains after a final rinse and
  scrape (the makers' own test).
- A coin-sized force sensor for a fingertip can be built for [under $11](https://arxiv.org/abs/2503.19225) in materials. A third-party
  gripper for the SO-101 opens
  [84 mm](https://raw.githubusercontent.com/roboninecom/SO-ARM100-101-Parallel-Gripper/main/docs/specifications.md), too little for a
  9 cm glass at its widest point.

### Inferences

| Demand | Value to aim for | Needed from |
|---|---|---|
| First touch | under 0.5 N, so nothing slides away | cutlery on |
| Fingertips | 1–2 mm thin at the end, smooth, removable, dishwasher-safe | cutlery |
| Touch only handles, never the eating end | rule in the software, checked by camera | cutlery |
| Two arms | second follower | folding |
| Opening | 95–100 mm | glasses, mugs |
| Pinch | 15–20 N with slip detection | plates |
| Pull | 50 N at the hand | doors |
| Splash protection to the elbow | sleeve or sealed joints | loading, sink, bathroom |
| Separate, colour-coded tools | toilet never meets kitchen | bathroom |

Printed parts are porous between layers (from memory, unchecked). Cover them or use moulded silicone where they touch cutlery.

### Gaps

I found no food-contact rule written for home robots and didn't check the general rules for food-contact plastics.

## 7. The ranked order, with the sums

### Takeaway

Over all robots, **tidying and folding** lead by a wide margin. For one small fixed arm, only a short list remains, and **cutlery** is
the job it can start now.

### Cited Findings

The chances below lean on sections 3 and 4: [70%](https://arxiv.org/abs/2607.24481) for a tea towel with two SO-101 arms,
[56%](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization) and [58.5%](https://arxiv.org/abs/2401.12202) in strange
homes, [7 of 10](https://arxiv.org/abs/2512.25072) for a plate into a rack, [30 of 30](https://arxiv.org/abs/2509.02530) for a single fork
with a lab arm, [64%](https://arxiv.org/abs/2610.36420) for the best SO-101 system on small household objects.

### Inferences

Score = minutes a week × chance that a small team's robot does an item right after about a year of work × miss factor (1 = a miss
costs nothing, 0.3 = it can hurt or break). Everything here is an estimate; the order matters, not the decimals.

| Rank | Step | Minutes | Chance | Miss factor | Score | Can one SO-101 do it? |
|---|---|---|---|---|---|---|
| 1 | Tidy light things | 55 | 0.60 | 0.80 | 26.4 | no, needs wheels; sorting on a table yes |
| 2 | Fold dry laundry | 36 | 0.70 | 0.90 | 22.7 | small pieces, with two arms |
| 3 | Load dishwasher | 41 | 0.50 | 0.50 | 10.3 | no |
| 4 | Clear table, wipe | 20 | 0.60 | 0.70 | 8.4 | wiping within reach only |
| 5 | Beds | 17 | 0.50 | 0.95 | 8.1 | no |
| 6 | Bathroom, toilet | 40 | 0.40 | 0.50 | 8.0 | no |
| 7 | Hang, move to dryer | 24 | 0.40 | 0.80 | 7.7 | no |
| 8 | **Empty cutlery** | 8 | 0.80 | 0.95 | 6.1 | **yes** |
| 9 | Stove, kitchen surfaces | 30 | 0.40 | 0.50 | 6.0 | no |
| 10 | Put laundry away | 14 | 0.40 | 0.90 | 5.0 | no |
| 11 | Empty plastic, lids, pots | 6 | 0.70 | 0.90 | 3.8 | light ones |
| 12 | Pans by hand | 25 | 0.25 | 0.60 | 3.8 | no |
| 13 | Windows, dust, rest | 20 | 0.30 | 0.60 | 3.6 | no |
| 14 | Empty plates, bowls | 14 | 0.50 | 0.50 | 3.5 | no |
| 15 | Start washer | 10 | 0.50 | 0.60 | 3.0 | no |
| 16 | Empty glasses, mugs | 12 | 0.50 | 0.30 | 1.8 | no |
| 17 | Iron | 56 | 0.10 | 0.30 | 1.7 | no; iron less instead |

Floors (90 minutes) are left out because a cheap machine exists. The minutes add up: 428 + 90 = 518.

**For a small fixed arm**, only parts of these steps count:

| Job at the table | Usable minutes | Score | Extra hardware |
|---|---|---|---|
| Fold hand towels, tea towels, children's clothes | 12 − 2 = 10 | 10 × 0.65 × 0.9 = 5.9 | second follower arm |
| Sort a box of mixed small things into bins | 10 − 3 = 7 | 7 × 0.65 × 0.9 = 4.1 | bins |
| Cutlery into a tray | 8 − 2.7 = 5.3 | 5.3 × 0.8 × 0.95 = 4.0 | tray, thin fingertips |

The subtracted minutes are a person bringing things to the arm and taking them away; for cutlery, half a minute for each of 5.4 loads.

**Why cutlery first, although it doesn't score highest.** It needs only the arm already there. Every piece is a separate try, so a load of
30 gives 30 results. Unlike a box of odds and ends, the pieces are the same every day and each has one right place, so a camera can
judge. They are light, dry, clean and unbreakable, and a miss costs seconds. At 30 seconds a piece a load takes 15 minutes, fine unattended; at the 197 seconds of today's best SO-101 system it would
take 98.

**The case against it.** Shiny, thin, overlapping metal is hard to see and grip. The 30 of 30 was one fork lying free, with an industrial
arm; nothing published covers a heap, so 80% is hope. And at four minutes a week, nobody would keep it running for the time alone.

### Gaps

No human or robot timing for cutlery. The chance column has a real basis only for folding, picking and loading. If the chance for
"tidy" fell to 0.3, folding would lead.

## What this means for Demiurge

**Now (weeks).** Turn the planned "sort small objects on a table, with the right to skip" rung into the cutlery job. A person sets the
basket down; sharp knives stay out. Stage it, one new unknown at a time: pieces laid flat and apart; then a loose heap; then the real
basket. Seal a forecast before each stage, for example: flat 85%, heap 65%, basket 50%, wrong (dropped or in the wrong slot) under 5%.
Count right, skipped and wrong separately over at least 200 pieces. At 160 of 200 the true rate lies between about 74% and 85%.

**Next (months).** Add a second follower arm and fold tea towels, then hand towels, then children's clothes, starting flat. Published
work on this very arm sets the bar: 70% for a tea towel. A useful niche is **socks and underwear**, which the best-reported folding
system leaves out: light, unbreakable, and a miss costs nothing.

**Later (a year or more).** Tidying needs wheels; plates, racks and doors need an arm with about 50 N at the hand. Leave glasses, pans,
stove and bathroom until touch and slip sensing work on cheap objects. Don't race the folding companies on data: Figure alone says it
has committed [$3.5 billion of computing](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization). What a small team can
add is honest odds per item, touch, and counts of wrong and broken items that outsiders can check.

**Buy, cheapest first.**

1. [Cutlery tray, £1](https://www.ikea.com/gb/en/p/smaecker-cutlery-tray-anthracite-10601459/), and a
   [24-piece cutlery set, £10](https://www.ikea.com/gb/en/p/foernuft-24-piece-cutlery-set-stainless-steel-70014999/), kept for tests.
2. Ten [tea towels at £0.75](https://www.ikea.com/gb/en/p/hildegun-tea-towel-red-00484007/).
3. Flexible filament for the [free soft-gripper design](https://github.com/TheRobotStudio/SO-ARM100/tree/main/Optional/Compliant_Gripper)
   (price not checked), with a thinner tip for cutlery.
4. Materials for the [$11 force sensor](https://arxiv.org/abs/2503.19225), once plain picking works.
5. When cutlery works: a second SO-101 follower, [about $122 in parts](https://raw.githubusercontent.com/TheRobotStudio/SO-ARM100/main/README.md).
   Check the voltage of the existing one first, and match it.
6. If time saved is the real aim and they aren't there yet: dishwasher, dryer and robot vacuum before any stronger arm.

**Don't buy.** A home humanoid: no published success rates, and NEO isn't generally delivered. A vacuum with an arm: independent results
from one success in 40 to 75%. A depth camera for cutlery: without extra software it doesn't see forks, so begin with a colour camera.
A plate-capable gripper for the SO-101: the arm behind it is too weak. A folding robot, unless as a yardstick.

**What would change my mind.**

- Fewer than 60% right, or more than 10% wrong, after 200 pieces from the heap: move to towels or bin sorting, and treat thin shiny
  metal as a sensing problem.
- An independent test showing 90% or more on dishwasher loading with breakage under 1%: dishes move up, and buying beats building.
- An independent review confirming Memo's numbers at a price a household pays: folding is solved; use it only as an exercise.
- A diary of the real home, two weeks with a stopwatch. It costs nothing and would replace the weakest numbers here, my split of the
  minutes. If ironing, pans or tidying dominate, the order changes. Keep the raw diary out of the public repository.
