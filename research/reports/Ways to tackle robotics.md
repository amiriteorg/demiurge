# Rent the driver, build the touch

**The best approach today is a mix in layers.** A rented general AI model decides what to do next. Short written programs do the touching, with a soft two-finger gripper and a fast loop that feels force. The robot states its odds twice: before it moves, and again after the first touch. A sensor keeps the score, never the model. In an outside test, a general AI model without any robot training finished 81.1% of its tries at everyday table tasks. The best program that learned by copying people finished 68.3%, and a person steering the same arm 95.6% ([PhAIL](https://arxiv.org/abs/2612.16633)). But two such models failed all [72 tries](https://robocurve.org/blog/six-easy-tasks/) at six everyday jobs with fine contact, such as caps and zips. At other contact jobs, force tools lifted such a model from [2 to 54 of 60](https://arxiv.org/abs/2611.21099) (the tools' makers' test).

Robots already work in large numbers where half a job still pays, as in sorting parcels or cleaning floors. In fruit picking, restaurant kitchens and whole homes they mostly don't yet. We found nobody who has tested the whole mix above, or who scores the odds a robot states before each real try at a new task. So Demiurge should bet on touch, honest odds and a test rig that resets itself. It should borrow the rest, and leave out collecting its own training data, swarms and human-like hands.

**The words.** A *general AI model* is a large language model that can see pictures and was never trained for robots. The *driver* is whatever decides the robot's next move. A *copied policy* is a program trained on recordings of people doing a task. A *force loop* is a small program that feels resistance and reacts many times a second. The *natural scatter* is how much the result varies when the same act is repeated. A *sealed* forecast is written down and dated before the try.

**The labels.** *Outsiders* means tested by people who didn't build the thing. *Makers* means tested by its builders. Results come from real robots unless marked *simulated*. *Computed* and *estimate* are ours. This report and its note on general AI models were written by Claude models, and Claude is among the models compared there.

## No way does everything, so the verdicts differ

| Way | What it gives | Best real proof | Where it breaks | Cost for a small team | Verdict |
|---|---|---|---|---|---|
| General AI model as driver | A working brain on day one | [83.9%](https://positronic.ro/gpt-6-3-astra-on-droid) of 150 table tasks (outsiders) | Fine contact: [0 of 72](https://robocurve.org/blog/six-easy-tasks/) | [About $0.50](https://positronic.ro/gpt-6-3-astra-on-droid) per success | **Borrow** |
| Written skills and planning | Readable programs, no training data | [42 of 75](https://arxiv.org/abs/2603.09971), a copied policy 27 (outsiders) | Changed scenes: [88 to 60%](https://arxiv.org/abs/2610.18792) (simulated) | [2.6 to 7.2 hours](https://arxiv.org/abs/2611.16872) for one hard skill | **Bet** |
| Soft gripper with touch | Forgives small errors, feels contact | Plugging in: [47 to 93%](https://arxiv.org/abs/2506.09994) (makers) | Plain picking gains little. Fingertips [tear](https://arxiv.org/abs/2608.24242) | A force sensor: [under $11](https://arxiv.org/abs/2503.19225) in materials | **Bet** |
| Stating the odds | A promise that can be checked | Lifts that held: [49.5 to 82.0%](https://arxiv.org/abs/2610.10283) with refusing (makers) | New tasks: about as good as [quoting the average](../research_notes/Ways%20to%20tackle%20robotics/10_knowing_when_it_fails.md) | Almost nothing | **Bet** |
| AI agents plus a self-resetting rig | Hundreds of honest tries a day | [850 tries in 24 hours](https://arxiv.org/abs/2503.24278), 3 helps (makers) | Judging itself: [74.7%](https://arxiv.org/abs/2612.31262) of failed circuit boards called done | $220 to $250 (estimate) | **Bet** |
| Physics with a few measured values | A number that reality can contradict | Sliding block: two of three engines off by [0.6 times](https://arxiv.org/abs/2608.05948) the scatter (outsiders) | Pushes in copied scenes: [14 to 20 mm](https://arxiv.org/abs/2612.45572) off | A laptop, free engines | **Bet, narrowly** |
| Copying people | Motions nobody can write down | [68.3%](https://arxiv.org/abs/2612.16633) of table tries (outsiders) | Pressing in a cable: [0 of 210](https://arxiv.org/abs/2607.24481) | 2 to 4 person-days per task (estimate) | **Borrow** |
| Practice by trial and error | Turns "usually" into "nearly always" | [1,000 of 1,000](https://arxiv.org/abs/2510.14830), eight tasks (makers) | New light: [13 to 50%](https://arxiv.org/abs/2605.19924) | 1 to 50 robot hours per skill (estimate) | **Borrow** |
| Seeing | The starting point and the verdict | Depth camera [under 1 cm](https://arxiv.org/abs/2501.07421) off within 1 m (outsiders) | A slim fork, a glass door: [0 of 30](https://arxiv.org/abs/2509.02530) with raw depth | A webcam, or [$375](https://store.realsenseai.com/buy-intel-realsense-depth-camera-d435.html) | **Borrow** |
| Animal tricks: predict ahead, reflexes | Acts well on old information | Lifts: [163 to 285 of 310](https://arxiv.org/abs/2506.18960) (makers) | Faster belt: [10 to 2 of 10](https://arxiv.org/abs/2606.02486) | Tens of dollars (estimate) | **Borrow** |
| Easier surroundings, human help | Large gains at once | Picking peppers: [18 to 61%](https://doi.org/10.1002/rob.21937) (makers) | One helper for three arms: [53%](https://arxiv.org/abs/2612.02316) of calls answered | Under $150 (estimate) | **Borrow, and count it** |
| Coping with damage | One skill for repair and new bodies | Walks again after [66 seconds](https://arxiv.org/abs/1407.3501), median (makers) | Shown for walking and reaching only | Nothing beyond the arm | **Borrow** |
| Video models that imagine the future | Predicts scenes nobody modelled | Grasps a cup [65%](https://arxiv.org/abs/2506.09985), a box 25% (makers) | Free fall at [6.3 m/s²](https://arxiv.org/abs/2608.05948) at best, not 9.81 | [16 seconds](https://arxiv.org/abs/2506.09985) per action on a desktop card | **Watch** |
| Hands with many fingers | Turns things in the hand | [45.2%](https://arxiv.org/abs/2612.40532) over 33 tasks (outsiders) | Only 5 of the 33 worked every time | [Under €200](https://github.com/pollen-robotics/AmazingHand) to [over $100,000](https://arxiv.org/abs/2611.06724) | **Watch** |
| Swarms, shape-changers, self-copying, micro-robots | Numbers | [One million](https://www.aboutamazon.com/news/operations/amazon-million-robots-ai-foundation-model) warehouse robots, run centrally (company claim) | Whole products assembled: [15%](https://arxiv.org/abs/2506.05168) | [$260 to $349](https://fab.cba.mit.edu/classes/865.18/discrete/micro/solder_cubes.pdf) per module | **Skip** |

Large teams pay on another scale. Waymo raised about [$27 billion](https://en.wikipedia.org/wiki/Waymo) over 18 years (sum computed), and one maker trained the same model on up to [a million hours](https://www.dyna.co/dyna-2) of human video.

## The biggest gains came at the moment of contact

"From 53 to 92%" and "from 92 to 94%" can't be compared as they stand. The share of failures that went away can. We computed it for fourteen published before-and-after tests ([note 14](../research_notes/Ways%20to%20tackle%20robotics/14_own_calculation.md)).

![Share of failures removed by fourteen changes, with 95% ranges](ways.svg)

**This isn't a ranking.** The tasks, robots and starting points all differ. Papers print what worked, a weak starting point makes any change look strong, and makers ran eleven of the fourteen tests. The ranges cover chance only. The top row shows the risk. Practice on the real robot removed every failure in its [makers' test](https://arxiv.org/abs/2410.21845), but two rival groups got [14%](https://arxiv.org/abs/2612.26856) and [5.5 of 30](https://arxiv.org/abs/2605.25477) with the same method on their own tasks.

Still, there is a pattern worth testing. **Changes that act during contact removed 83 to 95% of the failures**: yielding, feeling force, gripping again after a slip. Each was tried on a job that needs exactly that. Changes that act before contact removed 13 to 19%: refusing a shaky grasp, picking the likeliest one first, adding more examples.

How the signal is used matters more than having it. When wiping, force as one more input raised success from 16 to 28%. Once the arm also yielded to that force, it reached [92%](https://arxiv.org/abs/2601.09988) (makers).

The second lesson is cheap. Take a job of ten steps where each step works 90% of the time. Without checks, about 35% of such jobs finish. The better of two camera alarms with rates [measured on real runs](https://arxiv.org/abs/2612.43849) brings that to 39%, and the other lowers it to 13% through false alarms. A check by contact, such as a switch, a scale or the width of the closed gripper, brings it to 61%. That is as much as halving the failures per step. The rates of the contact check are our guess, as is the chance of putting things right after an alarm, so we should measure both ([note 14](../research_notes/Ways%20to%20tackle%20robotics/14_own_calculation.md)).

## Where the notes clash, and how we settle it

Fourteen notes were written separately, and some give opposite advice. Here is what we decided.

**Who drives: a rented model or written code?** Both, one above the other. A frozen program is best at a known job: programs written by AI agents finished [221 of 240](https://arxiv.org/abs/2611.16872) tries under conditions like those in practice (makers). But when objects were moved without warning, a frozen program managed 0 of 40 and a live model [23 of 40](https://arxiv.org/abs/2609.39018) (simulated). And a live model alone put [0 of 11 plugs](https://arxiv.org/abs/2610.22471) into their sockets. So the model chooses and checks, and the skills touch. Everyone can rent the same driver tomorrow, so it can't be this project's contribution. The skills and the measuring can.

**Is a cheap arm good enough?** For simple jobs, yes. One note trusts it little, because a usage log shows [7 of 180](https://arxiv.org/abs/2610.23479) tries succeeding on a cheap arm. Two others found better results on the kind of arm the plan would buy. An open model finished [120 of 150](https://arxiv.org/abs/2612.42946) after one demonstration per object, and a program trained in simulation [73 of 80](https://arxiv.org/abs/2602.21203) (both makers). The set-up around the arm seems to decide. We expect 30 to 60% at first (estimate).

**Should we collect data from people?** No. The best copied policy trails models that never saw a robot, and more data gets expensive. In one maker's test each tenfold of human video added [8 to 17 points](https://www.dyna.co/dyna-2), and a million hours ended at 53% of the possible score. A little copying is still useful: one example of how to hold an object, or a motion nobody can write down. Copied policies are also faster. The best one finishes [2.92 tasks a minute](https://phail.ai/), the leading general model 0.60 and a person 1.94 (outsiders). If we ever need examples, variety counts: [32 places with 50 examples each](https://arxiv.org/abs/2410.18647) (makers).

**Can a robot know its chances before it moves?** That is the project's goal, and the evidence is poor. In two simulated studies, forecasts made before the first movement did worse than always quoting the average, or within about 5% of it. In one [real test](https://arxiv.org/abs/2605.29605) of 151 tries, the forecasts lost to each task's own average too, though the paper doesn't say when in the run they were made (all computed, [note 10](../research_notes/Ways%20to%20tackle%20robotics/10_knowing_when_it_fails.md)). After a touch it looks better. A robot that closed its hand, felt, and could let go again made lifts that held 82.0% of the time, against 71.5% without touch and [49.5%](https://arxiv.org/abs/2610.10283) when it always lifted. One lift and plain arithmetic cut the error of a guessed weight from [151.5 to 38.1 g](https://arxiv.org/abs/2608.21031) (both makers).

So the robot should state its odds twice. The number before moving keeps the goal honest, and we expect little from it on new tasks. The number after a touch, but before anything that can't be undone, is where we expect value. There is a catch: if refusals count as failures, the 82.0% becomes [59.2%](https://arxiv.org/abs/2610.10283). Asking first makes a robot more trustworthy than capable.

**Is a simulator a good prophet?** Only for simple contact, and only after real measurements. One predicted no errors at all for five versions of a piano piece, and the robot made [93, 21, 5, 1 and 0](https://arxiv.org/abs/2612.46234). In another project none of 15 robots that passed in simulation worked in reality. After a few bench tests had corrected the simulator, [73%](https://arxiv.org/abs/2611.23855) did on the two easier courses (both makers). Correcting is what pays: on another piece, the piano robot went from [245 wrong notes to 0](https://arxiv.org/abs/2612.46234) by playing, measuring and refitting. An AI agent that rebuilt three real scenes from at most 20 touches each missed 61 new pushes by a median of [14 to 20 mm](https://arxiv.org/abs/2612.45572). The cases that work are narrow: sliding blocks, first bounces, and throws with a learned correction on top, which went from [58.5 to 82.3%](https://arxiv.org/abs/1903.11239) (makers). A simulator must therefore beat a one-line formula at every rung, or lose its job as forecaster.

**Is making the surroundings easier a cheat?** It is if a person prepares every new place, because that is tuning by hand. It is a good tool if the aids are counted and then taken away one by one, since that shows which unknown causes the failures. And if the robot itself switches on the lamp or clears the table, that is a skill. We found no published test of one robot with and without markers, trays or fixtures.

**Is practice a way of its own?** No, a finishing tool. It lifts a skill that half works, in one place and one light. Use it last, on the few hard seconds of a job.

## Robots work where half a job still pays

| Area | State | Evidence |
|---|---|---|
| Factories | Works | [5 million arms](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally) at the end of 2025 (makers' federation) |
| Floors, lawns, moving goods | Works | [32.7 million](https://www.idc.com/resource-center/blog/global-home-cleaning-robot-market-2025/) cleaning robots shipped to homes in 2025 (market analyst) |
| Parcels and shelves | Works with people near | Shelf filling: [85.9%](https://arxiv.org/abs/2505.04572) of 100,000 tries, 4.8% need clean-up (makers) |
| Food factories | Works, one ingredient per station | The same company [gave up on restaurants](https://spectrum.ieee.org/amp/chef-robotics-food-robots-2668727611) (founder) |
| Surgery | Works, a surgeon steers | [12,094 systems](https://finviz.com/news/404822/intuitive-announces-third-quarter-earnings) (company) |
| Driving | Works in mapped areas | [68% fewer](https://www.iihs.org/api/datastoredocument/bibliography/2374) crashes worth reporting to police (outsiders) |
| Fruit | Not yet | [59.6%](https://europepmc.org/article/AGR/IND609400462) of strawberries picked undamaged (makers) |
| Restaurant kitchens | Hardly | [14 frying robots](https://fortune.com/2026/02/26/robot-disruption-fast-food-short-order-cook-flippy-labor-shortage/) in use, down from 17 (press) |
| Whole homes | Not yet | Steered from afar, [visit cut short](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/) (reporter's test) |
| Humanoids | Research and shows | [Under one in five](https://thenextweb.com/news/china-humanoid-robot-bubble-30-companies-failed) of China's 2026 units do real work (press) |

One question separates these best: **does the job still pay if the robot does only part of it?** A sorter that skips a parcel loses seconds. A fruit picker that misses a third sends a person down the same row again. The answer is yes for 10 of the 11 areas in wide use that we scored, and no for all 8 cases where the job hasn't paid ([note 12](../research_notes/Ways%20to%20tackle%20robotics/12_where_robots_work.md)). We scored them knowing how each ended, so this is a rule of thumb. Driving is the exception, and it took billions.

**The right proving ground for Demiurge is sorting mixed small objects on a table, with the right to skip one.** Tries are cheap, a scale or camera can judge them, and a skip costs less than a miss. It is also the one place where a success forecast has been shown to pay. Amazon let such a forecast choose which item goes where, and the rate rose about 6%, from 307.6 to 326 items an hour over 695 and 227 shelf units ([makers](https://arxiv.org/abs/2505.04572)). That forecast had learned one job on one kind of robot. We found nobody whose forecast is right for new objects after a few hundred tries.

## What this means for Demiurge

**The plan's core still holds**, and so do the [eight changes](Robot%20actuation%20and%20automation.md#what-this-means-for-demiurge) from the first report. This round adds what goes on top of the joints.

| Layer | Who does it | Ours? |
|---|---|---|
| Choose the next step, notice trouble | Rented general AI model | No, replaceable |
| Find and outline things | Ready-made seeing models | No |
| Touch: approach, press, tilt, let go | Written skills, soft fingers, local force loop | **Yes** |
| Limits on speed, force and reach | Our own controller, below the model | **Yes** |
| Odds, before moving and after touch | Physics and past tries, scored | **Yes** |
| Verdict | Switch, scale or camera rule | **Yes** |

### Rung 0: the ruler

**Build** the small engine as planned, then try it on public recordings of real motion before anything is bought. Two sets are free: [22 kinds of experiment](https://huggingface.co/datasets/InternRobotics/GAUGE-Dataset) with slides, bounces and cloth, and [570 cube tosses](https://github.com/DAIRLab/contact-nets/tree/main/data/tosses_processed). **Buy** nothing. **Leave** cloth and foam, where untuned engines mostly miss by 8 times the natural scatter or more. Watch MuJoCo, the plan's second engine: on the sliding block its solver, run inside an engine called Newton, missed by 1.95 times the scatter, and two other engines by about 0.6 ([outsiders](https://arxiv.org/abs/2608.05948)). It lets resting objects [slip slowly](https://mujoco.readthedocs.io/en/stable/computation/index.html) unless an option is switched on, so test both settings. **Measure** how the error shrinks after 1, 3 and 10 real trials. We found no published curve of that. Also check the inputs. The first set lists its ball with a bounciness of 0.58, while the ball's own recorded motion says about 0.73 (computed, [note 14](../research_notes/Ways%20to%20tackle%20robotics/14_own_calculation.md)).

This is rehearsal. The answers already exist, so it can't pass a physical rung. **What would change our mind:** if the plain average does as well as the engine at a new height, the engine stays a tool for understanding and stops forecasting.

### Rung 1: one slide, then hundreds

**Build** the ramp slides by hand first, as planned. Then build a rocker: a tray on one servo tilts, the block slides across, and the tray tilts back. Each tilt is a trial and also the reset. At one a minute that is 480 in eight hours (computed). Check that ramp and rocker give the same friction. **Buy** a camera ($52), a small computer ($45) and a switchable plug ($22), at one lab's [list prices](https://arxiv.org/abs/2607.24481). The servos are already planned for rung 2. **Leave** friction guessed from pictures alone, which is off by [22 to 55%](https://arxiv.org/abs/2609.18920) on only six test points.

**Measure** three ranges for each new pair of object and surface: one fixed range for everything, one from a photo, and one from the photo plus a single slide. **What would change our mind:** if one slide doesn't at least halve the width of the range, one touch is worth too little to build on. If the range holds on one day and fails on the next, the surface is the limit, and no camera will fix that.

### Rung 2: one joint that hears late

**Buy** nothing extra. **Build** one more test into the rig: the joint follows a moving target while its information is delayed on purpose by up to half a second. Robots create such delays themselves. One popular copied policy took up to 565 ms to react, and working ahead cut that to at most 65 ms and raised table-tennis returns from 0 to [11 of 20](https://arxiv.org/abs/2512.01031) (makers). **Leave** built-in walking rhythms and other animal shapes. **Measure** the whole delay from event to force, and how much of it our joint model can bridge. **What would change our mind:** if simply moving slower does as well in the same time, drop prediction. If the model can't look 250 ms ahead, rung 2 itself has failed.

### Rung 3: one touch, and a reflex

**Build** the first written skill here: go down until you feel something, then stop, without asking the camera. **Buy** sheet rubber. **Leave** camera-based fingertips. Two common ones tore within [35 minutes](https://arxiv.org/abs/2608.24242) of hard poking (test by the makers of a tougher coating). **Measure** peak force with a stiff tip, with a rubber pad and with the reflex. Count how often the contact check is wrong, since our ten-step sum rests on a guess for that. **What would change our mind:** if the pad does as well as the reflex, take the pad.

### Rung 4: one arm that sorts and may skip

**Buy** the small arm, [about $122 in parts](https://github.com/TheRobotStudio/SO-ARM100), and two cameras. **Borrow** the driver and the seeing. **Build** the controller with hard limits, two or three touch skills and the judge. **Leave** training our own policy.

Four rules come with a rented driver. It is replaced about every year: two models we checked were switched off [14](https://platform.claude.com/docs/en/about-claude/model-deprecations) and [16 months](https://developers.openai.com/api/docs/deprecations) after release, so every result names the version and date. Its pictures go to a supplier, so only a bare test table may be in view. And its own word never counts as a result. The same model was wrong in 28% of its "done" claims in [one outside test](https://positronic.ro/claude-opus-5-6-on-droid) and 5.0% in [another](https://arxiv.org/abs/2612.40532). Last, [one supplier's rules](https://www.anthropic.com/legal/aup) ask for a person who can stop the arm, and for limits on speed and force that don't depend on the model. We would do both with any supplier.

**Measure** success on unseen objects, the share skipped, seconds of human help, and both sets of odds. The planned pass mark, real success within 10 points of the simulated figure, is stricter than most published work shows. Copied scenes rank programs well, yet in one test three programs succeeded 100, 100 and 40% of the time in reality and [34, 64 and 0%](https://arxiv.org/abs/2606.28276) in simulation (makers). We would keep the mark and expect to miss it at first. **What would change our mind:** see the fourth experiment below.

### Rungs 5 and 6: many tasks, another body

At rung 5, **borrow** the best driver of that day and widen the objects and places in steps. **Build** skills for changing the scene, such as fetching a tray. **Leave** large data collection. **Measure** help per hour together with the number of kinds of task, because one can hide the other. **What would change our mind:** if the rented model does as well without our touch skills on unseen contact tasks, the skills aren't general. Then the measuring method is what we have to offer.

At rung 6, start small and early. A joint locked by software is a new body, and it costs nothing. A damaged six-legged robot found a new way to walk in a median of 66 seconds and [8 tries](https://arxiv.org/abs/1407.3501) (makers). Code itself travels badly. Unchanged programs worked on a similar arm for 5 of 8 tasks and on a different two-armed robot for [none](https://arxiv.org/abs/2611.31894) (makers). What carried over was the tested model of the scene and the test of success. **Buy** and **leave** as in the first report.

### Four experiments instead of thirteen

The notes propose about thirteen small experiments. Most share a rig, so we merged them.

| Experiment | What it settles | Cost (estimates) | We drop the idea if |
|---|---|---|---|
| **1. Public recordings** (rung 0) | Whether physics fitted on 1 to 10 trials beats an average and a formula | $0, one week | An average does as well. Or, after three rounds, its ranges hold only when over three times wider than the natural scatter |
| **2. The rocker** (rung 1) | Whether a rig can run alone, and what a photo and one touch are worth | $220 to $250, two weeks | The rig needs help more than once in 100 trials. Sight: no narrower than one fixed range. One touch: not twice as narrow as sight |
| **3. The late joint** (rungs 2 and 3) | Prediction across delay, reflex against rubber pad | Under $150, one week, same servos | Moving slower does as well. The pad does as well |
| **4. The sorting table** (rung 4) | Driver, touch skill, odds after touch, a cheap fingertip | About $400, two to three weeks | See below |

**Experiment 2** uses 20 objects on two surfaces, so 40 pairs. Each gets one slide to learn from and five to test, some on another day: 240 in all. A range that truly holds 90% catches at least 33 of the 40 with 96% probability (computed). First a person plants 20 faults, such as a missing block or a nudged camera. If the rig misses more than one, nothing it says counts.

**Experiment 4** has three parts on one arm:

1. **600 grasps**, 400 to learn from and 200 on objects never seen. After closing the fingers the robot states its odds, then always lifts, so every forecast gets checked. Drop odds after touch if they are less than 10 points better than always guessing the commoner outcome. Drop the skip if refusing the worst quarter lifts the rest by less than 5 points. Drop the fingertip if it adds less than 5 points over the motor's own current.
2. **60 simple jobs** with the rented driver, with sealed odds before each. Drop it as driver under 30 successes, or above $2 a try. Drop its odds if they don't beat the plain average.
3. **One tight-fit job, 50 starts per variant**, the same starts for all: plain pushing, a written touch skill, and the skill with soft fingers. A person picks the starts. Drop the skill if it gains less than 20 points or stays under 70%. Fifty tries show 30 points reliably and 20 only roughly.

That is roughly 20 to 30 hours beside the arm (estimate). **If only one experiment gets done, do the second.** It is cheap, it needs no arm, and it tests the project's central claim.

### Eight proposed changes to the plan

These continue the first report's eight. All are proposals, and pass marks change only with the owner's word.

9. **Say when "beforehand" is.** Each try gets two sealed forecasts: before moving, and after the first touch but before a step that can't be undone. The goal keeps its wording, and both numbers are published.
10. **A range must also be useful.** At rungs 1 to 3, report its width beside the average, the formula and the nearest earlier trial. A range that holds but is no narrower is recorded as "true but empty". Whether that counts as a pass is the owner's decision.
11. **Add a self-resetting rig from rung 1.** The agent that proposes, the rig that moves and the script that scores can't change each other's files. Once the rig is trusted, test with 200 trials and a bar of 170. A range that truly holds only 80% passes the present 16 of 20 in 63% of cases, and would pass 170 of 200 in 4% (computed).
12. **Make touching a skill at rung 3**, with a reflex and a soft pad, and test delay at rung 2.
13. **Write down the layers.** Rented driver on top, our limits and touch skills below, a sensor as judge. Name the model's version and date, and show it only a bare table.
14. **Turn rung 4 into sorting with a skip.** Start with the known object, then use at least 10 unseen ones. Report success together with the share skipped and the seconds of human help. Begin with lamp, mat, markers and tray, and take them away one at a time.
15. **Add a list of what we don't do:** collect training data as the main road, build a hand, train a large model, run swarms. Reopen an item when an outside test shows it beating the borrowed driver on tasks it hasn't seen.
16. **Start rung 6 with a locked joint on the rung 4 arm.** Lock three joints in turn, with 20 tries each. The robot gets at most ten free movements to find out what changed, then commits its odds. "I can't do this any more" is a valid answer.

## What we don't know

Search services refused many requests during this round, so "we found nobody" is weak evidence throughout. That includes the claim that nobody scores a robot's odds before each real try at new tasks. One [piano-playing robot](https://arxiv.org/abs/2612.46234) comes close: its simulator's guess was recorded before each run, as a single number without a range.

| Question | What the sources say |
|---|---|
| How good is a cheap arm? | From [7 of 180](https://arxiv.org/abs/2610.23479) in a usage log and [4 of 15](https://arxiv.org/abs/2610.27350) to [120 of 150](https://arxiv.org/abs/2612.42946). The best trained model in a larger test got [47.6%](https://arxiv.org/abs/2607.24481) |
| Does practice carry over to other labs? | [100%](https://arxiv.org/abs/2410.21845) at the makers, [14%](https://arxiv.org/abs/2612.26856) and [5.5 of 30](https://arxiv.org/abs/2605.25477) at rivals, who have a reason to make it look weak |
| Written plan or copied policy? | The outside team's scenes favour the plan, [42 to 27 of 75](https://arxiv.org/abs/2603.09971). On simple one-step jobs the copied policy did slightly better, 27 to 22 of 40 (partly simulated) |
| Does touch need a fast loop? | One test scored 0.95 with it and [0.39 to 0.41](https://arxiv.org/abs/2503.02881) with touch in a slow program. A larger one found touch itself worth 23 points and its speed [only 5](https://arxiv.org/abs/2606.17055) (both makers) |
| Is human video better than robot data? | [Better from 500 hours on](https://arxiv.org/abs/2611.06817), says one maker. [No gain before varied robot data](https://arxiv.org/abs/2512.22414), says another |
| Are stated odds true? | Hardly anyone checks. In one test, grasps scored above 0.95 held in [77 of 89](https://arxiv.org/abs/2610.10283) cases, or 86.5% |
| Will the drivers keep improving? | The best score on one board rose to [87.6%](https://phail.ai/) by 30 December. The record covers about six months |

**What rests on the makers alone:** the force tools, the yielding arm, slip sensing, prediction across delay, the piano robot, the corrected robot simulator, the refusing hand, the cheap-arm results of 120 of 150 and 73 of 80, and every result for practice except the rivals' reruns. Many rest on 10 to 60 tries per condition. **Read only as an abstract or database entry:** the pepper and strawberry harvests. **Press, companies or trade bodies:** most counts of robots in use, the restaurant and humanoid figures, and Waymo's funding.

**Weak spots in the outside tests.** The board behind our choice of driver belongs to one company that sells evaluations, and no second group has repeated it. Its tasks suit a two-finger gripper, and its research arm costs far more than ours will.

**Weak spots in our own work.** The areas were scored with hindsight. The ten-step sum uses guessed rates. The scale of failures removed inherits every bias of the papers behind it. Costs marked as estimates come without quotes, and nobody has built our rigs.

## Conclusion

The first report ended with one joint and the question of how well it can be predicted. This one moves the question to the fingertip. Rented models are taking over the deciding, faster than a small team could follow. They still stop where something must be felt, and they can't be trusted to say whether they succeeded. Both gaps are cheap to work on.

There is also something worth sharing. The small projects that spread in robotics each removed one cost for everyone else. A low-cost rig that anyone can build, with every forecast sealed before the try and every result published, would let people ask a robot how sure it is and check the answer. We found nobody offering that yet.
