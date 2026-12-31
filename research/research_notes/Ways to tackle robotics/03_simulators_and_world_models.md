# Predicting what the world does next: physics engines, fitted scenes, learned world models

Research note 03, 2026-12-31. Three words used throughout. **Noise floor**: how much the real result varies when you repeat the same action; no honest prediction of a single try beats it. **RMSE**: typical distance between predicted and real path. **r (Pearson)**: how well two lists of scores rise and fall together; 1 is perfect, and it says nothing about whether the values agree. "Computed here" marks my own arithmetic on published raw data; no engine was run for this note.

## 1. How large is the measured error against real motion, per kind of touch?

### Takeaway

For one rigid object, a slide can be predicted within a few percent and, after ten practice drops, a first bounce within about 1%. Pushes scatter 5 to 12.5% by themselves. Untuned engines miss bounces, cloth and foam by mostly 8 to 27 times reality's own scatter. A few well-fitted parameters often matter more than the choice of engine. On pushing and tossing, small learned models have beaten tuned physics engines on real data, with 8 to 256 examples.

### Cited Findings

**The best single source is GAUGE** (Shanghai AI Lab, not an engine maker, v2 December 2026): 22 kinds of experiment, about 1,560 real motion-capture trials, usually 20 per task, compared with three engines at default settings and measured material values, with no tuning ([GAUGE](https://arxiv.org/abs/2608.05948)). Error divided by the real scatter, so 1 means "as good as one real trial predicts another":

| Real experiment | Real scatter | Isaac Sim 6.0 | Genesis 1.2 | Newton 1.3 (MuJoCo solver) |
|---|---|---|---|---|
| Metal block sliding down a slope | 38.0 mm | 0.61 | 0.58 | 1.95 |
| Metal block on a turntable | 13.3 mm | 0.17 | 0.57 | 20.0 |
| Plastic solid tumbling on a slope | 12.3 mm | 1.26 | 1.60 | 1.75 |
| Shapes with edges and corners | 17.7 mm | 1.53 | 10.0 | 6.05 |
| Bouncing ball | 5.3 mm | 15.6 | 22.5 | 22.7 |
| Cloth bending | see paper | 7.9 | 11.7 | 19.9 |
| Cloth flung | see paper | 128 | 8.5 | 9.3 |
| Foam (four tests) | see paper | 11 to 26 | 10 to 15 | 10 to 27 |

All rows from the [same paper, table 3](https://arxiv.org/abs/2608.05948). No engine wins everywhere. It has no liquids.

**Checking GAUGE's raw data (computed here from the [public files](https://huggingface.co/datasets/InternRobotics/GAUGE-Dataset)).** Two headline numbers aren't what they seem.

- *Ball, 22 trials.* It falls 410 mm and rebounds to 216 ± 3, 110 ± 3 and 53 ± 4 mm. Bounciness (rebound speed over impact speed) is therefore √(216/410) = 0.726. The dataset's parameter file gives 0.577, measured on a separate rail. With that value the first rebound would be 410 × 0.577² = 136 mm, 79 mm too low. A schoolbook fall-and-bounce formula with 0.577 is 6 to 12.5 times the scatter off; with 0.726 and the right release moment it's 1.1 times (6.6 mm against 6.0 mm). *Inference:* much of the "15 to 23 times" comes from a wrong input and a release-time offset, not from bad solvers. I couldn't reproduce the paper's exact time window.
- *Fitting on 10 balls, testing on 12:* median error 0.7% of the first rebound's height, 4.5% of the second, 15% of the third.
- *Block on a 29.4° slope, 19 trials.* Acceleration 2.66 ± 0.05 m/s² (2%). The textbook formula with the published friction gives 9.81 × (sin 29.4° − 0.263 × cos 29.4°) = 2.57, 3.4% low. The time from 50 to 400 mm repeats within 0.9%. So most of this experiment's 32 to 38 mm "scatter" is release timing, and a score under 1 doesn't mean an engine beats nature.

**Tossed cubes.** After fitting on 570 real tosses, position error was 13.5 ± 8.2% of cube width for Drake, 14.9 ± 8.9% for Bullet and 25.1 ± 10.8% for MuJoCo; rotation error 16 to 22°. Friction mattered most, contact stiffness hardly, and on several tosses every engine failed ([Acosta and others](https://arxiv.org/abs/2110.00541), university lab). On the same data a graph network (a learned model that passes messages between points on the object) matched tuned MuJoCo after 8 tosses and beat Drake and Bullet after 64 (rotation) to 256 (position) ([DeepMind](https://proceedings.mlr.press/v205/allen23a/allen23a.pdf), makers' test). ContactNets, which learns shape and friction inside contact physics, needed 32 tosses to match an unstructured network trained on 256 ([ContactNets](https://arxiv.org/abs/2009.11193)).

**Planar impacts.** For six textbook contact models, only 36 to 46% of real drops lay inside the range that *any* choice of parameters could produce ([Fazeli and others](https://arxiv.org/abs/1710.04979)). Fitting can't rescue a model whose shape is wrong.

**Pushing.** 2,000 identical pushes ended 5.2 to 12.5% apart depending on the surface ([MIT push](https://arxiv.org/abs/1604.04038)). On that data:

| Method | Real pushes needed | Result |
|---|---|---|
| Textbook formula vs statistical model (Gaussian process) | under 100 to win, under 1,000 to level off | normalised squared error 0.72 vs [0.37](https://arxiv.org/abs/1704.03033) |
| Contact-aware graph network vs tuned MuJoCo, PyBullet and the formula | [128](https://arxiv.org/abs/2212.03574) | learned wins, 1,000 test pushes, half a second ahead |
| Physics alone, network alone, physics plus correction (plywood) | thousands | 5.49, 3.43 and [2.16 mm](https://arxiv.org/abs/1808.03246); 10.4°, 2.2° and 1.7° |

**Throwing.** Real throws into a box with unseen objects: physics only 58.5%, learned only 52.0%, physics plus learned correction 82.3%, people 80.1 ± 10.8% ([TossingBot](https://arxiv.org/abs/1903.11239), makers' test, 15,000 training and 1,000 test steps per method).

**Grasping.** On 2,000 physical grasps of 16 awkward objects, a detailed soft-finger simulation scored F1 0.85 (a balance of false alarms and misses) at 605 seconds per grasp; a contact formula scored 0.82 in 0.07 seconds; Isaac Gym's soft bodies 0.76 in 421 seconds ([IPC-GraspSim](https://arxiv.org/abs/2111.01391), makers' test).

**Cloth and soft things.** MuJoCo, Bullet, Flex and SOFA missed real cloth by 0.067 to 0.168 m, while different real cloths differed by 0.02 to 0.05 m ([cloth benchmark](https://arxiv.org/abs/2310.09543), independent). PhysTwin fits springs to one video of one object; its forecast error was 0.022, against 0.070 for a learned model ([PhysTwin](https://arxiv.org/abs/2503.17973), makers' test). Adding a learned correction improved that from 0.0302 to 0.0256 on elastic objects, over only 12 test episodes ([PhysCoRe](https://arxiv.org/abs/2607.20653)). The purely learned PGND, reported as better than a particle simulator over 3 seconds by [its makers](https://arxiv.org/abs/2506.15680), scored 0.132 in PhysCoRe's test. The two rankings conflict; each group's own method wins.

**Rope.** A rope cast without correction lands 8 to 14% of its length off, after training on 240 real casts ([planar casting](https://arxiv.org/abs/2111.04814)).

**Liquid.** A rough liquid model calibrated by *stirring* gave under 5% spillage when pouring after 10 rounds, less than half of what calibrating by pouring gave ([To stir or not to stir](https://arxiv.org/abs/1904.02431)).

**Grains.** For pushing piles, a simple linear model had lower test error (1.858) than two deep networks (2.062 and 2.537) ([Suh and Tedrake](https://arxiv.org/abs/2002.09093)). Fitting a sand model in 5 to 20 minutes gave real digging within 6 mm in position and depth ([DDBot](https://arxiv.org/abs/2510.17335), makers' test).

**Public real data to test an engine against:**

| Data | Contents | Size and access |
|---|---|---|
| [GAUGE](https://huggingface.co/datasets/InternRobotics/GAUGE-Dataset) | 22 tasks: rigid, rope, cloth, foam | 13.2 GB, MIT licence, lengths in mm |
| [ContactNets cubes](https://github.com/DAIRLab/contact-nets/tree/main/data/tosses_processed) | 570 tosses, 10 cm cube, 148 Hz | 9.3 MB, BSD-3; Python pickles, so load in safe mode |
| [Same lab](https://dair.seas.upenn.edu/datasets/) | hinged-object tosses ([over 500](https://arxiv.org/abs/2310.12054)), jumping robot | see page |
| [MIT push](https://mcube.mit.edu/push-dataset/) | 11 shapes × 4 surfaces, over a million points, plus repeats of the same push | large zips; one repeat set is 639 MB |
| [Omnipush](https://web.mit.edu/mcube/omnipush-dataset/) | 250 pushes of each of 250 objects | **mostly lost**: the page says it was hacked in 2021 and the backup failed; CAD and video parts remain |
| [IRIS](https://arxiv.org/abs/2603.16432) | 240 real 4K videos with measured parameters | see paper |

### Inferences

- Order of value: right friction, bounciness and timing; then the right contact model; then solver precision.
- A learned model wins where many similar examples of one object exist. None of these results shows it winning on a new object from ten touches.
- Report error beside the noise floor and a one-line formula, always. GAUGE shows how easily a benchmark input goes unquestioned.

### Gaps

- No independent test covers liquids, grasping and rigid contact with the same engines.
- I found no paper that scores whether an engine's stated 90% range really holds 90% of real outcomes across contact types.

## 2. Which engines matter, how do they treat contact, and where are they wrong?

### Takeaway

MuJoCo, Drake and Newton are the ones to know; all are free. Each bends at least one law of contact to stay fast. No independent 2026 test compares all of them. Two different engines are a better check than one engine tuned twice, but fitted contact values must be refitted for each.

### Cited Findings

Versions checked on GitHub on 2026-12-31:

| Engine | Latest | Contact, in plain words |
|---|---|---|
| [MuJoCo](https://github.com/google-deepmind/mujoco/releases) and its graphics-card version Warp | 4.2.0, 16 December 2026 | soft: objects may sink in and creep slightly |
| [Drake](https://github.com/RobotLocomotion/drake/releases) | 1.60.0, 15 December 2026 | convex like MuJoCo, more physical softness |
| [Newton](https://github.com/newton-physics/newton) | 1.9.0, 10 December 2026; Linux Foundation, begun by Disney Research, DeepMind and NVIDIA | a host for many solvers: MuJoCo Warp, a hard-contact one, cloth, particles |
| [Genesis World](https://github.com/Genesis-Embodied-AI/genesis-world/releases) | 1.7.0, 19 December 2026 | rigid plus soft matter |
| [Isaac Lab](https://github.com/isaac-sim/IsaacLab/releases), on [PhysX](https://github.com/NVIDIA-Omniverse/PhysX) | 3.1.0 | game-derived, very parallel |
| [SAPIEN](https://github.com/haosulab/SAPIEN/releases) / [ManiSkill](https://github.com/haosulab/ManiSkill/releases) | 3.0.3 / 3.0.1 | on PhysX |
| [Bullet](https://github.com/bulletphysics/bullet3/releases) | last release April 2022 | hard contact, ageing |
| [Rapier](https://github.com/dimforge/rapier) | active, Rust | game physics, small and readable |

- **None obeys all three laws of contact** (no pulling, friction limited by load, friction opposing motion): not the hard-contact family, not MuJoCo or Drake, not RaiSim. The authors warn that some approximations "can severely widen the reality gap" ([contact models compared](https://arxiv.org/abs/2304.06372), academic, simulation).
- **MuJoCo creeps by design.** Its manual says the soft method "allows slow slip" where friction should hold; a no-slip step exists and is off by default ([MuJoCo manual](https://mujoco.readthedocs.io/en/stable/computation/index.html)).
- **A block that should stay still** on a shallow slope, where real repeats differ by 0.6 to 1.9 mm, was off by 6 to 25 times that in Newton's MuJoCo solver, about 12 to 15 mm, and by under 0.1 times in Isaac and Genesis ([GAUGE appendix](https://arxiv.org/abs/2608.05948); millimetres computed here).
- **Shaking a held object**: default MuJoCo kept 0 of 90, Isaac and Genesis 60 of 90, the authors' engine 90 of 90. Simulation only, by a rival engine's makers, no real reference ([GS-Playground](https://arxiv.org/abs/2604.25459)).
- **A cube sliding down and colliding, 16 real trials**: mean gap between simulated and real end positions 2.5 cm (ManiSkill), 3.4 to 4.2 (three MuJoCo versions), 4.8 (Genesis), 5.4 (Isaac Lab), 212 (Madrona). The same start gave different ends on graphics cards: identical parallel copies differed by 4.55 cm in MuJoCo Warp, 4.2 in Isaac Lab and 4.8 in ManiSkill, but 0 in Genesis and MuJoCo's JAX version ([GPUSimBench](https://arxiv.org/abs/2607.13059), independent).
- **Fitted values don't travel.** Contact values fitted in MuJoCo and moved to PhysX raised a sponge test's error from 25.5 to 525 mm; settings made for PhysX restored the lift ([Genie Sim Benchmark](https://arxiv.org/abs/2611.15020), makers' own).

### Inferences

- The spread between identical parallel copies (4.55 cm) is as large as the errors being compared (2.5 to 5.4 cm). Rankings from 16 trials are weak.
- For Demiurge: CPU MuJoCo with the no-slip step tested on and off, plus Drake as the second opinion for contact. Newton belongs on the watch list; on a Mac it runs on the processor only ([Newton](https://github.com/newton-physics/newton)).
- A home-made engine is worthwhile as an instrument for understanding error, not as a rival.
- GAUGE's creep with the MuJoCo solver may be the documented soft contact or a settling offset; the paper doesn't say.

### Gaps

- No 2026 real-world test with Drake or SAPIEN beside the rest. Drake's best evidence is the 2021 cube study.
- GAUGE used engine versions already superseded, and only one of Newton's solvers.

## 3. Copying a real scene into a simulator: does success there match real success?

### Takeaway

It ranks robot programs well (r about 0.9) and predicts motion badly. SIMPLER, PolaRiS and successors measure *which program is better*, not *where the object goes*. That's useful for choosing, not for a committed prediction of one act.

### Cited Findings

A Gaussian splat is a photo-real 3D copy of a place made from a video as millions of coloured blobs. It has looks, not weight or friction; those are added by hand or guessed.

- [SIMPLER](https://arxiv.org/abs/2405.05941) (2024, makers' test): hand-made scenes, about 1,500 evaluation runs, r mostly 0.86 to 0.98. Changing mass and friction moved success by up to 15%, yet the ranking held, and two engines gave nearly the same r (0.923 and 0.919). So it isn't a test of physics.
- [PolaRiS](https://arxiv.org/abs/2512.16881) (December 2025, makers' test): a 2 to 5 minute video becomes a scene in under an hour; average r 0.9, worst scene 0.81, with 20 real runs per program and scene. It needs the programs to be briefly retrained on 350 simulated demonstrations. A video world model tested beside it ranked worse.
- [SimFoundry](https://arxiv.org/abs/2606.28276) (NVIDIA, 2026, makers' test): about 5 minutes per object, 7 tasks, 5 programs, mean r 0.911. Without that retraining, PolaRiS scored more than 0.59 lower in the same test, and minus 0.40 on one task. Rank still hides level: stacking dishes, three programs succeeded 100, 100 and 40% in reality and 34, 64 and 0% in simulation.
- [Soft-object splats](https://arxiv.org/abs/2511.04665): r above 0.9 for packing a plush toy, routing a rope and pushing a T, with 16 to 27 real runs per version of the program.
- [YUBI-Real2Sim](https://arxiv.org/abs/2610.17521): right order in 8 of 9 comparisons; picture quality didn't reliably say which scene to trust.
- **Best evidence against** ([agent-built twins](https://arxiv.org/abs/2612.45572), universities, 28 December 2026). An AI agent with a robot probed three real scenes and built a simulator for each, with at most 20 touches and 4 hours per scene. On 61 pushes held back for testing (29 + 13 + 19), median error was 14.0, 17.4 and 20.0 mm; only 32, 0 and 17% fell within twice the noise floor. In the authors' words the twins "failed to predict held-out motion". Weighed mass was right within 2.7 to 12.7%. In five simulated scenes its friction estimate got *worse* with probing in four (median error 21 to 32%).
- The same paper shows why others look better: replaying the agent's *own* past actions gave 2.3 to 5.0 mm, new actions 7.0 to 20.2 mm (simulated tests).

### Inferences

- This paper is the closest published thing to Demiurge's own plan, and it failed in reality. Its lesson: score only on actions not used for fitting, choose probes that expose friction, weigh the object.
- r above 0.9 can sit beside success rates 40 or more points wrong. Rung 4's rule (real within 10 points of simulated) is stricter than what these papers generally show.

### Gaps

- [Genie Sim](https://arxiv.org/abs/2611.15020) reports both r 0.97 and a mean gap of 4 points over 22 robot and task pairs, but by its makers and with programs tuned on that robot. No independent repeat found.

## 4. What can learned world models do on real robots?

### Takeaway

A learned world model predicts the next pictures (video) or a compressed inner state ("latent"). Such models need no scene building and cover almost anything, but as physics they're poor, slow and often wrong about contact. Learned models have beaten physics engines at measured motion only as *small* models fed with tracked positions, not as video.

### Cited Findings

**As physics.** On GAUGE's videos the measured slide acceleration was about 2.6 m/s²; the best video models gave 0.4 to 1.0. Free fall came out at 6.3 m/s² at best and 0.8 for Cosmos3-Super, against 9.81. A pendulum's swing was about 40% too long in the best single video ([GAUGE](https://arxiv.org/abs/2608.05948), independent, 10 videos per case). Cosmos3-Super needed eight RTX 4090 cards to run; the Nano version one.

**As a judge of robot programs.** The sharpest test is TwinTrial: 419 real trials of three programs, run by a university and company team on its own world model, variants of it, and one outside model. Its own model ranked the programs perfectly, yet 46% of its single verdicts were wrong and its success rates 43 points too low. Across models, verdicts matched reality in 39 to 61% even when the real motions were replayed. Repeats from the same real start agreed only 71.4% of the time, the ceiling for any predictor of single trials ([Correlation Is Not Agreement](https://arxiv.org/abs/2612.26425), December 2026; an AI judged the videos, 97.1% in line with people). Another test found the opposite bias: models reproduced a specified failure at most 66.5% of the time and a missed grasp in 29.6% ([WorldTruth](https://arxiv.org/abs/2612.11851), reference is simulation). A third saw objects move without being touched ([WorldSimProbe](https://arxiv.org/abs/2608.09298), simulation).

Makers report better: Google's Veo-based judge had r 0.88 over more than 1,600 real trials ([Veo](https://arxiv.org/abs/2512.10675)), and WEAVER r 0.87 with real success ([WEAVER](https://arxiv.org/abs/2606.13672)). These are r values, so TwinTrial's warning applies.

**As a planner that drives a robot.**

| Model | Real result | Compute |
|---|---|---|
| [V-JEPA 2-AC](https://arxiv.org/abs/2506.09985) (Meta, 62 h of robot video) | unseen lab, 10 tries each: reach 100%, grasp cup 65%, box 25%; pick-and-place 65 to 80% with picture sub-goals | 16 s per action on one RTX 4090; a Cosmos video model 4 min |
| [RoboJEPA](https://arxiv.org/abs/2610.10515) (Meta, 8 billion parameters, 12 robot bodies) | grasp 67%, lift 50%, pick-and-place 27% (the direct-control program π0.5: 5, 0 and 53%) | several seconds per step on a cluster; a 1-billion version trained on 32 machines × 8 H100 |
| [DreamZero](https://arxiv.org/abs/2602.15922) (NVIDIA, 14 billion) | task progress 62.2% against 27.4% for the best direct program; new tasks 39.5 against 16.3%; makers, 10 tries per task | 5.7 s per step, made real-time (7 Hz) only on a GB200 server |
| [DayDreamer](https://arxiv.org/abs/2206.14176) | a four-legged robot learned to stand and walk in 1 h of real time | small, one robot |

The fairest comparison I found holds data and size constant: a "world-action model" (predicts video and action together) got 78 of 100 real tries, its matched direct program 72, and π0.5 got 93. With distracting objects it was 40 against 26.7% ([Peking University](https://arxiv.org/abs/2612.41454), December 2026). Of 160 benchmarks surveyed, only 11 compare the two families and 4 turn a prediction into an action; the field can't yet say whether predicting helps ([survey](https://arxiv.org/abs/2609.29669)).

**Do they beat a physics engine at anything measured?** Yes, narrowly: the graph networks and statistical models in section 1, on pushing and tossing. I found no measured case of a video model beating a physics engine at where an object ends up.

### Inferences

- Usable horizon today: about one simple act, a few seconds. In [TwinTrial](https://arxiv.org/abs/2612.26425) 14 to 39% of closed-loop rollouts, about 30 seconds long, had become invalid.
- Their real advantage is breadth: a scene nobody modelled. That counts at the ladder's "many tasks" rung, not before.
- The 71.4% matters beyond world models: "this grasp will succeed" should be a probability, scored over many tries.

### Gaps

- All large results are the makers' own, except GAUGE's. No published dollar costs; I didn't estimate them.

## 5. Mixed models: how many real touches does it take?

### Takeaway

One to ten well-chosen touches can fix friction and bounciness for one object on one surface; about a hundred let a small learned model pass the formula. Badly chosen touches fix nothing. Physics plus correction beat both parts alone in the three direct real comparisons I found (pushing, throwing, soft objects).

### Cited Findings

| Touches | What they bought | Tested |
|---|---|---|
| 1 exploratory act | balancing a rod: 6 of 9 against 0 of 9 for training over random physics; shuffleboard 7 of 10 against 3 of 10 | real, makers ([ASID](https://arxiv.org/abs/2404.12308)) |
| 3 pushes | contact error down 36% (1.14 to 0.73) on 14 new pushes | real, makers ([few-shot](https://arxiv.org/abs/2603.06218)) |
| 10 bounces | next ball's first rebound within 0.7% | real, computed here from [GAUGE](https://huggingface.co/datasets/InternRobotics/GAUGE-Dataset) |
| 20 touches and 4 h by an AI agent | 14 to 20 mm error, mostly outside the noise | real, [negative result](https://arxiv.org/abs/2612.45572) |
| up to 30 pool shots by an AI agent | 0.91 cm against 3.2 cm | **simulation to simulation only** ([CUE](https://arxiv.org/abs/2611.02691)) |
| under 100 pushes | statistical model passes the formula | real, academic ([Bauza and Rodriguez](https://arxiv.org/abs/1704.03033)) |
| 32 to 256 tosses | see section 1 | real, makers |
| 15,000 tries | 58.5 to 82.3% on new objects | real, makers ([TossingBot](https://arxiv.org/abs/1903.11239)) |

- Knowing how *unsure* the estimate is helps: a robot that carried its uncertainty about the balance point pushed a T with a weight on top successfully 57% of the time against 23% (21 tries) and 100% against 79% in the easier case (24 tries) ([Phys2Real](https://arxiv.org/abs/2510.11689), makers).
- With physics inside, a network needed less data and coped better with pushes unlike its training than a pure network ([Kloss and others](https://arxiv.org/abs/1710.04102)).
- Fitting isn't always a gain: it cut a kettle's error from 39.6 to 25.2 mm but slightly worsened a gum box in PhysX, 10.99 to 11.46 mm, one recorded episode each ([Genie Sim](https://arxiv.org/abs/2611.15020)).

### Inferences

- "Differentiable simulation" (an engine that says which way to nudge a parameter) isn't needed for two or three parameters; a plain search on a laptop does it.
- Which touches matters more than how many: stirring teaches pouring, a slide friction, lifting weight. A push alone mixes friction and mass.
- Friction measured once isn't constant: MIT saw it drop 2 to 22% with use ([push data](https://arxiv.org/abs/1604.04038)). The range must include drift.

### Gaps

- No study found that plots error against number of touches (1, 3, 10, 30, 100) for one real object across methods. Demiurge needs that curve, and the public sets above could give it.

## 6. Is there a limit nobody can beat, and does feedback make it irrelevant?

### Takeaway

Yes. Smooth sliding stayed predictable to a percent or two over the 400 mm tested. Edges, corners and repeated impacts multiply small start differences until only a spread of outcomes can be predicted, often within a second. Feedback removes most of the problem while the robot still touches the object, and none of it during an impact or after letting go.

### Cited Findings

| Contact | How far reality repeats itself | When a single-path prediction stops being useful |
|---|---|---|
| Smooth slide | 1.2% in distance after 0.3 s, 0.9% in time over 350 mm (19 trials, computed here from [GAUGE](https://huggingface.co/datasets/InternRobotics/GAUGE-Dataset)) | not within the slide |
| Clean ball bounce | first rebound ± 1.3%; sideways spread grows from under 1 mm to 6 to 9 mm in 1 s (22 trials, computed here) | height by the third bounce (15% error) |
| Push | 5.2 to 12.5% ([MIT](https://arxiv.org/abs/1604.04038)) | after one push without looking |
| Solid tumbling on a slope | start within 0.5 mm; ends about 13 mm and 21° (median) apart after 311 mm (20 trials, computed here) | about one tumble |
| Dice | 123 filmed throws from 15 cm: predictable briefly, then not, "at times < 1 s" ([Koutsoyiannis and others](https://www.itia.ntua.gr/en/getfile/1394/1/documents/2013Kos_DiceGame_1.pdf)) | under a second |
| Whole robot task | same start, same outcome 71.4% of the time ([TwinTrial](https://arxiv.org/abs/2612.26425)) | from the start: use probabilities |

- Near-simultaneous impacts (a flat box landing on two corners) are "extremely sensitive to the order" in which they happen. The authors propose predicting the *set* of possible outcomes instead of one ([Halm and Posa](https://arxiv.org/abs/2103.15714), theory).
- **Toy calculation (computed here, not a measurement):** a 10 cm square, friction 0.2, dropped 200 times from 15 to 30 cm at 0.5 to 1.5 m/s, with the start angle misjudged by 0.5°. Share landing on a different face: 0% if hardly bouncy (0.1), 2% at 0.3, 24% at 0.6. With 2° error: 2, 9 and 49%. In this toy, bounciness decides how fast prediction dies, more than contact as such.
- **Feedback between tries.** A robot whipping a rope hit targets within 2.6 cm in reality, in 10 tries or fewer, after training only in simulation, by correcting from its last miss ([Iterative Residual Policy](https://arxiv.org/abs/2203.00663), makers). A cast without correction missed by [8 to 14% of rope length](https://arxiv.org/abs/2111.04814).
- **Feedback during contact.** A rough sliding model with fast correction recovered a pushed object from shoves ([Hogan and Rodriguez](https://arxiv.org/abs/1611.08268)). Across four simulated and two real tasks, programs that react most often did best, given enough memory of the recent past ([reactive policies](https://arxiv.org/abs/2608.15938), university lab).

### Inferences

- Prediction only has to outlast the gap until the next look. In contact, with a camera, that's a fraction of a second, and rough physics suffices.
- Prediction keeps its full value in four places: before letting go (throws, drops), during an impact of a few milliseconds, before an act that can't be undone, and for saying how likely success is.
- So the skill to build is an honest range, not the last millimetre.

### Gaps

- I found no published table of "prediction horizon per kind of contact"; the one above is assembled here from separate tests of unequal quality.
- Dust, humidity and wear show up only as scatter; no source separates what's knowable from what isn't.

## What was searched, and how far to trust "not found"

arXiv, Hugging Face papers, GitHub, OpenAlex and 7 web searches. arXiv's search and OpenAlex often refused requests, so older work is thinly covered and "not found" is weak evidence.

## Verdict for Demiurge

1. **What it gives that the others don't.** A number *before* the act that reality can contradict, plus free practice in a copy of the world. A miss also points to the cause: friction, weight, timing or the model itself.

2. **Best proof in the real world.** For motion: two of three untuned engines within about 0.6 times the real scatter on a sliding metal block, 20 real trials, tested independently of the engine makers ([GAUGE](https://arxiv.org/abs/2608.05948); that scatter is mostly release timing). For usefulness: physics plus a learned correction put unseen objects in the right box in 82.3% of real throws against 58.5% for physics alone, 1,000 test steps per method, by the makers ([TossingBot](https://arxiv.org/abs/1903.11239)).

3. **Where it breaks.** On things that hit, fold or must be understood from a few touches. Agent-built copies of three real scenes missed 61 unseen pushes by a median of 14 to 20 mm, and at best 32% fell within twice the noise ([agent-built twins](https://arxiv.org/abs/2612.45572)). Cloth and foam errors are roughly 8 to 128 times the scatter with untuned engines, apart from simple stretching of cloth ([GAUGE](https://arxiv.org/abs/2608.05948)). Video models are wrong about gravity itself.

4. **What it costs.**
   - *Leaders:* about [500 hours](https://arxiv.org/abs/2602.15922) of people steering robots for one 14-billion model that needs a server to run live; over [12,000 hours](https://arxiv.org/abs/2607.02642) of training data for another; [256 H100 chips](https://arxiv.org/abs/2610.10515) (32 × 8) for a mid-size run. No published totals in money.
   - *Small team:* engines and data free; the cube set is 9 MB, GAUGE 13 GB. Fitting two or three parameters runs on a laptop processor. A photo-real scene takes [under an hour](https://arxiv.org/abs/2512.16881) on an RTX 4090; a laptop card may be tight (not tested). The real cost is careful measuring: my guess is one to two days per object and contact type.

5. **What a small team could do that large labs neglect.** Four cheap things I rarely or never saw: commit a range beforehand and count how often it holds; repeat one real act 20 times first to get the noise floor; test only on conditions not used for fitting; question the benchmark's inputs (the ball's bounciness was off by 0.15). A public curve of error against number of touches, for several engines and one learned model, would be new as far as I found.

6. **Smallest experiment (two weeks, under about $100 by my estimate).**
   - *Week 1, no hardware.* On GAUGE's 30° slide and ball and on the 570 cube tosses, fit the home-made engine, MuJoCo and one other on 1, 3 and 10 trials (30 too for cubes). Commit 90% ranges, score on the rest. Rivals: the plain average, the textbook formula, the nearest earlier trial.
   - *Week 2, a ramp, a block, a ball, a ruler and a slow-motion phone.* Ten practice runs, commit ranges for another height, 20 test runs of each. If the ranges are honest, at least 16 of 20 should hold; an honest 90% range passes that 96% of the time (binomial sum, computed here).
   - *Drop it if,* after three rounds of correction, fewer than 16 of 20 hold on the plain slide; or the ranges must be more than three times wider than the real scatter to hold; or, with the same number of touches, the plain average or nearest earlier trial does as well at the new height. Drop only the home-made engine if MuJoCo is clearly better on the same tests.

7. **Bet.** Bet on written physics with a few values fitted from about ten real touches, a small learned correction where a bias remains, and an honest range as output; borrow scene copying for ranking programs, and only watch video world models. Sure: high for slides and simple bounces, medium for pushing and grasping, low for cloth, foam and general tasks, where feedback has to carry the load.
