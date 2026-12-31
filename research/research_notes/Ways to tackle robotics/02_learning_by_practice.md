# Learning by practice: reinforcement learning in simulation and on the real robot

*Note 02, 2026-12-31.*

**The answer in short.** Practice beats copying at one thing: turning a skill that half works into one that works nearly always, and faster, in a narrow setting. That costs tens of minutes to a few hours of robot time per skill, almost always with a person nearby. Practice in simulation is the best known way to make legs walk, and by 2026 it also works for simple picking on a $150 arm. We found no published case where one robot practising alone became generally capable. One small robot running day and night is a sound way to polish a few reversible skills, and an even better way to measure them. It isn't a way to general robotics by itself.

**Words used here**

- *Reinforcement learning (RL)*: trying, scoring each try, and doing more of what scored well. The score is the *reward*.
- *Policy*: the program that turns what the robot senses into motion.
- *Copying* (imitation, behaviour cloning): learning from human demonstrations.
- *Residual*: a small learned correction added to a policy that already half works.
- *VLA*: a large policy pretrained on many robots' data that takes pictures and words and gives motions.
- *Reset*: putting the scene back so the next try can start.
- *Sim-to-real*: training in a simulator, then running on the real machine. *Zero-shot* means without further real training.

**Labels.** Unless marked otherwise, every result below is real-world and was **tested by the people who built the method**. The few outside tests are marked *independent*. Ranges marked "computed" are our own 95% Wilson intervals from the published counts.

---

## 1. Why did walking fall to simulation while handling objects mostly didn't?

### Takeaway

Walking meets one kind of contact, is easy to score, and forgives errors because balance feedback corrects them many times a second. Handling objects meets endless shapes and contacts, is hard to score, and a millimetre can decide the outcome. The gap is closing for simple grasps and rigid insertion. It is still wide where force and timing matter.

### Cited Findings

**The general explanation**

- A 2024 survey of real-world successes finds that the mature solutions mostly trained in simulation and transferred without real practice. It says this works well for locomotion because the dynamics are "relatively stable and easy to simulate" and dense rewards can be designed. It works for manipulation where a dense reward can be written in advance (grasping, assembly, in-hand turning), and less for diverse tasks — [Tang et al. survey](https://arxiv.org/pdf/2408.03539)

**Walking**

- Training takes under 4 minutes for flat ground and 20 minutes for rough ground on one graphics card, in simulation, then transfers to the real robot — [Rudin et al. 2021](https://arxiv.org/pdf/2109.11978)
- Two four-legged robots ran four 60-minute missions in the DARPA underground competition with a controller trained only in simulation, and it did not fail once — [Lee et al. 2020](https://arxiv.org/pdf/2010.11251)
- A later version finished a 2.2 km mountain hike with 120 m of climb without a fall. The authors report zero falls in all their deployments — [Miki et al. 2022](https://arxiv.org/pdf/2201.08117)

**Turning things in the hand**

- OpenAI's hand completed a hard Rubik's cube scramble in 2 of 10 tries and half of it in 6 of 10, using a cube with built-in sensors for its face angles. With cameras only, it was 0 of 10 and 2 of 10. This cost about 13,000 years of simulated experience — [OpenAI 2019](https://arxiv.org/pdf/1910.07113)
- NVIDIA's cheaper hand averaged 27.8 cube turns in a row before a drop, with a spread of ±19 over 10 trials, after 60 hours of training with 8 graphics cards — [DeXtreme](https://arxiv.org/pdf/2210.13702)
- A setup under $5,000 turned known objects to within 0.4 rad in 81% of tries and unknown ones in 45%. A duck shape was dropped 56% of the time in reality and about 20% in simulation — [Visual Dexterity](https://arxiv.org/pdf/2211.11744)
- For ten pen-spinning tasks, transfer from simulation gave **0% success even after calibrating motors, delays and contact**. Fixing the simulator with real data, then real practice, reached 98% (50 trials per task). It took about 2,400 real tries per task. Without the simulator repair, even 6,400 tries reached only 93% — [RoboPSer, November 2026](https://arxiv.org/pdf/2611.41908)

**Assembly**

- Peg, gear and connector insertion trained in simulation: 83 to 99% success over 600 real trials — [IndustReal](https://arxiv.org/pdf/2305.17110)
- 20 different two-part assemblies: 86.5% over 200 real trials, with about 80% or more in simulation — [AutoMate](https://arxiv.org/pdf/2407.08028)

**Grasping and simple picking**

- Google's grasping policy trained only in simulation got 70% on unseen objects. With 5,000 real grasps on top it got 91%. The version trained on 580,000 real grasps alone got 87% — [RCAN](https://arxiv.org/pdf/1812.07252)
- The most relevant result for a small team: on an **SO-101 hobby arm**, camera policies trained for 15 minutes on one RTX 3090 solved eight tasks in **73 of 80 real tries** (91%; computed range 83 to 96%). Reaching and lifting scored 9 or 10 of 10, stacking a can 6 of 10 — [Squint, 2026](https://arxiv.org/pdf/2602.21203)
- *Independent counter-example.* Hobbyists trained the same arm for 16 hours in another simulator, and the direct transfer "was a disaster". They name colours, shadows, camera mounting and calibration as causes — [team blog, 2026](https://indraneelpatil.github.io/blog/2026/hil-serl)

### Inferences

- Sim-to-real success is decided by how carefully the camera, motors and delays are matched, not by the robot's price. Squint and the hobbyists used the same arm and got opposite results.
- Simulated practice first and a small amount of real practice after is the pattern in the strongest results (RCAN, RoboPSer). It cut Google's real grasps by 99%.
- Success rates hide the difference in kind. A walker gets dozens of small corrections per step. An insertion often gets one decisive contact.

### Gaps

- Nobody we found measured walking and handling with the same method, robot budget and error definition. The explanation above is expert judgment, not an experiment.
- We found no independent test of a sim-trained manipulation policy at a scale of hundreds of trials.

---

## 2. Learning directly on the real robot: minutes, success and human help

### Takeaway

With a decent starting policy, 15 to 120 minutes of real practice typically lifts a narrow skill from 20–60% to 60–100%. The catch is in the setup: a person usually labels success, resets the scene or takes over the controls. The claims also don't agree across papers. The same method scores 100% in its authors' hands and 14% in someone else's.

### Cited Findings

| Method | Real practice | From → to | Human help | Tries |
|---|---|---|---|---|
| [HIL-SERL](https://arxiv.org/pdf/2410.21845) (2024) | 1 to 2.5 h per task, 6 h for a timing belt | copying with equal data 49.7% → 100% | 20 to 30 demonstrations, then live corrections | 100 per task |
| [RL-100](https://arxiv.org/pdf/2510.14830) (2025) | about 12 h per task | → 1,000 of 1,000 over eight tasks | 12.5 h of demonstrations in total. An operator scored every try on all tasks but one | 1,000 |
| [π\*0.6](https://arxiv.org/pdf/2511.14759) (2025) | hundreds to about 1,900 tries per task | failures about halved. One stubborn failure removed: 97% | Human scores, some corrections | not one number |
| [RL Token](https://arxiv.org/pdf/2604.23073) (2026) | 15 min to 5 h | 20% → 65% on driving a screw | 1 to 10 h of demonstrations. A person scores each try | 50 per task |
| [EXPO-FT](https://arxiv.org/pdf/2605.25477) (2026) | 19 min on average | average 63% → 100% | 10 to 40 demonstrations, live corrections, some manual resets | 30 per task (computed range 89 to 100%) |
| [ResFiT](https://arxiv.org/pdf/2509.19301) (2025) | 15 min and 76 min | 14% → 64% and 23% → 64% | About 1,000 demonstrations | Blind A/B test, count not found |
| [PARTS](https://arxiv.org/pdf/2609.21788) (2026) | 17 to 29 min on two tasks | 50% → 95% (cable), about 10% → 40% (earbuds) | No corrections. Person checks some labels and resets | 20 per task |
| [AutoSERL](https://arxiv.org/pdf/2607.01651) (2026) | 8 to 45 min | → 50 of 50 on six tasks | **One demonstration**, then automatic nudges back to it | 50, **but the scene never varied** |
| [Learning while deploying](https://arxiv.org/pdf/2605.00416) (2026) | 60 robot hours on 16 two-armed robots, in 4 h | → 95% average over eight tasks | Demonstrations, optional corrections, human scorers | not one number |

**What makes it work or fail**

- Starting from nothing doesn't work for contact tasks. HIL-SERL without demonstrations or corrections scored **0% on all three tasks tested**. With demonstrations but no live corrections it averaged 49% — [HIL-SERL](https://arxiv.org/pdf/2410.21845)
- An older residual method shows the simple case. A hand-written controller plus a learned correction reached 15 of 20 insertions when blocks were tilted. The controller alone got 2 of 20. It took under 3 hours — [Johannink et al. 2018](https://arxiv.org/pdf/1812.03201)
- Practise the hard 3 to 15 seconds, not the whole job. PARTS trained only on the failing step and beat three full-task methods given the same robot time — [PARTS](https://arxiv.org/pdf/2609.21788)
- Walking can be learned from nothing on the real robot: 20 minutes on several terrains — [A Walk in the Park](https://arxiv.org/pdf/2208.07860), about 2 hours and 400 tries on an older one — [Haarnoja et al.](https://arxiv.org/pdf/1812.11103), and 1 hour including getting up — [DayDreamer](https://arxiv.org/pdf/2206.14176)

**Evidence against**

- Other groups who reran HIL-SERL got **14% on average** across five precise tasks (10 tries each) — [GigaBrain-R0](https://arxiv.org/pdf/2612.26856), and **5.5 of 30** when the starting positions varied widely — [EXPO-FT](https://arxiv.org/pdf/2605.25477). EXPO-FT in turn scored 30 of 30 in its own paper and fell *below* its starting policy in [PARTS](https://arxiv.org/pdf/2609.21788)
- Shifting the room lighting by 60% of the test's scale cut HIL-SERL to 43%, 50%, 33% and 13% on four tasks (60 tries each) — [RoHIL](https://arxiv.org/pdf/2605.19924)
- *Independent, one task, no success count.* A hobby team got a working pick on an SO-101 after about **40 minutes** of real practice with a very small allowed workspace, and a slightly general one after 2 hours. Their conclusion: two hours of demonstrations and copying would have given similar performance — [team blog](https://indraneelpatil.github.io/blog/2026/hil-serl)
- An independent test bench ranks a person steering the arm at 95.6% and the best program at 81.1%. Every program stays at or below 37% on multi-step tasks after the paper's correction for task difficulty (raw, the best got 7 of 18) — [PhAIL](https://arxiv.org/pdf/2612.16633). The policies above weren't in it.

### Inferences

- Practice removes the last errors, and copying gives the start. With equal numbers of tries and corrections, HIL-SERL's comparison (100% against 49.7%) is the cleanest evidence that practice adds something copying doesn't.
- "100%" means "in this spot, with this light". 30 of 30 is compatible with a true rate of 89%.
- Every paper beats every other paper on its own tasks. Treat the ranking of methods as unknown and the size of the effect as "large but local".

### Gaps

- No independent lab has compared these methods under one protocol.
- Human time is rarely reported. "Minutes of robot data" usually leaves out resets, pauses and tuning.

---

## 3. Practice without a person

### Takeaway

Robots have practised alone for a day or two at a stretch, and Google's arms collected data for months. What stops them is objects landing where the robot can't get them back, then hot motors. The best published rate on a small setup is about one human touch every 5 to 8 hours. Learning runs are often closer to one per hour, or worse.

### Cited Findings

| Run | Length | Human touches | Result | What broke |
|---|---|---|---|---|
| [Google arm farm](https://arxiv.org/pdf/1603.02199) (2016) | 2 months, 6 to 14 arms, over 800,000 grasps | Swapping objects, switching on | Failure rate 10 to 18% against 33 to 51% for a hand-designed method | Fingers wore unevenly |
| [QT-Opt](https://arxiv.org/pdf/1806.10293) (2018) | 4 months, 7 arms, about 800 robot hours, 580,000 grasps | Objects changed every 4 h by day, **unattended at night and on weekends** | 96% on unseen objects | not reported |
| [MT-Opt](https://arxiv.org/pdf/2104.08212) (2021) | 16 months, 7 arms, nearly 800,000 tries | Motorised bin resets itself, run around the clock | 12 tasks, mean 58%, plain lifting 89% | not reported |
| [Google waste sorting](https://arxiv.org/pdf/2305.03270) (2023) | 24 months, 23 mobile robots, 9,527 robot hours | not checked. People scored the tries | 84% of objects sorted correctly | not reported |
| [Hand on an arm](https://arxiv.org/pdf/2104.11203) (2021) | **over 60 h uninterrupted** | None reported | About 70% on turning an object in the hand | Joints replaceable, over 100 h without breakage claimed |
| [Room-tidying robot](https://arxiv.org/pdf/2107.13545) (2021) | 40 to 60 h | Battery every 5 h | Learned to clear a room | Objects stuck in corners |
| [MEDAL++](https://arxiv.org/pdf/2303.01488) (2023) | 10 to 30 h per task | About one reset per hour | 30 to 70 points better than copying | not checked |
| [AutoEval](https://arxiv.org/pdf/2503.24278) (2025, testing, not learning) | 24 h, about 850 tries, and about 200 h over two months | **3 in 24 h** | Scores match human-run tests | **Motors overheated after about 8 h**, then scores drifted |
| [Tether](https://arxiv.org/pdf/2603.03278) (2026) | 26 h in four sessions, 1,946 tries | **5, or one per 5.2 h** | 1,085 successes, used to train good policies | A bowl flipped upside down |
| [FIND](https://arxiv.org/pdf/2609.32069) (2026) | 6 h, 456 tries. **Longest stretch alone: 48 min** | 30 | 55% → 71.9% over eight tasks | 21 objects dropped badly, 7 jammed together, 2 out of reach |
| [REPEAT](https://arxiv.org/pdf/2612.30665) (Siemens, December 2026) | 700 tries on a self-resetting rig | 52 | 80% → 94% | Every failed try needs a person |
| [Agents exploring](https://arxiv.org/pdf/2611.06768) (2026) | 240 h on one task | Agent on its own | **Ethernet plug: never solved in ten days.** With online help, about 15 more hours | Fine alignment |

**How they reset**

- *Undo pairs.* FIND never resets. It looks at the scene, picks a task that is possible from there, and prefers tasks it is bad at. All eight tasks are reversible by design.
- *Mechanics.* REPEAT builds the reset into the fixture and calls failures needing a person "an unavoidable consequence of physical entropy".
- *A string.* One study tied a string to an oven mitt so the robot could pull it back. Its rule: if the reset fails even 1% of the time, a person has to watch. The mitt also softened with use, and success sagged over a day of several hundred tries — [So You Think You Can Scale Up](https://arxiv.org/pdf/2411.01813)
- *An AI agent.* It reset correctly in 90 to 95% of cases, but each reset took 225 to 429 seconds — [GigaBrain-R0](https://arxiv.org/pdf/2612.26856)

**Self-play**

- DeepMind built a table tennis setup with automatic ball return that could run for long periods. Two robots learned long cooperative rallies in a few hours of real play. Competitive self-play then got stuck: one robot hit an easy winner, the other never learned to return it, and new shots displaced old ones — [IEEE Spectrum, by the researchers](https://spectrum.ieee.org/deepmind-table-tennis-robots)

**Company claims, not results**

- Dyna: 24 hours of napkin folding, over 700 napkins, 99.4%, no human help — [trade press](https://roboticsandautomationnews.com/2025/05/01/dyna-robotics-unveils-breakthrough-in-robust-real-world-embodied-ai/90152). It also says its earlier models became unstable after an hour or two.
- Figure: more than 24 hours of livestreamed parcel sorting, three humanoids taking turns, "zero failures". An outside professor saw parcels placed the wrong way round and one knocked off the belt — [report](https://humanoid.guide/figure-ai-humanoids-demonstrate-24-hour-sorting-in-livestream/)

**The strongest argument against**

- Over 10,000 real test runs and 100 hours of autonomous collection, retraining on the robot's own successes gave about 10% improvement. Spending the same total effort on a few more demonstrations was better. The authors call it "a negative result" — [So You Think You Can Scale Up](https://arxiv.org/pdf/2411.01813). It tested copying one's own successes, not RL proper.

### Inferences

- A single arm manages **about 850 to 3,300 tries a day** (AutoEval 850, Tether 1,946 ÷ 26 × 24 ≈ 1,800, MT-Opt's own figure 3,300 at 25 seconds each). That is a full day's best. Over its 16 months, MT-Opt averaged only about 240 a day per arm (800,000 ÷ 480 days ÷ 7). A narrow skill that needs 130 to 1,000 tries is then one or two days' work. A skill as broad as QT-Opt's grasping needed 580,000, or **half a year to two years for one arm** (580,000 ÷ 3,300 ≈ 176 days, ÷ 850 ≈ 680 days). One robot can polish. It can't gather breadth.
- Practice alone gets easier as the policy improves, because successes reset themselves and failures don't. So reach about 80% another way first.
- The longest runs are old, big and simple (bins with sloped walls), and the recent clever ones are short. Dull mechanical design has done more for autonomy than better learning.

### Gaps

- We found no published learning run of weeks on **one** arm without a person.
- Papers rarely say what broke or how long repair took. QT-Opt and MT-Opt don't in the parts we read.

---

## 4. Where do rewards come from, and how often are the judges wrong?

### Takeaway

Three sources work: a sensor or rule, a small classifier trained per task, and since 2026 a large vision model comparing before and after pictures. On clear tasks the best judges are now wrong 0 to 5% of the time. On subtle, brief or hidden events they are still wrong often enough to teach cheating, and it matters most when real success is rare.

### Cited Findings

**Small trained judges**

- MT-Opt's twelve detectors, tested on a robot they had not seen: 0 to 2% false successes and 0 to 10% missed successes — [MT-Opt](https://arxiv.org/pdf/2104.08212)
- For a folded sock, hand-written rules were wrong about 20% of the time in each direction. A trained classifier still erred about 15% — [So You Think You Can Scale Up](https://arxiv.org/pdf/2411.01813)

**Large vision models judging finished tries**

- Before and after pictures, 100 cases: 95 to 100% correct for five models — [FIND](https://arxiv.org/pdf/2609.32069)
- Six precise tasks: 97.75 to 100% correct, 0 to 2.5% false successes, 12 to 16 seconds per verdict — [GigaBrain-R0](https://arxiv.org/pdf/2612.26856)
- All 1,946 tries of a real 26-hour run checked by hand: 98.4% of the "successes" were real, and 10% of real successes were missed — [Tether](https://arxiv.org/pdf/2603.03278). This is the best evidence, because the judge met what a real run produces.

**Large vision models scoring progress**

- On a 1-to-5 scale, the best of 22 models is off by 0.67 points on average, and general models by 0.7 to 1.0 or more — [RoboReward](https://arxiv.org/pdf/2601.00675)
- What that does to learning (20 tries each): with a **human** judge, a pick-and-place policy went from 5% to 75%. With the best trained judge it reached 50%. With a strong general model it reached **10%** — [RoboReward](https://arxiv.org/pdf/2601.00675)
- When general models are the only teacher, they fail mainly because the robot finds motions that *look* like progress. Imagined success was the main error in 35 to 42% of cases reviewed, against 9% for a model trained for the job (40 tasks, mostly in simulation) — [SOLE-R1](https://arxiv.org/pdf/2603.28730)
- For "hit the enter key", several existing judges scored pressing the wrong key as a success, because the change on the screen was gone by the last picture — [D&A](https://arxiv.org/pdf/2611.03622)

### Inferences

- **A 2% false-success rate is harmless for a good policy and poison for a bad one.** If the robot truly succeeds in 2% of tries and the judge has 2.5% false successes, only about 44% of its "successes" are real. At 50% true success, 97% are (computed, assuming the judge finds 95% of real successes). This is one more reason not to start from nothing.
- For a small rig, a switch, a scale or a light barrier is a better judge than any model, and costs a few dollars. It also measures how wrong the camera judge is.
- Judging what happened is close to solved for visible end states. Judging how well it is going isn't.

### Gaps

- We found no long unattended run that reports judge errors over time, for example as lighting changes at night.

---

## 5. Curiosity, play and open-ended learning

### Takeaway

Curiosity in the strict sense (rewarding novelty or surprise) has produced nice short experiments on real robots and no lasting real-world capability that we could find. Two relatives look better: play that starts from a few human examples, and choosing the experiment that would teach the robot's own model the most.

### Cited Findings

- An early line from France had a small 3D-printed robot set itself goals. It discovered that joysticks move a second robot, which moves a ball. Six copies ran in parallel. It measures how much was explored, not useful skill — [goal exploration study, JMLR 2022](https://arxiv.org/pdf/1708.02190)
- A robot in a play kitchen that sought changes in the scene and surprise in its own model touched useful objects more often in 100 to 150 tries than the alternatives. It is a short run on six tasks — [ALAN, 2023](https://arxiv.org/pdf/2302.06604)
- **Play from human examples.** Fifteen minutes or so of goal-free human play trained a hand to go on playing alone. Five hours of that taught a prediction model, and planning with it turned a real cube to within 0.6 rad in 90% of tries. **Most of the gain came in the first two hours.** Random motion reached 11% — [PlayPolicy, October 2026](https://arxiv.org/pdf/2610.22340)
- **Choosing the most informative experiment.** Given a pool table and no resets, an AI agent built a simulation, then chose the shots its simulation explained worst. After 30 shots its error on unseen shots was 0.91 cm, against 3.2 cm for the best baseline. That is measured in a simulated stand-in for reality. For the real table the paper gives no number, and it admits that small ball flaws defeated the model and that the agent needed prodding — [CUE, November 2026](https://arxiv.org/pdf/2611.02691)
- Skills an AI agent collected by playing in simulation raised real success from 24 of 80 to 31 of 80 — [playful agents, 2026](https://arxiv.org/pdf/2606.19419). The two ranges overlap (computed: 21 to 41% and 29 to 50%), so this is weak.

### Inferences

- Surprise alone leads a robot to noisy or breakable things. Play that copies the *manner* of human play keeps contacts gentle and useful.
- CUE is almost exactly Demiurge's loop of predict, act, measure and correct, with the machine choosing the next measurement. It hasn't been proven on a real table yet. That is an opening.

### Gaps

- We found no real-robot curiosity result that was still improving after days, and none that others reproduced.

---

## 6. Wear, damage and safety on cheap hardware

### Takeaway

Cheap robots do survive thousands of hours if parts can be swapped, but not without a steady trickle of broken motors, loose screws and heat pauses. Wear also changes the robot under the learner's feet. Data for the hobby servos a small team would use don't exist in public.

### Cited Findings

- **The best wear record:** a $3,500 hand and a $4,200 walker built for learning logged about 14,000 hours at two sites in 12 months, and **29 motors broke**. That includes early versions. Loose screws from repeated knocks were the main chore — [ROBEL, 2019](https://arxiv.org/pdf/1909.11639)
- A sub-$3,500 arm overheated after about 8 hours of testing. The fix was 20 minutes of rest every 6 hours, plus limits on motor current and automatic restarts. After about 200 hours it showed only light scratches — [AutoEval](https://arxiv.org/pdf/2503.24278)
- A dexterous hand needed 30 minutes of rest for every 30 minutes of pen spinning, and tries were capped to limit wear — [RoboPSer](https://arxiv.org/pdf/2611.41908)
- **Wear changes results:** worn fingers cost Google's grasping policy 5% success after as few as 800 grasps. A walking policy can stop working within weeks as the robot changes. Ceiling lights that switched off at night spoiled data — [Google's lessons learned](https://arxiv.org/pdf/2102.02915)
- The same paper says exploration causes jerky motion, severe motor wear and damaging falls. The usual answers are force limits, a small safe workspace and smooth commands.
- Predicting trouble helps. A model that foresees failures and switches to a recovery motion cut failures needing a person by 73% in real practice — [Failure-Aware RL, 2026](https://arxiv.org/pdf/2601.07821)
- Hobbyists on the SO-101 found that untrained exploration "almost never" earned a reward and feared the robot would break first. A tight box around the task solved most of it — [team blog](https://indraneelpatil.github.io/blog/2026/hil-serl)

### Inferences

- ROBEL's record works out at about one broken motor per 480 robot hours (14,000 ÷ 29). Running day and night is about 720 hours a month, so expect **one to two dead motors a month** on a similar machine. That is a planning guess: the motors, loads and joint counts differ from a hobby arm.
- Spare servos and a heat log are part of the experiment, not an extra.
- Wear means a policy or a fitted model has a shelf life. A fixed test motion every hour would show the drift, and is itself useful data for the ladder's motor rung.

### Gaps

- No measured lifetime for the servos used in SO-101 arms. We searched and found forum posts only.
- Nothing on fire or electrical risk of cheap arms left running unattended. It should be treated as unknown, with a cut-off on current and temperature.

---

## Verdict for Demiurge

**1. What it gives that the others don't.** It takes a skill from "usually" to "nearly always", including the timing and force that a demonstration can't show. It is also the only approach where the robot produces its own hundreds of honest tries, which is what a claim about its own success rate needs.

**2. Best proof in the real world.** There is no strong independent proof. The makers' best is RL-100: 1,000 successes in 1,000 tries over eight tasks (computed: at least 99.6%), from 12.5 hours of demonstrations and about 85 hours of robot time, with people scoring nearly every try during practice — [RL-100](https://arxiv.org/pdf/2510.14830). The fairest comparison is HIL-SERL: 100% against 49.7% for copying with equal data, 100 tries per task — [HIL-SERL](https://arxiv.org/pdf/2410.21845). For walking, it is four one-hour competition missions without a failure — [Lee et al.](https://arxiv.org/pdf/2010.11251).

**3. Where it breaks.** Outside the spot where it practised. A strong change in lighting took HIL-SERL down to between 13 and 50% — [RoHIL](https://arxiv.org/pdf/2605.19924). Wide starting positions took it to 5.5 of 30 — [EXPO-FT](https://arxiv.org/pdf/2605.25477). From nothing, on contact tasks, it scores 0%. Alone, it managed 48 minutes at best in one 2026 system built for exactly that — [FIND](https://arxiv.org/pdf/2609.32069).

**4. What it costs.**

| | Leaders | A small team |
|---|---|---|
| Robots | 7 arms for 16 months ([MT-Opt](https://arxiv.org/pdf/2104.08212)), 23 mobile robots for 24 months ([waste sorting](https://arxiv.org/pdf/2305.03270)), 16 two-armed robots ([2026 fleet](https://arxiv.org/pdf/2605.00416)) | One SO-101 arm, about $150 for the working arm in mid-2026 ([ArmnetBench](https://arxiv.org/pdf/2607.24481)), plus spare servos and a rig |
| Hours | 60 to 9,500 robot hours | 15 minutes in simulation, then 1 to 50 real hours per skill |
| Computing | From one card to 13,000 simulated years | One gaming graphics card. HIL-SERL and FIND each used a single RTX 4090, Squint an RTX 3090 |
| People | Operators, scorers, technicians | About one evening per task for demonstrations and the rig, then a touch every 1 to 8 hours |

The small-team column is an estimate from the runs above.

**5. What a small team could do that large labs neglect.**

- **Announce the odds before each try, and be scored on it.** None of the papers we opened commits a predicted success rate before practice and checks it after. A robot that runs 850 or more tries a day can test its own confidence far more cheaply than people can. Siemens works out that telling 90% from 95% takes about 432 tries per policy — [REPEAT](https://arxiv.org/pdf/2612.30665). That is about half a day for an unattended arm.
- **Publish what broke.** An honest log of heat, wear and stoppages on a cheap arm over 200 hours would be new.
- **Let the robot pick the most informative next measurement** on real hardware, with a number at the end. CUE stopped short of that.

**6. The smallest experiment.** *Two weeks, under about $400 with one arm. Fits between rungs 3 and 4 of the ladder. Prices other than the arm are estimates.*

- *Rig.* An arm drops a small block or ball into a hole. A sloped tray brings it back within reach every time, including after most misses. A switch or scale under the hole is the judge. A camera judge runs beside it, only to be scored. Current, temperature and workspace limits cut the power.
- *Start.* A policy trained in simulation, or a hand-written motion, that works in roughly half of the tries. Commit a predicted success rate with a range.
- *Run.* First 20 tries watched, then 8 hours, then 48 hours. Every hour, a fixed test motion to track wear. Practise only the last few seconds before the hole, with a small learned correction.
- *Compare.* Give the same number of human hours to extra demonstrations and copying. Test both with 200 tries in random order, and once more with different lighting.

**Drop unattended practice if any of these holds:** more than one human touch per 2 hours after the first week of fixes; less than 15 points gained after 24 hours of practice; copying with equal human time does as well; or more than two servos die within 100 hours. Even then the rig stays useful for measuring.

**7. Borrow.** Practise in simulation first, then polish single hard steps for an hour or so on the real robot, and build the self-resetting rig mainly as a measuring machine. It isn't a bet on its own, because nothing published shows practice by one robot growing into general skill. *How sure:* high that it polishes narrow skills, medium that a cheap arm can run a day or two alone, high that one lonely robot won't reach generality this way.
