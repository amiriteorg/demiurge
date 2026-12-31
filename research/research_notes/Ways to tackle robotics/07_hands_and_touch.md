# 07. The end of the arm: grippers, suction, hands, tools and touch

Date: 2026-12-31. Question: how much of the difficulty of handling things can a better, simpler or more sensitive end of the arm remove, and where between a suction cup and a human-like hand should one stop?

**Labels.** "Real": physical robots. "Makers' test": the builders tested it themselves. "Claim": a company statement with no method shown. "Search extract": the page wouldn't open, so only the search engine's extract was read. "Points": percentage points.

**Short answer.** Stop early. A person working through a two-finger gripper finishes about 19 in 20 table tasks, so fingers aren't the first thing missing there. What pays, roughly in this order: a second simple end (suction plus fingers), softness, a cheap touch signal for contact work, tools that can be swapped, and asking "will this hold?" before lifting, which cuts drops more than it adds finished jobs. A full hand is needed for a smaller set of jobs, and nobody we found has shown on equal terms that it raises success today.

## 1. How far do two fingers go?

### Takeaway

Very far for picking, placing, opening and wiping; much less far for turning things within the hand, feeling inside a bag, and using tools shaped for people. The cleanest evidence is people working through simple grippers and prostheses: with a human brain in charge, a crude end does most of the work.

### Cited Findings

**People driving simple grippers**

- People steering an ordinary gripper arm finished 95.6% of everyday table tasks within four minutes (263 runs, 95% range 93.3 to 97.8%). The best program reached 81.1% (100 runs). Most tasks were one step. On tasks of two or three steps people managed 19 of 23, the best program 2 of 8. Real, run by the benchmark's makers, who didn't build the programs. [PhAIL](https://arxiv.org/abs/2612.16633)
- One operator, bare hand against the same hand holding a two-finger gripper: 231 against 111 for arranging cups, 237 against 149 for tossing. That is 2.1 and 1.6 times slower. Steering a robot arm instead gave 35 and 0. Real, makers' test. [UMI](https://arxiv.org/abs/2402.10329)
- A robot with a reacher-style gripper, taught by people holding a modified reacher-grabber, reached 81% over 109 tasks in 10 homes ([Dobb·E](https://arxiv.org/abs/2311.16098)). A later version did five tasks in 25 new places: 74.4% at first, 90% when it checked itself and tried again ([Robot Utility Models](https://arxiv.org/abs/2409.05865)). Real, makers' tests.

**People with prostheses**

- The Cybathlon arm race, a public contest of daily tasks, was won in 2016 (10 teams) by a cable-driven hook-like device and in 2020 (13 teams) by a fully mechanical, 3D-printed hand, both against motorised hands. But motorised commercial hands scored highest on a clinical test of everyday ability. [PLOS ONE 2023](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0289978)
- In 2024 a more complex hand won: the runner-up was faster but failed the one task done by touch alone, finding objects in a bag. [Bionicohand 2026](https://doi.org/10.1186/s12984-026-01987-8), written by the runner-up's designer, who is also its user
- A doctor who used both for years at work found that a customised cable-driven arm beat a motorised many-jointed hand on reliability, grip and wear. One user, also the author. [JNER 2018](https://doi.org/10.1186/s12984-017-0340-0)

**What hands are used for**

- In almost 10,000 filmed grasps by two housekeepers and two machinists, 92% of objects weighed 500 g or less and 96% of the gripped places were 7 cm wide or less. [Feix 2014](https://www.eng.yale.edu/grablab/pubs/Feix_TOH2014_1.pdf)
- By the same group's score of how much of all handling a set of grasps covers, the best three grasps reach just under 0.6 of 1.0. [Bullock 2013](https://www.eng.yale.edu/grablab/pubs/Bullock_ICRA2013.pdf)

**Against two fingers**

- Swapping hands for a two-finger gripper on four two-armed tasks gave slipping and shaky holds on large or slippery objects. Descriptive only, by a team promoting hands. [HATO](https://arxiv.org/abs/2404.16823)
- In over 1,000 real trials of language models driving robots, a two-gripper robot picked up the object in 87.3 to 95.0% of tries but finished only 0 to 44.4% of the drawing steps that followed. [benchmark](https://arxiv.org/abs/2612.19531)

### Inferences

- On table tasks the gap between the best program (81.1%) and a person through the same kind of gripper (95.6%) is 14.5 points. A better end could close at most the remaining 4.4. **On ordinary tasks, judgement is worth about three times more than fingers.** This is one benchmark, of tasks made with a gripper in mind, which flatters the gripper. The 19 of 23 on longer tasks leaves more room.
- Two fingers cost speed rather than possibility: about 1.4 to 2.1 times slower than a bare hand, counting a third task from [DexUMI](https://arxiv.org/abs/2505.21864).
- By size and weight, a gripper that opens 7 to 8 cm and holds 500 g fits most household objects. That doesn't mean it can use them.

### Gaps

- No study was found that says which share of everyday or industrial tasks a parallel gripper, suction, both, three fingers or a full hand can do. The nearest are the picking tests in section 2.
- No study was found of able-bodied people doing timed housework with tongs or a reacher.

## 2. What warehouses, food and electronics makers use

### Takeaway

Industry mostly uses suction, two fingers and tools made for one job, not hands. Two simple ends beat one, but only if the choice between them is good: a poor chooser made two grippers worse than one.

### Cited Findings

**Suction and fingers, measured side by side**

- Dex-Net 4.0, 50 objects shown singly, five tries each: two-finger policy 52%, suction policy 94%, both together 98%. Real, makers' test. The policies were trained separately, so it isn't a pure hardware comparison. [Dex-Net 4.0, 2019](https://goldberg.berkeley.edu/pubs/Ambidextrous-Grasping-Science-Robotics-Jan-2019.pdf)
- The same study, harder objects in heaps:

| Setup | Success | Picks an hour |
|---|---|---|
| Suction with a hand-written rule | 80% | 304 |
| Both ends, hand-written rule to choose | 76% | 238 |
| Both ends, learned choice | 95% | 312 |

- With the learned choice, the fingers were used in only 20% of attempts. On objects made to be difficult the system fell to 63%, or 80% when it remembered its failures. Same paper.
- An older test reached the opposite order: a vacuum tool succeeded in 63 of 122 tries (52%), a three-finger hand in 62 of 85 (73%). Twelve objects; three caused most vacuum failures, and the hand couldn't lift a book lying flat. University test. [Rutgers](https://people.cs.rutgers.edu/~kb572/pubs/apc_grasping_evaluation.pdf)
- The winner of the first Amazon Picking Challenge used suction alone, because it needs only one patch of contact. [challenge survey](https://arxiv.org/abs/1601.05484)

**At work**

- Amazon's Robin sorts parcels with suction: over 200 million parcels so far. A learned score that ranks possible grips raised success from 95.02 to 96.20%, about 90,000 picks each. Some failures were put down to worn suction cups. Real, live, makers' test. [Robin](https://arxiv.org/abs/2305.10272)
- Amazon's Vulcan handles about 75% of item types, at a speed the company calls comparable to people. It picks with a suction cup and stows with a flat paddle fitted with force sensors. [Claim](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch). Its paper reports 85.9% success over 100,000 stowing attempts, makers' test. [Stow](https://arxiv.org/pdf/2505.04572)
- In electronics, tiny suction nozzles pick parts from tape. A manager at Fuji cites 99.98% at 35,000 parts an hour. Claim. Order helps: the parts are known and all face the same way. [Circuitnet](https://www.circuitnet.com/experts/86915.html)
- In food, Chef Robotics claims 100 million servings with utensil-like tools. Search extract, no accuracy figure. [release](https://www.roboticstomorrow.com/news/2026/04/16/physical-ai-company-chef-robotics-completes-100-million-servings-in-production/26433/)

**Wear decides the choice**

- Robotiq's manual for its common two-finger gripper says to change the fingertips at 1 million cycles, or when worn, and overhaul the gripper at 2 million. A cycle is one closing that applies force. Maker's schedule, not an independent test. [manual](https://blog.robotiq.com/hubfs/support-files/2F-85_2F-140_General_PDF_20210623.pdf)
- The warehouse company Geek+ says its robot grasps 8,000 to 10,000 times a day and that leading simple hands last 300,000 to 500,000 cycles, "about a month". It still chose a three-finger hand, because two fingers don't cover its range of products. Press interview, Chinese. [Yicai, July 2026](https://www.yicai.com/news/103292091.html)

### Inferences

- At 8,000 to 10,000 grasps a day, 300,000 to 500,000 cycles is 30 to 62 days. The gripper's 2 million is 200 to 250 days (2,000,000 / 10,000 and / 8,000). A gripper lasts about four to seven times longer before major service.

### Gaps

- No independent figure was found for the share of a warehouse's goods that suction can lift. Vendors name porous cloth, perforated bags and irregular shapes as limits, without numbers.
- Tool-changer prices and food-handling accuracy weren't found.

## 3. Clever simple mechanisms

### Takeaway

The best cheap gains come from parts that give way in the right direction, and from a fixture as helper. More fingers without better control made grasping worse in the largest test found. For several famous ideas (jamming, electroadhesion, gecko pads) no success figures on mixed objects were found.

### Cited Findings

- **Fewer fingers can be better.** In 3,600 real grasps of 12 household objects with the same self-adapting hand and no planning, two fingers did best (75%), about 25 points above four fingers. University test. [Ruiz and Mayol-Cuevas 2016](https://arxiv.org/abs/1601.04547)
- **Soft fingers plus one simple calculation.** Fin-ray fingers bend around an object like a fish's fin. With pressure sensors on them, a robot computed the centre of the pressure and shifted its aim before inserting a part. No learning, but each object needed its own lookup table and tilted parts stayed hard. Ten tries per setting, real, makers' test. [TU Berlin and partners, Dec 2026](https://arxiv.org/abs/2612.19742)

| Method | Inserted | Time |
|---|---|---|
| No correction | 24.75% | 0.90 s |
| Blind spiral search | 54.5% | 1.90 s |
| Touch correction | 84.5% | 0.95 s |
| Touch, then spiral | 90.0% | 1.88 s |
| Re-gripping in a plain fixture, no touch | 94.25% | up to 6.4 s |

- **One extra finger, no extra motor.** The GET gripper puts three narrow fingers with nails on an ordinary one-motor gripper. Over 15 objects with 30 tries each it beat two flat designs, steered by people. Makers' test, values only in charts. [GET](https://arxiv.org/abs/2505.09771)
- **Softness in a full hand.** An air-driven soft hand controlled by a single number per move needed 72% fewer demonstrations than joint-by-joint control. With 93 demonstrations each it turned pages 80% of the time, 17 points more. After practice it reached 180 of 180 in six new places. Makers' test. [SoftSkill, Dec 2026](https://arxiv.org/abs/2612.47051)
- **Compliant wrists.** A remote centre compliance, on sale since the 1970s, is a springy block above the gripper. It makes a part pivot about its own tip, so a misaligned peg straightens instead of jamming. [ATI catalogue](https://www.ati-ia.com/Library/documents/ATI%20Compensator%20Catalog.pdf), [explanation](https://en.wikipedia.org/wiki/Remote_center_compliance)
- **Gecko pads.** A commercial version lifts up to 1, 3 or 5 kg depending on size, without air or power for gripping, including perforated circuit boards. It needs clean, smooth, dry surfaces, and new pads after about 200,000 cycles. Claim. [datasheet](https://onrobot.com/storage/datasheets/gecko/datasheet_gecko_gripper_v1.5_en.pdf)

### Inferences

- The fixture row matters most. A cheap fixture without any sensing beat touch by 4 to 10 points, but took up to about 3.4 to 6.7 times as long (6.4 / 1.88 and 6.4 / 0.95). Touch buys speed and freedom from fixtures, not the highest success.
- A passive mechanism corrects small errors at no computing cost. What it can't do is notice that it failed.

### Gaps

- No page with measured success or insertion time for the compliant wrist could be opened, though it is the oldest idea here.
- For jamming (a bag of grains that hardens under vacuum) the main paper wouldn't load. For electroadhesion, rolling fingers and belts, no measured pick success was found.

## 4. Dexterous hands in 2025 and 2026

### Takeaway

Hands became cheap: under 200 euros for a printable one. They didn't become proven. Life under load is the weak spot, and no controlled test was found that puts a gripper and a hand on the same robot, tasks and data.

### Cited Findings

| Hand | Price | Motors or driven joints | Evidence of life |
|---|---|---|---|
| [AmazingHand](https://github.com/pollen-robotics/AmazingHand) | under €200 | 8 | "has not yet been tested for long and complex prehensile tasks" |
| [Aero Hand Open](https://arxiv.org/abs/2608.28578) | $314 in parts | 7 (16 joints) | over 400,000 open-close cycles, **unloaded** |
| [CRAFT](https://arxiv.org/abs/2603.12120) | under $600 | 15 | see egg test below |
| RUKA | about $1,300 to $1,500 | 15 | – |
| LEAP | about $2,000 | 16 | – |
| [ORCA](https://arxiv.org/abs/2606.14561) | about $3,000 | 17 | 3,500 cycles in 5 hours; learned task only in simulation |
| Wuji | about $16,000 | 20 | claims 300,000 or more cycles |
| Sharpa, Shadow | about $50,000 to over $100,000 | 20 to 24 | – |

Rows without their own link come from a [2026 survey of hands](https://arxiv.org/abs/2611.06724), which calls durability "the first deployment bottleneck". Most figures are the makers' own.

- One robot maker says hands costing under 10,000 yuan a pair broke after about 50 lifts of 5 kg. The hand's maker calls this an isolated case and cites load tests of up to a million cycles. Press. [Yicai](https://www.yicai.com/news/103292091.html)
- **Softness seemed to matter more than joints.** CRAFT (soft joints, 15 motors) against LEAP (rigid, 16 motors), steered by people, 10 tries each: egg 90% against 40%, raspberry 100% against 60%, crisp 100% against 60%, wine glass 100% each. Real, CRAFT's makers. [CRAFT](https://arxiv.org/abs/2603.12120)
- **For more joints.** Xiaomi reports that hands with 17 to 21 joints held objects 15 to 38% more often than hands with 6 to 15, with little gain above 23, across 1,827 factory steps. These were **simulated** hands in a company study. [Gasgoo](https://autonews.gasgoo.com/articles/news/opting-out-of-the-degrees-of-freedom-race-xiaomi-builds-a-hand-by-first-observing-how-workers-work-2115417494172606464), search extract. The survey repeats the figure without saying it was simulated.
- The survey adds that the well-documented long home studies, and the progress of general robot models, still come from grippers.
- Even with a person in control, one dexterous system moved blocks 10 to 15 times slower than the people's own hands. Five to seven people, makers' test. [DexNex](https://par.nsf.gov/servlets/purl/10627037)

### Inferences

- **Do more fingers raise success today? Not shown.** The one large result in favour is simulated, and the one large real result goes the other way (section 3).
- A hand clearly gives something a gripper can't: turning an object without putting it down, and holding a tool made for people while working its trigger. Section 1 suggests that table and home tasks seldom need it.
- 400,000 cycles without load say little about life under load.

### Gaps

- No independent life test under load was found for any hand, at any price.
- No real-world comparison of gripper and hand with equal effort on both sides was found for 2025 or 2026.

## 5. What touch adds

### Takeaway

In contact work (inserting, wiping, screwing, skewering, crushable things, things the camera can't see) touch adds roughly 15 to 65 points in the makers' own tests, and more when the arm also yields to force. In plain picking and placing it often adds nothing. Cheap sensors often do as well as camera-based ones. How the signal is used matters more than which sensor supplies it.

### Cited Findings

All on real robots, by the makers, unless noted.

| Study | Signal | Without touch → with touch |
|---|---|---|
| [AnySkin](https://arxiv.org/abs/2409.08276), 30 tries per task | magnetic skin | plug 17 → 67%, card 20 → 70%, USB 17 → 57% |
| [eFlesh](https://arxiv.org/abs/2506.09994), 30 per task | printed magnetic, magnets under $5 | plug 47 → 93%, USB 33 → 83%, wiping 57 → 97%, card 63 → 90% |
| [UMI-FT](https://arxiv.org/abs/2601.09988), 20 to 25 per task | force sensor in each finger | light bulb 0 → 95%, wiping 16 → 92%, skewering 30 → 80%, all with an arm that also yields |
| [ManiWAV](https://arxiv.org/abs/2406.19464), 20 for flipping | contact microphone | flipping a bagel 25 → 90%, wiping 40 → 85% |
| [VibeAct](https://arxiv.org/abs/2606.27344), 20 per task | microphone on a hand | mean 27 → 65% |
| [TranTac](https://arxiv.org/abs/2509.16550) | motion sensor in the fingertip | mean of four insertions 61 → 79% |
| [TacitTouch](https://arxiv.org/abs/2611.28697), 80 tries | touch | 50 → 76.25% |
| [SwapBot](https://arxiv.org/abs/2610.40646), 20 per task | touch on tools | brushing 70 → 85%, tongs 45 → 70%, cutting 75 → 90% |
| [MIM-VLA](https://arxiv.org/abs/2610.08425), 260 per policy | **the gripper motor's current, no added sensor** | picking the harder of two objects 48.8 → 75.0% |

**How it is used decides**

- Merely handing the signal to the program isn't enough. Wiping rose from 16% to only 28% with force as an extra input, and to 92% once the arm also yielded to force. [UMI-FT](https://arxiv.org/abs/2601.09988)
- In a peeling test (scores from 0 to 1), a slow program scored 0.44 without touch and 0.39 with it. A design with a fast inner loop scored 0.90 with touch images and 0.95 with a plain force signal. [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881)
- Raw motor current made things worse (29.2% against 48.8% without it); only the current's pattern over time helped (75.0%). [MIM-VLA](https://arxiv.org/abs/2610.08425)
- Controlling one number, grip force, was enough for a plant (95%) and nearly enough for a grape (85%, against 95% with full touch images and 0% with camera only). It failed at tightening a screw: 10%, against 100%. [FARM](https://arxiv.org/abs/2510.13324)
- Touch used **only while training**, with none on the working robot, kept most of the gain: 72.5%, against 76.25% with touch and 50% without. [TacitTouch](https://arxiv.org/abs/2611.28697)

**Against touch**

- In the normal starting position a two-handed robot scored 100% with or without touch. Touch mattered only in a rare position (4 of 10 without) and when serving steak (0 of 10 without, 5 of 10 with). [HATO](https://arxiv.org/abs/2404.16823)
- The camera-based DIGIT sensor added almost nothing where a magnetic skin added 50 points: 17 → 23% on the plug. Tested by the magnetic skin's makers. [AnySkin](https://arxiv.org/abs/2409.08276)
- A contact microphone failed where the force sensor worked: 0% on wiping, 20% on the light bulb. [UMI-FT](https://arxiv.org/abs/2601.09988)
- Adding raw touch images lowered planting from 85% to 65%. [FARM](https://arxiv.org/abs/2510.13324)
- Faulty touch signals cut success by 8.5 to 41.2% (relative), and two of four programs then did worse than with no touch. Simulation. [RoboTouch](https://arxiv.org/abs/2612.24575)
- Success rates can hide what touch does. Without touch a simulated hand completed 15 trials instead of 13, but gripped too hard at first in 20 instead of 5 ([DexGauge](https://arxiv.org/abs/2612.38303)).

**Price and wear**

- A finger force sensor can be built for under $11 in materials ([CoinFT](https://arxiv.org/abs/2503.19225)). Camera-based fingertips cost [$355](https://www.gelsight.com/product/digit-tactile-sensor/) and [$549, or about $50 home-made](https://arxiv.org/abs/2503.02881).
- Two common camera-based fingertips tore after 24 to 30 seconds of sanding and 25 to 35 minutes of poking at 39 N. A new coating lasted 2 to 3 hours of sanding and was still usable after 5 to 8 days of poking. Its makers' test. [paper](https://arxiv.org/abs/2608.24242)
- A magnetic skin swaps in 12 seconds. After a swap, the same program kept most of its skill on two tasks (plug 67 → 53%, card 70 → 63%) but not on the third (USB 57 → 30%). [AnySkin](https://arxiv.org/abs/2409.08276)

### Inferences

- At 45 pokes a minute, 25 to 35 minutes is about 1,100 to 1,600 pokes. The test is harsh, but beside a gripper's million cycles such a fingertip is a consumable.
- With 20 or 30 tries per cell, a single result carries an uncertainty of up to about 20 points either way. Many teams agree on the direction; the exact sizes are loose.
- Sensible order: motor current first (free), then a magnetic or force fingertip (a few dollars), then contact images, only for turning or tightening.

### Gaps

- No independent test compares the main sensor types on the same tasks. Nearly every study here was run by the sensor's own makers, and most tasks were chosen because touch should matter there.
- No record was found of a touch sensor working for months in the field.

## 6. Slip, friction, and knowing before lifting

### Takeaway

This is where the topic meets Demiurge's own definition of "solved". A robot that asked "will this hold?" before lifting dropped far fewer objects: 72% of its lifts held instead of 50% with no touch sensor, and 82% with touch. But it also refused often. Counting refusals as failures, the gain shrinks to 5 points, or 10 with touch. No paper was found that checks whether "95% sure" really means 95%.

### Cited Findings

**How people do it**

- People hold a 200 g object with about 2.7 N per finger on smooth cloth and 1.4 N on sandpaper. Of that, 40 to 50% is safety margin for objects of 100 g or more, rising to around 80% at 6 g. 17 people. [PLOS ONE 2015](https://doi.org/10.1371/journal.pone.0138506)

**Predicting before lifting**

- TU Dresden, October 2026: 10,000 real grasps of 200 objects with a 16-joint hand and four camera-based fingertips. Right guesses before the lift: 79.56% without touch, 82.64% with touch alone, 83.55% with both. A tiny touch image of 28 by 28 dots already gave 82.51%. [paper](https://arxiv.org/abs/2610.10283)
- The same team then let the prediction decide "lift" or "let go and try again", with up to five new grasps before giving up. 20 new objects, 200 lifts per method, makers' test:

| Method | Of the lifts made, held | Refusals counted as failures | Grasps tried |
|---|---|---|---|
| Lift at once | 49.5% | 49.5% | 200 |
| Random gate | 47.5% | 38.2% | 764 |
| Prediction without touch | 71.5% | 54.8% | 690 |
| Prediction with touch | 82.0% | 59.2% | 779 |

- In the random-gate runs, grasps the predictor scored above its threshold of 0.95 held in 77 of 89 cases (86.5%); those below held in 18 of 111 (16.2%). On the three heaviest objects even the gate with touch managed only 40 to 60%.
- An earlier study with a two-finger gripper found the same pattern over 9,269 grasps: guessing 61.8%, camera 68.8%, touch 75.6%, both 77.8%. On 12 new objects, unselected grasps held in 43% of cases, camera-chosen in 80%, camera plus touch in 94%. Makers' test. [Feeling of Success, 2017](https://arxiv.org/abs/1710.05512)

### Inferences

- **First principles.** Two opposed fingers must each press with at least m × g / (2 × μ), where μ is friction. For 500 g at μ = 0.5 that is 0.5 × 9.81 / (2 × 0.5) = 4.9 N per finger. A human-like margin of 40 to 50% of the total means about 8 to 10 N (4.9 / 0.6 and 4.9 / 0.5). Doubling the friction halves the force, and rubber is cheaper than a stronger motor.
- **Asking first makes a robot more trustworthy than capable.** It cuts failed lifts by 22 to 32 points but finishes only 5 to 10 more jobs in 100, for about 3.5 to 3.9 grasps per lift (690 / 200 and 779 / 200). That is a good trade where a drop breaks something.
- **The predictor looks overconfident.** Grasps it rated above 95% held in 86.5% of cases. So it ranks grasps well but can't yet state an honest probability, which Demiurge needs. Correcting that should take a few hundred labelled lifts and little computing.

### Gaps

- No grasp paper opened here reports calibration: of all the times it said 80%, how often was it right?

## 7. Tools instead of better hands

### Takeaway

Letting a simple gripper change tools buys much of what a hand is wanted for, at the price of a printed adapter. The evidence is young and from makers, but industry has long worked this way.

### Cited Findings

- SwapBot (October 2026) prints adapters that turn kitchen knives, brushes, tongs and chopsticks into robot tools. It changes tools in under 10 seconds, picked the right one in 96.8% of cases, and worked on three different arms. A whole tofu-cooking task succeeded in 60% of 20 tries with touch and 35% without. Real, makers' test. [SwapBot](https://arxiv.org/abs/2610.40646)
- Twelve people brushed and cut faster, and with more success, using the tools directly than with a general controller. The control device and the tool changed together, so the gain can't be split. Same paper.
- Amazon's paddle, the food utensils and the electronics nozzles in section 2 are all tools made for one job.

### Inferences

- Swapping has its own failure: Dex-Net's poor chooser (76%, against 80% for suction alone) shows that more options without good judgement can hurt.
- Designing an adapter is mostly digital work, which suits software agents (a guess).

### Gaps

- No controlled test was found of "gripper plus tools" against "hand" on the same tasks.

## Where to stop

All inference.

| Step | What it buys | Evidence | Skip it if |
|---|---|---|---|
| Soft, high-friction two-finger gripper | most table and home handling | strong | – |
| Predict before lifting, then retry | far fewer drops; 5 to 10 points more jobs done | two studies | a drop costs nothing |
| Add suction and a learned choice | flat, large or smooth things; 80 → 95% in heaps | good, one main study | nothing is flat, large or smooth |
| Swappable tools | cutting, brushing, flipping | early | no tool fits the job |
| Cheap touch in a fast or yielding loop | 15 to 65 points in contact work | many small studies | there is no contact work |
| Third finger, no extra motor | steadier holds | early | – |
| Full hand | turning within the hand, human tools | not shown on equal terms | **almost always, today** |

## Verdict for Demiurge

1. **What it gives that the others don't.** It removes difficulty before any learning starts: a soft finger, a rubber pad or a printed tool corrects errors at no computing cost. Closing the fingers and feeling is also a cheap way to learn the chance of success before committing.

2. **Best proof in the real world.** For simple ends: people through an ordinary gripper arm finished 95.6% of table tasks in 263 runs ([PhAIL](https://arxiv.org/abs/2612.16633), tested by the benchmark's makers). For judging before lifting: 49.5% of lifts held directly, 71.5% with a gate, 82.0% with touch too, 200 lifts per method on 20 new objects; 49.5, 54.8 and 59.2% if refusals count as failures ([TU Dresden](https://arxiv.org/abs/2610.10283), makers' own test).

3. **Where it breaks.** Picking up isn't finishing: a gripper robot picked up its object in 87.3 to 95.0% of tries, then managed 0 to 44.4% of the drawing steps ([benchmark](https://arxiv.org/abs/2612.19531)). A signal without the right loop is also useless: force as mere input gave 28% on wiping, against 92% with a yielding arm ([UMI-FT](https://arxiv.org/abs/2601.09988)). And touch wears: common fingertips tore within 35 minutes of hard poking ([paper](https://arxiv.org/abs/2608.24242)).

4. **What it costs.**
   - *(a) Leaders:* hands at about $16,000 to over $100,000 each ([survey](https://arxiv.org/abs/2611.06724)), 10,000 labelled grasps for one predictor, and live fleets for tests of a million picks. Total budgets weren't found.
   - *(b) A small team:* [about $122 in parts](https://github.com/TheRobotStudio/SO-ARM100) for an arm, [$73](https://arxiv.org/abs/2402.10329) for a hand-held gripper without its camera, and under $11 in materials for a touch fingertip. A printable hand, if ever needed, costs under €200. One person, 10 to 20 hours of robot time per experiment, and one gaming laptop, since a 28 by 28 touch image already worked (our estimates).

5. **What a small team could do that large labs neglect.** Three things we looked for and didn't find: a check of whether grasp predictions are *honest*, not only right on average; the same tasks done with a gripper, a gripper with tools, and a hand, with equal effort; and wear logs under load. All need patience rather than money.

6. **The smallest experiment.** About $250 to $400 (our estimate) and two weeks, in two parts.
   - *Part A, two days, no robot.* One person does 40 household tasks, listed in advance, four ways: bare hand, hand-held two-finger gripper, the same plus a suction tip, the same plus three printed tools. Record done or not done, and time. **Drop the simple end if the gripper with tools and suction fails more than a third of the tasks.**
   - *Part B, the rest.* A low-cost arm grasps 30 household objects about 600 times: 400 to learn from (20 objects), 200 to test on (10 objects never seen). After closing and before lifting, three predictors each write down a chance of success: camera only; camera plus motor current (we believe the arm's servos report it; from memory, unchecked); both plus one cheap touch fingertip. Then the robot **always lifts**, so every prediction gets checked and all three are compared on the same grasps. Score how often each is right, and whether "80%" comes true 80% of the time.
   - **Drop the touch sensor if it adds under 5 points of accuracy over motor current, and no better honesty.** With 200 shared grasps, about 5 points is the smallest difference we could see: if two predictors disagree on 15% of grasps, 1.96 × √(0.15 / 200) = 5.4 points. Dresden's 4 points would be missed, but those bought only 4.4 more finished jobs in 100. **Drop predicting before lifting altogether if camera plus current beats always guessing the more common outcome by less than 10 points** (Dresden without touch: about 27).

7. **Bet**: on simple soft ends, swappable tools and a promise made after contact and before lifting, not on hands. They are cheap and fit the method of predicting before measuring. Certainty: medium, because people working through grippers show the ceiling clearly, while most touch and prediction results are the makers' own, with 20 to 200 tries. Full hands alone would be a "watch".
