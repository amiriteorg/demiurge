# What is really holding general-purpose robotics back (end of 2026)

Current to 31 December 2026. Written from a sceptic's position, with measurements preferred over opinions.

**How each number is labelled**

- **[IND]** measured by someone who did not build the thing being tested. Funding or commercial interests are noted.
- **[MAKER]** the builder's own number, whether in a blog or in a paper. Peer review does not make it independent.
- **[CALC]** computed here from cited numbers.
- **[EST]** an estimate or opinion by the cited source.
- **Real** or **simulated** is stated wherever it is not obvious.

**Limits of this research**

- The shared web-search quota ran out early. After that, only pages with known addresses could be opened. Statements of the form "I found none" are therefore weak evidence of absence, especially for humanoid pilots, home robots, economics and surgical robots.
- Physical Intelligence's site refused every request (HTTP 429). Its π1 numbers come from secondary coverage. Its π0.5, π*0.6 and π0.7 numbers come from the papers on arXiv.

**Short answer.** On fixed arms, the robot body is not the first limit. A person driving the same arm finishes almost everything that the best autonomous policy still fails, and the fastest policies already move faster than that person. The gap between a teleoperated robot and bare hands is large (about 3 to 40 times). In the two studies that separate the causes, more of it comes from the control interface than from the gripper. The first limit is unattended reliability. Close behind is the fact that nobody can say in advance when a robot will fail.

## 1. Teleoperation as the test: hardware or intelligence?

### Takeaway
A skilled person driving a robot is about 3 to 40 times slower than bare hands, yet almost always succeeds at simple tasks. Policies on that same robot fail 12 to 63 % of the time. So today's arms can do far more than today's autonomy gets out of them. A second large loss sits between the person and the robot.

### Cited Findings

**The cleanest split: same task, same robot, three drivers**

Bin-to-bin picking, Franka FR3 arm, Robotiq two-finger gripper. Real, hundreds of blind runs per model, March 2026 — [PhAIL launch report](https://positronic.ro/introducing-phail). [IND]: Positronic builds no models or robots, but it does sell evaluations.

| Driver | Units per hour | Items completed | Mean time between failures or assists |
|---|---|---|---|
| Bare human hands | 1,331 | 100 % | – |
| Human teleoperating the robot | 330 | 100 % | – |
| π0.5, fine-tuned | 64 | 48.5 % | 4.0 min |
| GR00T N1.6, fine-tuned | 60 | 47.7 % | 3.9 min |
| ACT, trained from scratch | 44 | 35.0 % | 3.6 min |
| SmolVLA, fine-tuned | 18 | 10.8 % | 2.7 min |

- Hands to teleoperation is 4.0×. Teleoperation to the best policy is 5.2×. Hands to the best policy is 21×. [CALC] from the table.
- The current board for the same kind of task shows the human operator at 100 % of items and 5.6 items/min over 396 runs, against π0.5 at 75.1 % and 1.8 items/min. "Speed" here counts only successfully placed items, so it is not throughput. [IND], real — [PhAIL board, updated 30 Dec 2026](https://phail.ai/), [human operator page](https://phail.ai/model/Human%20operator?benchmark=pick-and-place-droid-v1.0)

**Broader tabletop tasks on the same arm**

- Everyday tabletop tasks drawn from DROID (266 tested, about 3,800 trials): teleoperators complete 95.6 % (95 % range 93.3–97.8, 263 runs) with a median of 26.7 s. On two- and three-step tasks they fall to 19 of 23 (76.9 % calibrated). [IND], real — [PhAIL paper, Dec 2026](https://arxiv.org/abs/2612.16633)
- One autonomous policy (FLUX-mimic-x) finishes its successful runs in a median of 13.0 s, twice as fast as the teleoperators, but succeeds only 68.3 % of the time. Its successes may lean towards easier tasks. [IND], real — [PhAIL paper](https://arxiv.org/abs/2612.16633)

**Separating the gripper from the interface**

| Task (15-minute sessions) | Bare hand | Hand-held or worn robot gripper | Teleoperated robot | Source |
|---|---|---|---|---|
| Cup arrangement | 231 | 111 | 35 (SpaceMouse) | [UMI](https://arxiv.org/abs/2402.10329) |
| Tossing objects | 237 | 149 | 0 | [UMI](https://arxiv.org/abs/2402.10329) |
| Tea picking with tweezers | 51 | 36 | 11 | [DexUMI](https://arxiv.org/abs/2505.21864) |

- Values are the papers' collection-throughput figures. [MAKER], real, one operator per comparison, and both papers promote the middle column. A SpaceMouse is a weak interface, so its column flatters the alternatives.
- The end effector costs 1.4 to 2.1×. The rest of the chain (robot arm plus remote interface) costs a further 3.2 to 3.3×. [CALC]

**Dexterous hands and humanoids: worse, not better**

- DexNex, a teleoperated dexterous upper-body system, against the same people's own bodies: the average user scored 15× lower on Box & Blocks and took 40× longer per success when setting a table. An operator with about 30 hours of practice was 10× lower and 13.5× slower, but reached 100 % success on the two success-rate tests. n = 5 to 7. [MAKER], real — [DexNex](https://par.nsf.gov/servlets/purl/10627037)
- The same paper reports two earlier systems at 13.3× and 4.6× lower than natural hands on that test. Second-hand — [DexNex](https://par.nsf.gov/servlets/purl/10627037)
- Its users named finger positioning, grasp quality, collisions with bulky parts and slow heavy hardware as the bottlenecks. Here the hardware does matter — [DexNex](https://par.nsf.gov/servlets/purl/10627037)
- Teleoperated Unitree G1 humanoid: carrying a tool took 72 s against 4 s by hand (about 18×), at 100 % success. Painting took 149 s against 47 s (about 3×), at 80 %. Two operators, 10 trials each per task. Motors overheated in long sessions. The authors built the teleoperation system, not the robot. Real — [construction feasibility study, Oct 2026](https://arxiv.org/abs/2610.00718)

**Better interfaces recover much of the loss**

- Flash ALOHA: people hold and drive the arm directly instead of using a leader arm. Seven near-novices worked at up to 3× the speed of puppeteering on battery insertion. Off-the-shelf planetary-geared arms then ran four tasks autonomously in about 4 to 7 s at 85 to 100 % success. The authors describe this as close to average human speed, but I saw no measured human baseline in the text. [MAKER], real, apparently 20 runs per result — [Flash ALOHA, Nov 2026](https://arxiv.org/abs/2611.21919)
- Lowering ALOHA's control rate from 50 Hz to 5 Hz made teleoperation 62 % slower (6 participants). [MAKER], real; read from a search extract, not the paper itself — [ALOHA](https://arxiv.org/abs/2304.13705)
- Mobile ALOHA (about $32k): new users approach an expert operator's speed after 5 tries. That is a learning curve, not a comparison with hands. [MAKER], real, 8 participants — [Mobile ALOHA](https://arxiv.org/abs/2401.02117)

**Two cases where autonomy already matches the teleoperator**

- Shirt folding on an arm new to both: ten expert operators (about 375 h average experience, 30 trials) reached 80.6 % success; π0.7 reached 80 %. [MAKER], real — [π0.7 paper](https://arxiv.org/abs/2604.15483)
- Surgical peg transfer on a da Vinci research robot: a surgeon was about 11 % faster than the calibrated robot with one arm (120/120 each). The robot was about 32 % faster on the two-handed handover version, where the results table shows both completing 120 of 120. One surgeon, 9 volunteers. [MAKER], real, a structured lab task — [Hwang et al.](https://arxiv.org/abs/2012.12844)
- The same robot *before* calibration managed only 18 to 54 % of those transfers. Same motors and cables; the difference was knowing where the arm really was. [MAKER], real — [Hwang et al.](https://arxiv.org/abs/2012.12844)

### Inferences
- For table-height, one-step tasks with a two-finger gripper, better actuators would not raise success much: a human already gets 96 to 100 % from the same arm.
- Speed is not capped by the arm at today's level either, since a policy already beats the teleoperator on time when it succeeds.
- Calibration can matter more than mechanics. It is also cheap, which suits a small team.
- The hardware case is stronger for multi-finger hands (weight, bulk, finger control) and for legged machines (18× on a carrying task, overheating).
- If teleoperation supplies the training data, the interface limits both the speed and the ceiling of what a policy can copy.
- Actuators matter in one indirect way. Flash ALOHA chose low-friction planetary joints so that people could push the arm by hand. Back-drivability affects data quality, not only strength.

### Gaps
- I found no study with the same tasks across bare hands, hands holding the robot's gripper, teleoperation with touch, teleoperation without touch, and autonomy. PhAIL has three of the five, UMI and DexUMI have three.
- PhAIL does not document its teleoperation device in the pages I read, so I could not confirm whether operators felt any force.
- No measured hands-versus-teleoperation ratio was found for ALOHA itself or for commercial humanoids.

## 2. Autonomous state of the art, 2025 to 2026

### Takeaway
Independent tests put the best policies at about 60 to 88 % on simple tabletop tasks, and at or below 37 % once a task has two or three steps. Makers report up to 99 % on chosen, tuned, repetitive tasks. Both can be true, because they measure different things.

### Cited Findings

**Independent or third-party measurements (real robots)**

- PhAIL everyday tasks, 30 December 2026: human operator 99.6 % (best run per task), GPT-6.3 Astra 87.6 %, GPT-6.2 Astra 80.6 %, FLUX-mimic-x 69.9 %, Cosmos3 Nano 64.2 %, GR00T N1.7 54.4 %. [IND] — [PhAIL](https://phail.ai/)
- In the paper's snapshot: π0.5 51.7 % (252 runs), MolmoAct2 41.5 % (482), Galaxea G0.5 36.6 % (480). Every autonomous system stays at or below 37 % on two- and three-step tasks, though samples there are small (8 to 42 runs each). [IND] — [PhAIL paper](https://arxiv.org/abs/2612.16633)
- The leaders are general language models with no robot training, which issue wrist targets and grip commands. They are slow: GPT-6.3 Astra manages 0.61 tasks per minute against 1.83 for the human, and the arm waits for the model 72 % of the time. Cost is about $0.50 per success. It failed 7 of 12 folding, flipping, stacking and turning tasks (150 episodes). [IND] — [PhAIL analysis, 14 Dec 2026](https://positronic.ro/gpt-6-3-astra-on-droid)
- One leaderboard entry (Claude Opus 5.6, 64.8 %) was graded only by an AI reading the video, not by a person — [PhAIL method page](https://phail.ai/about)
- RoboChallenge Table30 (30 tasks, 10 runs per task): π0.5 tuned per task 43.7 %, π0 28.3 %; one π0.5 model for all tasks 17.7 %. The authors warn that a different tester can move a single task from 0 to 100 %. [IND] — [RoboChallenge, Oct 2025](https://arxiv.org/abs/2510.17950)
- By January 2026 the top Table30 entry was near 60 %. Soft-body tasks averaged 13.3 %. More than 41,000 runs had been collected. [IND], from slides — [RoboChallenge annual report](https://speakerdeck.com/takasumasakazu/robochallenge-annual-report-large-scale-real-robot-evaluation-for-embodied-ai-2026-may-09)
- RoboArena (4,284 runs, 7 universities, double-blind pairs): seven 2025 policies were ranked by average progress out of 100. The chart's scale ends at about 50, so even the best was far from finishing its tasks (my reading of a chart). [IND] — [RoboArena](https://arxiv.org/abs/2506.18123)
- RoboArena's June 2026 leaders were Spirit v1.6 (1,924) and Cosmos3-Nano (1,881). These are relative scores with no success rate — [TNW](https://thenextweb.com/news/spirit-ai-beats-nvidia-roboarena-physical-ai). One commentator notes low confidence in the top entry and problems with volunteer evaluation — [Paxton](https://itcanthink.substack.com/p/what-do-robotics-leaderboards-tell)
- GM-100 (100 tasks, 22,500 trials): average success 4 to 17 %, progress 11 to 35 %, for five models including π0.5 and GR00T N1.6. Run by the LingBot team, whose model came first, so [MAKER] for the ranking — [LingBot-VLA](https://arxiv.org/abs/2601.18692)

**Independent measurement in simulation**

- BEHAVIOR 2025 (50 long household tasks, **simulated**): the winner finished 11 to 12 % of tasks and scored 26 % with partial credit. In a labelled subset of 15 tasks, about a third of failures were clumsy grasping or releasing, the largest single cause — [winning team's report](https://arxiv.org/abs/2512.06951)
- The 2026 edition (100 tasks, 1,950 h of demonstrations) announced winners in November. I could not retrieve the results — [challenge page](https://behavior.stanford.edu/challenge/)

**Makers' own claims**

- **Physical Intelligence π1 (16 Dec 2026).** Half of the steps completed on tasks that take an expert teleoperator 6 min 53 s, against 39 s for π0.7 and 8 s for π0.5. It reports 30.6 successful tasks per hour against 9.9, over 300 instructions, 10,000 episodes and 600 h. [MAKER], via secondary coverage — [Unite.AI](https://www.unite.ai/pi-1-puts-robot-actions-at-the-center-of-foundation-model-training/). The 50 % point is partial progress, not a finished task — [Let's Data Science](https://letsdatascience.com/news/physical-intelligence-releases-1-robot-model-with-action-nat-ba338bf3)
- **π0.7 (Apr 2026).** Often above 90 % on tasks seen in training, 60 to 80 % on unseen tasks or unseen task-robot pairs. [MAKER] — [π0.7 paper](https://arxiv.org/abs/2604.15483)
- **π0.5 (2025).** Worked in three real unseen homes, about 10 trials per task, using about 400 h of mobile-robot data plus other sources. [MAKER] — [π0.5 paper](https://arxiv.org/abs/2504.16054)
- **Generalist GEN-1 (Apr 2026).** 99 % average on chosen tasks after about 1 h of robot data each, against 64 % for its predecessor. Runs without intervention: 1,800 block packs, 200 box folds, 200 vacuum services, 100 phone packs, 86 shirts. A box takes 12.1 s against about 34 s before. No human comparison. [MAKER] — [GEN-1](https://generalistai.com/blog/gen-1)
- **Generalist GEN-1.5 (Aug 2026).** Learning from one demonstration: 59 % average on 10 tasks. With 5 min of data: 83 %. The authors call the rates modest and the tasks short. [MAKER] — [GEN-1.5](https://generalistai.com/blog/gen-1.5)
- **Figure Helix 2.5 (Sep 2026).** 56 % full completion in blind tests of three chores across 30 unseen homes, against 9 % without pretraining on human video. The page gives no trial count, per-task rates or speed. [MAKER] — [Helix 2.5](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization)
- **Gemini Robotics 1.5.** A long-horizon agent still failed 22 % of runs in the authors' failure analysis, 44.5 % for the baseline agent. [MAKER] — [Gemini Robotics 1.5](https://arxiv.org/abs/2510.03342)

### Inferences
- A perfect run is weaker evidence than it looks. With 95 % confidence, 100 successes in a row show at least 97.0 % reliability, 200 show 98.5 %, and 1,800 show 99.8 %. Only the block-packing claim supports more than "about 98 %". [CALC], assuming independent trials
- π0.5's drop from strong results at its maker to 52 % on PhAIL's tasks is what a change of place, task and tester costs. It does not show that either number is wrong.
- General language models beating robot-specific models on reliability in late 2026 suggests that much of the remaining failure on easy tasks is understanding and recovery, not motor skill. On thin-object grasps their lead vanishes (70.4 % against 69.9 % for video models), and teleoperators reach 96.8 %.

### Gaps
- I found no independent test of Figure, Tesla, 1X, Skild, Generalist or π1.
- No page here reports speed against bare human hands for any home task done autonomously.

## 3. Reliability: how far from useful?

### Takeaway
Independent testing found about 4 minutes between interventions for fine-tuned models on picking. Useful unattended work needs hours. The best production evidence shows that heavily engineered, narrow robots can match human speed while still making an error that needs a person every few minutes.

### Cited Findings
- Best fine-tuned model on bin picking: 4.0 min between failures or assists, about 4 items. [IND], real, Mar 2026 — [PhAIL](https://positronic.ro/introducing-phail); items per interval [CALC]
- Amazon's stow robot, over 500,000 stows in a live warehouse. In 100,000 human-checked attempts: 85.9 % success, 9.3 % harmless misses, 4.8 % defects needing cleanup, 0.24 % damage. Speed was 224 units/h against 243 for people on the same floor. [MAKER], real, unusually candid — [Stow paper](https://arxiv.org/abs/2505.04572)
- That implies roughly 12 to 13 defects per hour, one every 5 min or so. [CALC]; the rate and the defect sample may cover different weeks
- The authors say further scaling needs a disproportionate focus on defects, and that damage must stay very rare or the system is not viable — [Stow paper](https://arxiv.org/abs/2505.04572)
- Figure 02 at BMW: about 1,250 h of operation, 90,000 parts, 10-hour weekday shifts — [BMW](https://newsroom.bmwgroup.com/global/bmw-group-to-deploy-humanoid-robots-in-production-in-germany-for-the-first-time). Figure lists its targets (over 99 % placement per shift, zero interventions, 84 s cycle) but gives no measured result against them, and names the forearm as the top hardware failure. [MAKER] — [Figure](https://figure.ai/news/production-at-bmw)
- 90,000 parts in 1,250 h is 72 per hour, about 56 % of what an unbroken 84 s cycle with three parts would give. [CALC]; idle time may not be the robot's fault
- Agility's Digit: more than 100,000 totes at one GXO site; no hours, uptime or intervention rate published. [MAKER] — [Agility, Dec 2026](https://www.agilityrobotics.com/content/agility-robotics-highlights-growing-commercial-momentum-and-advances-in-physical-ai)
- Agility itself writes that a robot working 95 % of the time is not good enough for homes. [EST] — [Agility](https://www.agilityrobotics.com/content/the-realistic-pathway-to-home)
- Figure says an earlier model ran a logistics task for 200 h autonomously, and in December 2026 that 400 robots work around the clock. Neither page gives a failure rate. [MAKER] — [Helix 2.5](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization), [The Loop](https://www.figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale)
- Ambi Robotics claims 99.9 % uptime over 150 million parcels, without defining uptime. [MAKER] — [Ambi](https://www.ambirobotics.com/blog/ambios-the-nervous-system-for-physical-ai/)
- π*0.6 made espresso for 13 h straight; success was around 90 % or higher on most of its tasks. [MAKER] — [π*0.6](https://arxiv.org/abs/2511.14759)

**Robotaxis as the analogy**

- Waymo: 339.1 million driverless miles to September 2026, with 95 % fewer serious-injury crashes than its human benchmark. [MAKER], own analysis with published data — [Waymo](https://waymo.com/safety/impact/)
- It still relies on three groups of human helpers, and the intervention rate is not published. [EST] — [Brooks, 2026](https://rodneybrooks.com/house-cleaning-my-january-1-2018-predictions/)

### Inferences
- What each extra nine buys at GEN-1's box-folding pace (12.1 s per box): 99 % is a failure every 20 min, 99.9 % every 3.4 h, 99.99 % every 34 h. [CALC]
- Proving 99.9 % takes about 3,000 trials with no failure. [CALC]. No general robot result here reaches that.
- From 4 min to one 8-hour shift is a factor of about 120. [CALC]
- Failure cost matters as much as failure rate. Amazon tolerates 9 % misses because the item stays in the gripper; the expensive part is the 5 % that a person must fix. A robot that fails safely, or declines, can be useful at much lower raw success.

### Gaps
- No published mean time between interventions was found for any humanoid deployment.
- I found nothing measured on Apptronik/Mercedes, Tesla, or 1X in customers' homes.
- Hardware lifetime data (hands, cables, gears) is almost absent from public sources.

## 4. Data: hours against performance, and what they cost

### Takeaway
More and more varied data does help, along smooth curves. But the curves mostly predict action error, not finished tasks, and precision looks as if it hits a wall that more demonstrations do not move cheaply. The large labs are already spending at a scale that a small team cannot affect.

### Cited Findings

**Scaling results**

- Variety beats volume. Over 15,000 real runs, generalisation followed a rough power law in the number of environments and objects; repeat demonstrations in one place soon stopped helping. With 32 places and 50 demonstrations each, two simple tasks reached about 90 % in new places. [MAKER], real — [Data Scaling Laws, ICLR 2025](https://arxiv.org/abs/2410.18647)
- 20,854 h of head-camera human video: prediction error falls log-linearly with hours (R² = 0.998). Pretraining lifted average success by 54 % over none. About 10 trials per task. [MAKER], real — [EgoScale](https://arxiv.org/abs/2602.16710)
- 3,000 to 20,000 h of real two-arm data kept improving results with no plateau, yet the end point was still only about 17 % success on 100 tasks. [MAKER], real — [LingBot-VLA](https://arxiv.org/abs/2601.18692)
- Figure's pretraining loss was forecast to within 0.54 % of its range over an 8× data span. That is loss, not success. [MAKER] — [Helix 2.5](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization)
- About 1,700 h of pretraining let new tasks be learned with 3 to 5× less data in careful blind tests (50 real runs per case). 1,800 real trials in all. Raw success often stayed modest by design. [MAKER], strong statistics — [TRI](https://arxiv.org/abs/2507.05331)
- Precision: demonstrations needed grow faster than exponentially as tolerance approaches a system limit (R² above 0.97). Adding a wrist camera moved that limit from 3.85 to 2.35 mm; a better demonstrator moved it to 1.27 mm. **Simulated**. [MAKER] — [Curse of Precision, ICRA 2026](https://arxiv.org/abs/2607.23108)

**Collection rates and cost**

- One hour gave 1,400 demonstrations by hand but 135 by teleoperating a robot, about 10×. [MAKER], one simple task — [EgoMimic](https://arxiv.org/abs/2410.24221)
- Wearable or hand-held grippers collect about 3× faster than teleoperation. [MAKER] — [UMI](https://arxiv.org/abs/2402.10329), [DexUMI](https://arxiv.org/abs/2505.21864)
- DROID: 350 h took 50 people at 13 institutions 12 months. [MAKER] — [DROID](https://arxiv.org/abs/2403.12945)
- Generalist: over 500,000 h from low-cost wearables, with no robot data in pretraining. [MAKER] — [GEN-1](https://generalistai.com/blog/gen-1)
- Figure: 16 million videos, $15M paid to contributors, more than $1B committed to data and compute over 12 months. [MAKER] — [Index, Aug 2026](https://www.figure.ai/news/introducing-index)

**Simulation as a data source**

- Mixing simulated with real data improved real-robot results by an average of 38 %. [MAKER], real — [Sim-and-Real Co-Training](https://arxiv.org/abs/2503.24361)

### Inferences
- Two separate problems hide under "data". Breadth (new rooms, new objects) responds to volume. Precision and contact respond to better sensing and better demonstrations.
- PhAIL's own finding points the same way: completion tracked minutes of training data across four objects (r = 0.96 for speed), but the best object still stopped at 50 % — [PhAIL](https://positronic.ro/introducing-phail). Four objects is a small sample, and object difficulty is mixed in.

### Gaps
- I found no trustworthy published cost per hour of teleoperated data. Any figure would be a guess built from wages and hardware.
- No published curve links data hours to intervention rate or to the 99 to 99.9 % region.

## 5. Sim-to-real, contact physics and calibrated prediction

### Takeaway
Simulators can train insertion skills and can rank policies when a scene is carefully matched to a real one. They do not predict individual contact outcomes well, and part of the reason is that reality itself does not repeat. Predicting the chance of success before acting has been done for grasps and in one warehouse, but I found no calibrated, scored prediction for general manipulation on real robots.

### Cited Findings

**Reality does not repeat exactly**

- The same 15 cm push repeated 2,000 times by an accurate robot left the object spread by 3.4 to 11.7 mm (standard deviation), 5 to 12.5 % of the distance moved, depending on the surface. The end points formed at least three clusters, not a bell curve. Real — [MIT pushing dataset](https://arxiv.org/abs/1604.04038)
- Surfaces also wear: friction fell by 2 to 22 % over the experiment — [MIT pushing dataset](https://arxiv.org/abs/1604.04038)
- For pushes, the noise was 10 to 40 % of the expected movement. A model learned from fewer than 1,000 pushes roughly halved the error of the standard analytical model (0.37 against 0.72), and it also predicted how uncertain each push was. Real — [Bauza & Rodriguez](https://arxiv.org/abs/1704.03033)

**Physics engines against real contact**

- Cube tossed on a table, after fitting each simulator to the data. Average error over the trajectory, from the ContactNets data set (570 tosses). Academic lab, real — [Acosta, Yang, Posa](https://arxiv.org/abs/2110.00541)

| Simulator | Position error (% of cube width) | Rotation error |
|---|---|---|
| Drake | 13.5 ± 8.2 | 16.5° ± 20.0° |
| Bullet | 14.9 ± 8.9 | 16.5° ± 20.2° |
| MuJoCo | 25.1 ± 10.8 | 21.7° ± 21.4° |

- Bounces were reproduced badly. The large rotation spread comes partly from tosses that settled on a different face than predicted. These are 2021–22 versions, and Isaac could not be included — [same paper](https://arxiv.org/abs/2110.00541)
- A learned contact model beat an unstructured network trained on 256 tosses after only 32 tosses — [ContactNets](https://arxiv.org/abs/2009.11193)

**Skills trained in simulation**

- Peg and gear insertion: 83 to 99 % over 600 real trials. [MAKER] — [IndustReal](https://arxiv.org/abs/2305.17110)
- 20 different assemblies: 84.5 to 86.5 % over 200 real trials each, with no real training. [MAKER] — [AutoMate](https://arxiv.org/abs/2407.08028)

**Predicting which policy is better**

- Matched scenes work: average correlation 0.9 (worst scene 0.81) between simulated and real scores in six scenes. Common simulated benchmarks did not separate good from bad policies. [MAKER] — [PolaRiS](https://arxiv.org/abs/2512.16881)
- A video world model ranked 8 policies well (0.88 correlation, 1,600+ real trials), but its predicted success rates were too low. [MAKER] — [Veo evaluator](https://arxiv.org/abs/2512.10675)
- General benchmarks do not: simulator rankings agree only weakly with real ones (Kendall τ 0.42 to 0.50). [IND] — [PhAIL paper](https://arxiv.org/abs/2612.16633)
- In a 142-team contest, the ten teams leading in simulation succeeded on 7 of 270 real episodes, while public models managed 21 of 50 on the same tasks. [IND] — [Positronic, Dec 2026](https://positronic.ro/physical-ai-competition-winners)
- Combining simulation with real trials saved only 20 to 25 % of the real trials needed for the same certainty. [MAKER] — [SureSim](https://arxiv.org/abs/2510.04354)

**Predicting success before acting**

- Amazon's stow robot does it in production: a calibrated model estimates the chance of success and the time for each option, then picks one. In a randomised test it raised speed from 308 to 326 units/h (p = 0.008). The paper reports the speed gain, but I saw no calibration curve. [MAKER], real — [Stow paper](https://arxiv.org/abs/2505.04572)
- Dex-Net 2.0 predicted grasp success from simulated training alone: of 69 grasps it called safe on new household objects, 68 worked. [MAKER], real — [Dex-Net 2.0](https://arxiv.org/abs/1703.09312)
- Predictive red teaming forecast how a policy's average success changes under 12 altered conditions, with a mean error of 0.10 and 0.19 for two policies (500+ real trials). [MAKER] — [RoboART](https://arxiv.org/abs/2502.06575)
- A 2026 journal study of calibrated confidence in robot foundation models was done entirely in simulation. The authors say that a real-robot version would need thousands of runs and was too expensive — [Zollo & Zemel, TMLR, Oct 2026](https://arxiv.org/abs/2507.17383)

### Inferences
- The right target for a contact simulator is a distribution, not a trajectory. No engine can beat the 5 to 12 % spread of identical pushes, so any single-path score below that is luck.
- Small setup differences dominate. PhAIL finds that the setup of the day shifts a 50 % task by about ±18 points — [PhAIL paper](https://arxiv.org/abs/2612.16633). A prediction that ignores this will look overconfident.
- "Correlates at 0.9" describes rankings of averages. It says nothing about whether *this* attempt will work, which is what a robot must know to decline or ask for help.

### Gaps
- I found no public benchmark that scores committed, per-attempt predictions of real manipulation with standard calibration measures.
- I found no recent (2025–26) neutral comparison of MuJoCo, Drake, Isaac/Newton and others against the same real contact data.

## 6. Hands and touch

### Takeaway
Touch clearly helps on contact-heavy tasks, by roughly 20 to 35 points or per cent in the makers' own tests. It is not what blocks simple picking today. For multi-finger hands, control and mechanics limit even a human driver.

### Cited Findings
- Feeding force into a robot model raised average success on five contact tasks from 37.3 to 60.5 %. Simply adding force to the input of the standard model gave only 40.2 %. 10 to 20 trials per task. [MAKER], real — [ForceVLA](https://arxiv.org/abs/2505.22159)
- A fast touch-feedback loop improved contact tasks by more than 35 % over vision-only baselines. [MAKER], real — [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881)
- For teleoperators, haptic feedback raised the Box & Blocks score by 26 % and made table setting 1.3× faster, but lowered success on a disc-turning test. n = 5 to 7, not conclusive. [MAKER] — [DexNex](https://par.nsf.gov/servlets/purl/10627037)
- Adding touch state to a video world model raised its agreement with real outcomes from 0.60 to 0.89 on four tasks. [MAKER], real — [PhysCanvas, Oct 2026](https://arxiv.org/abs/2610.28613)
- In people, numbing the fingertips made lighting a match about four times slower (normally about 7 s). A human hand has about 17,000 touch receptors, around 1,000 per fingertip. Cited by [Brooks](https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/)
- More fingers and joints help unevenly: with one hand design under teleoperation, going from two to three fingers helped a lot, and from three to five without side motion helped little (1,140 trials). Turning an object continuously was the hardest. [MAKER], real — [POMDAR](https://arxiv.org/abs/2604.09294)

**Evidence on the other side**

- Teleoperators reach 96 to 100 % on tabletop tasks with a plain two-finger gripper — [PhAIL paper](https://arxiv.org/abs/2612.16633)
- Generalist shows a single model working with many end effectors, from five-finger hands to tools (about 9,000 variations in its data). No success rates are given. [MAKER] — [Generalist, July 2026](https://generalistai.com/blog/towards-machines-with-a-thousand-hands)

### Inferences
- Touch is a second-stage bottleneck. It decides insertion, wiping, thin or hidden objects and in-hand turning, not placing a cup in a bin.
- How touch enters the controller matters as much as the sensor (40 against 60 % in ForceVLA with the same signal).

### Gaps
- No controlled test was found that adds touch only to the human teleoperator, only to the policy, and to both, on the same contact tasks.
- No independent replication of the touch gains was found, and sensor lifetime is rarely reported.

## 7. Economics: what price and reliability make it worthwhile?

### Takeaway
Published forecasts say that hardware cost is close to human labour cost. They mostly assume the reliability that is missing. A simple break-even calculation shows that human attention per hour, not the price of the robot, decides whether it pays.

### Cited Findings
- Goldman Sachs: humanoid manufacturing cost fell to about $30,000–150,000 per unit. [EST], 2024 — [Goldman Sachs](https://www.goldmansachs.com/insights/articles/the-global-market-for-robots-could-reach-38-billion-by-2035)
- Bain: cost parity with labour is within reach, citing a $16,000 Unitree robot as matching a year of US minimum wage. [EST] — [Bain](https://www.bain.com/insights/humanoid-robots-at-work-what-executives-need-to-know/). Bain's other report says that most humanoids still depend heavily on people in pilots and run for about two hours per charge. [EST] — [Bain, 2025](https://www.bain.com/insights/humanoid-robots-from-demos-to-deployment-technology-report-2025/)
- Agility puts the acceptable price of a home humanoid at no more than a family car. [EST] — [Agility](https://www.agilityrobotics.com/content/the-realistic-pathway-to-home)
- Brooks notes that intervention rate decides whether robotaxis are profitable. [EST] — [Brooks scorecard](https://rodneybrooks.com/predictions-scorecard-2026-january-01/)

### Inferences
Break-even time between interventions. [CALC] with **assumed** inputs: labour at $30/h, and each intervention occupying a person for the time shown. Integration, floor space and damage are left out, so real thresholds are stricter.

| Robot speed against a person | Robot cost per hour | 1 min per intervention | 5 min per intervention |
|---|---|---|---|
| 25 % | $3 | every 7 min | every 33 min |
| 25 % | $10 | never pays | never pays |
| 50 % | $3 | every 2.5 min | every 13 min |
| 50 % | $10 | every 6 min | every 30 min |
| 100 % | $10 | every 1.5 min | every 8 min |

- $3/h corresponds to about $30,000 over 12,000 working hours, before maintenance and power. [CALC]
- At the measured 5 % of human speed, no price above $1.50/h pays, even with no interventions. [CALC]
- Speed and recovery time are as important as raw success. A cheap way for the robot to know it is stuck, and to ask early, is worth more than a cheaper joint.

### Gaps
- I found no published, audited cost per hour for a deployed general-purpose robot. A widely repeated consulting study (McKinsey) did not load.

## 8. What informed sceptics say, and the best answer to them

### Takeaway
The sceptics are right about dexterity, unattended operation and theatre. The strongest counter-evidence is the speed of progress on clean measurements, and the arrival of long uninterrupted runs on narrow tasks.

### Cited Findings

**Sceptics**

- **Rodney Brooks.** Learning from video and teleoperation collects the wrong data, because touch and force are missing. He expects deployable dexterity to stay far below human hands beyond 2036 — [essay, Sep 2025](https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/), [scorecard, Jan 2026](https://rodneybrooks.com/predictions-scorecard-2026-january-01/)
- In mid-2026 he called two of his predictions early: he sees no real progress towards robots that navigate any ordinary home or physically help elderly people by 2028 — [Brooks, 2026](https://rodneybrooks.com/house-cleaning-my-january-1-2018-predictions/)
- **Ken Goldberg.** Robots lack data by a margin he compares to 100,000 years of reading. He recommends conventional engineering to get useful robots working, which then collect data — [UC Berkeley](https://news.berkeley.edu/2025/08/27/are-we-truly-on-the-verge-of-the-humanoid-robot-revolution/)
- **Benjie Holson.** Teleoperated learning lacks wrist force, finger control and touch, and works at roughly 1 to 3 cm precision. He set public household challenges to test this — [Humanoid Olympics](https://generalrobots.substack.com/p/benjies-humanoid-olympic-games)
- **PhAIL's authors.** The best fine-tuned model ran at 5 % of human throughput — [PhAIL](https://positronic.ro/introducing-phail)

**Best counter-evidence**

- On one real-robot board, a system with no robot training reached 87.6 % in December 2026, against about 52 % for π0.5. [IND] — [PhAIL](https://phail.ai/), [paper](https://arxiv.org/abs/2612.16633)
- π1's 50 % point moved from 8 s to about 7 min of human-teleoperator work within two model generations. [MAKER], own metric — [Unite.AI](https://www.unite.ai/pi-1-puts-robot-actions-at-the-center-of-foundation-model-training/)
- 1,800 block packs without a stop, from about an hour of robot data. [MAKER] — [GEN-1](https://generalistai.com/blog/gen-1)
- A two-handed battery insertion in 5.7 s at 85 %, from cameras and joint readings alone. [MAKER] — [Flash ALOHA](https://arxiv.org/abs/2611.21919)
- Waymo shows that a learned machine can become safer than people on a hard task, given many years and human helpers. [MAKER] — [Waymo](https://waymo.com/safety/impact/)

### Inferences
- Holson's 1 to 3 cm precision estimate looks out of date for the best lab systems, given autonomous battery insertion. His point about force and fingers still stands.
- Goldberg's data gap is closing for video of people, not for force and touch.
- Brooks's claim that touch is essential is untested in the strict sense: vision-only systems keep taking tasks he would have thought needed it, but only in chosen tasks and at 85 to 99 %, not 99.9 %.

### Gaps
- No direct technical reply to Brooks from a humanoid maker was found.

## 9. Questions a small team could answer that large labs neglect

### Takeaway
Do not compete on data volume or model size. The open ground is measurement: committed predictions, honest uncertainty, controlled comparisons and failure records. These need care and repetition more than money.

### Cited Findings
- Measuring is expensive enough that even specialists avoid it: the calibration study above stayed in simulation for cost reasons — [TMLR paper](https://arxiv.org/abs/2507.17383)
- Typical evaluations use 10 to 60 trials, too few to separate close policies — [STEP](https://arxiv.org/abs/2503.10966)
- PhAIL found that repeating many tasks a few times beats repeating a few tasks many times for measuring general ability — [PhAIL paper](https://arxiv.org/abs/2612.16633)
- The pushing model above needed fewer than 1,000 pushes, which one automated arm can do in days — [Bauza & Rodriguez](https://arxiv.org/abs/1704.03033); the duration is my estimate

### Inferences
Telling 70 % from 80 % success takes about 290 trials per side, 90 % from 95 % about 430, and 99 % from 99.5 % about 4,700 (80 % power). [CALC]. A small team can afford the first two, not the third, so it should study common failures and prediction quality rather than the last nine.

The questions, best first:

1. **Can a robot say, before each attempt, how likely it is to succeed, and be right?** Commit a probability before every real attempt, score it with calibration measures, and compare against a trivial baseline (the running average) and against a person's guess. I found no public result for general manipulation.
2. **How much is that worth?** Measure throughput and damage when the robot declines or asks below a threshold. Amazon's 6 to 7 % gain is the only production figure found.
3. **How predictable is contact at all?** Repeat identical pushes, drops and insertions on household surfaces. Publish the spread as the floor that any simulator is judged against.
4. **Which simulator predicts the *distribution* best after a few minutes of measurement of a new object?** Same objects, same data, current versions, halved time steps, all errors published. The last neutral study found is from 2021–22.
5. **Where does the teleoperation loss come from?** Same tasks, same people: bare hands, hands holding the robot's gripper, robot with force feedback, robot without. This five-way split was not found anywhere and directly answers whether to spend on hands, touch, interface or autonomy.
6. **How well can a human predict a robot's failure from the video before contact?** A cheap upper reference for question 1.
7. **What breaks, and when?** A complete public failure log for a cheap arm and gripper over a few thousand hours: heat, backlash, cables, finger wear. Public lifetime data is nearly empty.
8. **Does cheap force sensing (motor current or a wrist sensor) recover most of the gain claimed for touch skins?** ForceVLA suggests that the way it is used matters more than having it.

### Gaps
- "Neglected" rests on what could be found with a limited search. Questions 1, 4 and 5 deserve one more literature check before work starts.

## Ranked list of bottlenecks

Ranked by how much of the gap to useful general work each one seems to explain today. The ranking is my judgement; the evidence is cited in the sections named.

| Rank | Bottleneck | Best evidence | Confidence |
|---|---|---|---|
| 1 | **Unattended reliability of autonomous skill**, above all across several steps | Same arm: human 95.6 %, policies 37–81 % in the paper; at or below 37 % on 2–3 steps; 4 min between assists (§1–3) | High for tabletop arms, medium for homes |
| 2 | **Not knowing when it will fail**, in advance or during the task | ±18 points from setup alone; simulator rankings barely match reality; 7 of 270 real successes for simulation leaders; no scored per-attempt predictions found (§5) | High that it is unsolved, medium that solving it unlocks use |
| 3 | **The human-to-robot interface**, which limits teleoperation speed and the quality of what is learned | 3.2–3.3× loss beyond the gripper itself; up to 3× recovered by direct guidance (§1) | High on size, medium on cause; small studies |
| 4 | **Contact, precision and soft objects** | 13.3 % on soft-body tasks; millimetre limits that data does not move cheaply (simulated); 5–12.5 % spread in identical pushes (§2, 4, 5) | Medium to high |
| 5 | **Touch and force sensing, and how it is used** | +23 points and +35 % on contact tasks, makers' own tests (§6) | Medium; task-dependent, no replication |
| 6 | **Multi-finger hands** (weight, control, durability) | 10–15× below human hands on a standard test even with a human driver (§1, 6) | Medium; small samples |
| 7 | **Amount and variety of data** | Smooth scaling curves; still about 17 % on 100 tasks after 20,000 h (§4) | High that it matters, low that a small team can add to it |
| 8 | **Durability, heat and battery of mobile robots** | Forearm failures, overheating, about 2 h per charge; almost no hard numbers (§1, 3, 7) | Low, because makers don't publish |
| 9 | **Price of the robot** | Break-even is governed by human attention, not purchase price, at $30k (§7) | Medium; depends on my assumptions |
| 10 | **Actuator performance of ordinary arms** | A policy's successful runs take half the teleoperator's time; off-the-shelf geared arms do 4–7 s two-handed tasks; calibration alone took one cable-driven robot from 18–54 % to 100 % (§1) | Medium to high for fixed arms; **not** shown for hands or legs |

**What would change this ranking**

- If a five-way teleoperation study showed that force feedback closes most of the 3× gap, touch would move from 5 to 2 or 3.
- If autonomous policies reach teleoperator-level success, the arm's own speed and the end effector become the next limit: 330 against 1,331 units per hour.
- If humanoid makers published intervention and repair logs, rank 8 could move sharply either way.

**What it means for a small team starting from first principles**

- Do not build arm actuators to make robots more capable. The evidence does not support it for fixed arms. Build one only if a specific measurement calls for it, such as low friction for hand-guided teaching or force estimation.
- Start with prediction and measurement (questions 1, 3 and 4). It addresses rank 2, needs one cheap arm and a tracked object, and no large lab is visibly doing it in public.
- Run the five-way teleoperation comparison early. It is cheap, and it decides where the next money goes.
