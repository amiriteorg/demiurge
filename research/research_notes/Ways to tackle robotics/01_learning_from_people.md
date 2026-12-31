# Robots that learn by copying people

Notes of 2026-12-31. The question: what each source of human example is worth per dollar and per hour, how far copying gets a robot in new places, and what a small team can do with it.

**Words used.** A *policy* is the program that turns camera pictures into robot motion. *Imitation learning* trains it on recorded human examples (*demonstrations*). *Teleoperation* means a person steers the robot. A *vision-language-action model* (VLA) is a large policy that starts from a language model that can see. A *world-action model* also predicts the next video frames. *Pretraining* is the big first round of learning, *fine-tuning* the small second one on your own task. *Zero-shot* means without any example of the task. *First-person video* is filmed from a person's head.

**Labels.** *Independent* = tested by someone who didn't make the model. *Makers* = tested by the people who made it. *Claim* = company blog or price list. *Computed* and *inferred* are mine.

## 1. How do the sources of human example compare?

### Takeaway

Recording with a hand-held gripper is about three times faster than steering a robot and up to three times cheaper to buy. Video of bare hands is about ten times faster and 5 to 60 times cheaper. Both teach where to reach, but not how hard to press. The best-supported recipe is much varied human data first, then a little data from the real robot, with the robot's share spent on the moments of contact.

### Cited Findings

| Source | Equipment | Price of one recorded hour (claims, late 2026) | Speed against steering a robot | Real-robot result |
|---|---|---|---|---|
| Steering the robot | From a [$259 kit](https://arxiv.org/html/2607.24481) with two hobby arms to about [$60,000](https://arxiv.org/html/2503.03081) for a two-arm station | [$75 to $150 in China, $450 to $1,200 on a US list](https://robot-wiki.com/data-hardware/data-market/) | 1 | The reference |
| Hand-held gripper with camera | [$371 (UMI, 2024)](https://arxiv.org/html/2402.10329), [under $200 plus a headset (YUBI)](https://arxiv.org/html/2606.10244), [$25 plus an iPhone Pro (Stick-v2)](https://arxiv.org/html/2409.05865) | [$45 to $60 in China, $375 to $600 on a US list](https://robot-wiki.com/data-hardware/data-market/) | [more than 3 times](https://arxiv.org/html/2402.10329) | 90% in new homes, 78% on ten two-arm tasks (below) |
| Exoskeleton or glove | [$600 (AirExo-2)](https://arxiv.org/html/2503.03081) | [$225 to $1,800 for hand and touch data, US list](https://robot-wiki.com/data-hardware/data-market/) | [4.6 times (DexWild)](https://arxiv.org/html/2505.07813) | [68.5% in unseen places, almost four times robot-only data](https://arxiv.org/html/2505.07813) (makers) |
| First-person video of bare hands | Glasses or a phone | [$2.25 to $15](https://robot-wiki.com/data-hardware/data-market/) | [1,400 examples an hour against 135](https://arxiv.org/html/2410.24221) | 2.5% to 67.5% after a change of light and tablecloth (below) |
| Internet video | None | Close to free | Not applicable | No clean real-robot test found |

The price column comes from one secondary page that collects sellers' lists and Chinese press reports. Sellers count hours differently, so treat it as an order of magnitude.

**Hand-held grippers**

- *Robot Utility Models* (makers, real, 2,950 tries): about 1,000 examples per task from about 40 places, collected with a $25 tool. In 25 new environments with new objects the robot reached 74.4%, and [90% once a vision-language model checked the result and let it try again](https://arxiv.org/html/2409.05865). It needed 1.31 tries on average. The checker wrongly reported success in 4.8% of cases.
- *AIRoA-0* (makers, real, November 2026): 16,151 hours recorded with the open YUBI gripper, no robot data at all, then 3 to 26 hours per task. It averaged [78% on ten two-arm tasks at a site where nothing had been recorded](https://arxiv.org/html/2611.03815), against 14 to 27% for four other models trained on the same examples. Only 15 tries per task, with partial credit.
- *HiFi-UMI* (makers, real, 640 tries for the two VLAs): with accurate enough tracking, hand-held examples recorded elsewhere [matched steered examples recorded in the test scene](https://arxiv.org/html/2607.25895), within about 3 points.
- **Against that:** in jobs with contact, hand-held data alone reached [13.3% on inserting a pipe, against 63.3% with steering](https://arxiv.org/html/2606.26603) (30 tries each). Adding short steered examples only for the contact phase gave 50%. Simply mixing both kinds gave 6.7%, worse than either.
- A small team's version (makers, real, 50 tries per condition): [99.7 hours over 53 objects, five collectors](https://arxiv.org/html/2611.03779). Without examples of the new object the robot managed 7%. With 1.5 to 2.4 hours of them it managed 57%, against 35% without the 92-hour base. A thin wire stayed at 4 to 6%.

**Bare hands on video**

- *Open-HumanWAM* (makers): with 50 robot examples per task, a model first trained on 50,000 hours of human video reached [67.5% after light and tablecloth changed, against 2.5% without it](https://arxiv.org/html/2611.06817) (40 real tries each). Without any example of the task, adding 45,900 human hours to 14,600 robot hours raised real success from [20.0% to 30.5%](https://arxiv.org/html/2611.06817) (200 tries each).
- *Physical Intelligence* (makers): human video helped [only after the model had already seen diverse robot data](https://arxiv.org/html/2512.22414). With little robot pretraining the gain was nil. For clearing a table, human data alone gave 25%, data from the target robot 65%.
- *EgoStudy*, a controlled study (simulation): going from 1% to 100% of a large corpus raised success only from [38.3 to 43.8%](https://arxiv.org/html/2611.30490). More video improved the wrist's path more than the fingers.
- *Ego4WAM* (makers, real): human examples of a new object raised success on it [from 10 to 60%, but of a new scene only from 0 to 20%](https://arxiv.org/html/2609.40341).

**Between robots, and from the internet**

- Leaving out data from other robots [clearly hurt π0.5](https://arxiv.org/html/2504.16054), a widely used VLA. But pooled sets such as Open X-Embodiment also teach [shortcuts, because each part comes from few places](https://arxiv.org/html/2508.06426).
- Video without any hand labels still helped in simulation: [3.15% to 9.45% success](https://arxiv.org/html/2609.40341) on a hard benchmark.

### Inferences

- **Human hours against robot hours (computed, simulation).** One study found that 17,500 hours of human video gave [about 90% of the gain of 8,300 robot hours](https://arxiv.org/html/2612.15069). At $3 to $15 against $75 to $150 an hour, that is $53,000 to $263,000 against $623,000 to $1.2 million. That overstates the gap, because part of those robot hours was simulated. A second study found human video [better than robot data from 500 hours on](https://arxiv.org/html/2611.06817). They disagree on size, but both point to human video being cheaper per point.
- **It still isn't cheap.** The 10.5 real points above cost 45,900 hours. At those prices that is $13,000 to $66,000 per point (computed). A small team should download this, never record it.
- HiFi-UMI and the pipe result fit together: a hand-held gripper records where the hand went, not where it was pushing to go. In free space the two agree. In contact they don't.

### Gaps

- No independent test compares all five sources on the same tasks with the same budget. Almost every comparison above comes from the makers of one of them.
- I found no real-robot test that isolates plain internet video.

## 2. What do the scaling curves say?

### Takeaway

The curves rise with the logarithm of the data: each tenfold gives a roughly fixed gain, so every further point costs more. More examples of the same scene stop helping after about 50. New places and objects are what count.

### Cited Findings

- **Places and objects** (authors' own test, more than 15,000 real tries, hand-held gripper). Success in new places follows [a power law in the number of places and objects, while extra examples per place soon add nothing](https://arxiv.org/html/2410.18647). The recommended recipe is 32 places, each with its own object and 50 examples. Four people collected that for two tasks in one afternoon, and four tasks reached about 90% in unseen places with unseen objects.
- **The tail is long.** By the same fit, going from a score of 0.9 to 0.99 on one task would take [1,191 places instead of 32](https://arxiv.org/html/2410.18647). The authors haven't checked this prediction.
- **Homes** (makers): π0.5 improved as its training grew from [3 to 104 homes, and then did about as well as a version trained in the test homes](https://arxiv.org/html/2504.16054).
- **Human video, real robot.** Dyna trained the same model on 1,000, 10,000, 100,000 and one million hours, then on at most 10 robot hours per task. The mean score over 14 tasks rose [20, 28, 45, 53%](https://www.dyna.co/dyna-2). Makers' blind test, 10 tries per task (12 for one). One task, turning a key in a lockbox, stayed at zero until a million hours and then reached 90%.
- **Human video, simulation.** Each tenfold adds [4.4 points in the training scene and 10 to 16 in changed scenes](https://arxiv.org/html/2611.06817).
- **Hand-held data.** Each doubling lowers the prediction error by [about 2.4%](https://arxiv.org/html/2611.03815). That is a very flat curve: halving the error would take about 29 doublings (computed).
- **Model size.** Generalist reports that [small models of about 1 billion parameters stop absorbing data while those of 7 billion keep improving](https://generalistai.com/blog/nov-04-2025-GEN-0). This is a claim about its own 270,000 hours.
- **What kind of change hurts most.** With hand-held data, a new position or layout cost more than a new object: a progress score of [59.6 fell to 53.5 with new objects, 45.3 with new layouts and 40.2 with both](https://arxiv.org/html/2606.10382) (ten real tasks, three models).
- **Choosing what to vary.** Measuring a small curve for each factor (light, table, camera, distractors) and collecting only along the steepest one gave [up to 26 points more in new places](https://arxiv.org/html/2505.07728) for the same budget (authors, real).
- **On one cheap arm, one place.** A small policy went from [1 of 40 with 12 examples to 18 with 50 and 37 with 100, then stayed there at 200](https://arxiv.org/html/2610.37170).

### Inferences

- **Do they bend?** On a normal scale, yes, strongly. On a logarithmic scale, not visibly yet. Dyna's steps are +8, +17 and +8 points per tenfold, but with 142 tries per model the uncertainty is about 4 points, so a flattening at a million hours can't be read from it.
- About 90% on one narrow task costs a day or so. By the authors' fit, the last few points cost nearly forty times more places. That is why I don't see copying alone leading to a trustworthy robot.
- Many papers plot prediction error instead of success. That curve is smoother, and it doesn't say what share of the tasks gets done.

### Gaps

- No independent group has repeated any of the large curves. The data and models behind most are closed.
- I found no curve in which success, in an unseen place, passes 95% by adding data alone.

## 3. What works with very little data?

### Takeaway

For one easy task in a fixed spot, a small policy with 100 examples keeps up with a large model. With fewer examples, or over a mix of harder tasks, the large open model π0.5 leads. For many simple tasks with one example each, storing the examples and replaying the best match won, in its authors' own test.

### Cited Findings

**Small against large, independent, on hobby arms (SO-101)**

| Policy | Size | ArmnetBench: 12 tasks, 50 examples each, 360 tries per policy | One task, successes at 12 / 50 / 100 examples (of 40 tries) | Four tasks, 100 examples each, 80 tries |
|---|---|---|---|---|
| ACT (2023, from scratch) | 80 million | 19.2% | 1 / 18 / 37 | 33.8% |
| Diffusion policy (2023, from scratch) | Small | 26.7% | 25 of 50 tries at 50, 6 of 30 at 100 | Not tested |
| SmolVLA | 450 million | 15.0% | 21 at 50, 14 at 100; never started moving in 47% of all tries | 32.5% |
| GR00T N1.7 | 3.1 billion | 29.4% | Not tested | Not tested |
| π0.5 | 3.6 billion | **47.6%** | 16 / 27 / 30 | **56.3%** |
| MolmoAct2 | 5.4 billion | 18.9% | Not tested | Not tested |

Sources: [ArmnetBench](https://arxiv.org/html/2607.24481), [From 12 to 200 demonstrations](https://arxiv.org/html/2610.37170), [SO-101 benchmark](https://arxiv.org/html/2606.08881).

- No policy managed [to press a cable into its clip, 0 of 210](https://arxiv.org/html/2607.24481). ACT fell to 2.5% on two-arm tasks.
- **How you fine-tune matters more than how much data you have.** Training π0.5's action part gave 130 of 200. The memory-saving method with the library's default settings gave [4 of 110](https://arxiv.org/html/2610.37170).
- **Ten tries prove nothing.** The same program tested twice differed by [2 in 10 on average](https://arxiv.org/html/2610.37170). RoboChallenge saw a success rate move [between 0 and 100% with the person setting up the scene](https://arxiv.org/html/2510.17950).

**One example per task**

- *MT3* (Science Robotics, authors, real). It stores each example, finds the one whose object looks most alike, moves the hand to the same relative pose and replays the motion. No training. [1,000 tasks were taught in under 24 hours of human time: 78.25% on them (2,000 tries), and 68% on 100 tasks with unseen objects (200 tries)](https://arxiv.org/html/2511.10110). With three examples per task it beat every trained alternative at 50.
- Its limits: it can't correct itself on the way, millimetre insertion fails, and cloth is hard. Most failures came from finding the object, its pose or the right example. The code is [open under the MIT licence](https://github.com/kamil-dreczkowski/learning_thousand_tasks).
- *Showing it once by hand.* In-context models watch one video and act without retraining: [55.8% on six real tasks from a bare-hand video](https://arxiv.org/html/2612.09104) (20 tries each), and [at least 40% on unseen tasks](https://arxiv.org/html/2612.06043) for another (10 tries per setting). Both makers, both December 2026.
- **An uncomfortable result.** Looking up a handful of similar stored examples and reusing their motions reached [91.7% on LIBERO, a widely used simulated test, without training a policy](https://arxiv.org/html/2611.13160). With only the single nearest example it was 78.6%. The lookup also lost least of all methods compared when scenes changed. So part of what large models show there is lookup.

**Correcting instead of showing**

- *Live imitation* (makers, real, December 2026): the person takes over when the robot errs, and the policy retrains while it runs, from zero. Seven of nine two-arm tasks reached [88 to 100% within 17 to 40 minutes of switching the robot on](https://arxiv.org/html/2612.16126), some with reinforcement learning added. It used two data-centre cards and 16 tries per figure. On four further tasks it reached 88 to 100%, while twice as many plain examples gave 56 to 81%.
- *RaC* (makers, real): examples of backing out and retrying beat the earlier best with [ten times less collection time](https://arxiv.org/html/2509.07953).

### Inferences

- Taken together, the three independent small-arm tests say: a small model is a fine baseline for one easy, fixed task, π0.5 is better over several tasks, and SmolVLA, the obvious pick for a laptop, was never clearly better than the best policy trained from scratch.
- Replay gives something large models don't: before moving, it knows how far the scene is from the nearest example. That distance is a natural signal for "how likely am I to succeed". Nobody I found has tested it that way on a real robot.

### Gaps

- MT3 needs a depth camera with exact calibration and was tested on an industrial-grade arm. Whether it holds on a cheap arm with a few millimetres of play is unknown.
- None of the small-arm tests above measured new places.

## 4. How far does copying get in unseen places, according to independent tests?

### Takeaway

On a familiar robot, with simple one-step tasks in a lab that wasn't in the data, robot models finish 37 to 68%. A person steering the same arm finishes 96%. With several steps, everything autonomous falls below 40%. The two best entries on the 30 December board are general language models without robot training, which is the strongest argument against copying as the main road.

### Cited Findings

| Test | Who | Best copied policy | Person steering | Note |
|---|---|---|---|---|
| [PhAIL paper](https://arxiv.org/html/2612.16633), 289 everyday tasks, 3,788 tries, blind | Independent company | 68.3% (FLUX-mimic-x, starts from a video model) | 95.6% | Open VLAs: 36.6 to 51.7% |
| [PhAIL board, 30 December](https://phail.ai/) | Same | 69.9% | 99.6% | GPT-6.3 Astra, no robot training: 87.6% |
| [RoboDojo](https://arxiv.org/html/2607.04434), 18 real two-arm tasks | Benchmark authors | 12.8% (π0.5) | 100% | Separate simulated test with changed scenes: 9.3% at best |
| [ArmnetBench](https://arxiv.org/html/2607.24481), 12 tasks on cheap arms | Armnet, runs an arm farm | 47.6% (π0.5) | Not measured | 50 examples per task |

- On tasks of two or three steps the best copied policy finished 7 of 18, and the best language model 2 of 8, against [19 of 23 for a person](https://arxiv.org/html/2612.16633).
- The language models are slow: the leader does 0.60 tasks a minute, a person 1.94, and the best copied policy [2.92, faster than the person](https://phail.ai/).
- **Makers' numbers don't travel.** MolmoAct2 reached [87.1% without fine-tuning in its makers' test](https://arxiv.org/html/2605.02881) (five tasks, 15 tries each, partial credit). On the same kind of robot PhAIL measured [41.5% over 482 tries](https://arxiv.org/html/2612.16633).
- Simulated rankings predict real ones only weakly: [rank agreement 0.42 to 0.50, where 1 is perfect](https://arxiv.org/html/2612.16633).

### Inferences

- PhAIL's tasks are worded like those in DROID, a public set, and its arm, gripper and cameras are the ones most models trained on. So "unseen" here means a new lab and new objects, not a new body. RoboDojo's 12.8% is a warning about harder tasks on other bodies.
- Copying gives speed and fine contact habits. Language models give understanding. The board suggests combining them (see the notes on planning and code-writing agents).

### Gaps

- PhAIL sells evaluations and its method paper is its own. No second group has repeated its board.
- RoboArena's own leaderboard didn't load. The public data hold [3,879 paired sessions up to July 2026](https://arxiv.org/html/2612.02846), so it gives preferences, not success rates.
- I found no independent test in ordinary homes. The home results are all makers' tests.

## 5. Which open models and datasets exist, and does a 12 GB laptop do?

### Takeaway

An RTX 5070 Ti laptop with 12 GB trains the small policies and runs most open VLAs. It can't fine-tune the ones that win. Renting for that costs tens of dollars per task, so memory isn't the real obstacle.

### Cited Findings

| Model | Parameters | Licence of the weights | Run on 12 GB? | Fine-tune on 12 GB? |
|---|---|---|---|---|
| ACT | [80 million](https://huggingface.co/docs/lerobot/act) | You train it yourself; code [Apache 2.0](https://github.com/huggingface/lerobot) | Yes | [Yes, 2 to 6 GB](https://huggingface.co/docs/lerobot/hardware_guide) |
| Diffusion policy | Small | Same | Yes | [Tight, 8 to 14 GB](https://huggingface.co/docs/lerobot/hardware_guide) |
| SmolVLA | [450 million](https://huggingface.co/lerobot/smolvla_base) | Apache 2.0 | Yes, [1.3 GB](https://arxiv.org/html/2606.08094) | [Tight, 10 to 16 GB](https://huggingface.co/docs/lerobot/hardware_guide); smaller batches |
| GR00T N1.7 | 3.1 billion | [NVIDIA Open Model License, commercial use allowed](https://huggingface.co/nvidia/GR00T-N1.7-3B) | Yes, [6.3 GB](https://arxiv.org/html/2606.08094) | [No, 24 to 40 GB](https://huggingface.co/docs/lerobot/hardware_guide) |
| π0.5 | 3.6 billion | Code [Apache 2.0](https://github.com/Physical-Intelligence/openpi); the [LeRobot copy](https://huggingface.co/lerobot/pi05_base) is tagged Gemma | Yes, [5.9 GB, 0.25 s per call](https://arxiv.org/html/2606.08094) | [No: over 22.5 GB for the light method, over 70 GB in full](https://github.com/Physical-Intelligence/openpi) |
| MolmoAct2, SO-101 version | 5.4 billion | [Apache 2.0 by the LeRobot page](https://huggingface.co/docs/lerobot/molmoact2); the [model card](https://huggingface.co/allenai/MolmoAct2-SO100_101) names none | About 10.9 GB in 16-bit (computed): barely, or compressed | No |
| FLUX 3 Action, SO-101 version | 6.9 billion | [Own "Kommunity" licence, access on request](https://huggingface.co/black-forest-labs/flux-3-action-so101); I couldn't read it | Not as published | No |
| Cosmos3 Nano | 15.8 billion | [OpenMDW 1.1, commercial use allowed](https://huggingface.co/nvidia/Cosmos3-Nano) | No | No |
| AIRoA-0 | Not shown | [Access on request, tagged Gemma](https://huggingface.co/airoa-org/AIRoA-0) | Unknown | No, eight large cards for four hours |

The measured memory figures come from vla.cpp, a compact runtime, on an RTX 3060 with 12 GB.

**Datasets**

- [HubEgo-100K](https://huggingface.co/datasets/HubLabs/HubEgo-100K): 10,124 hours of people at work in [15,548 settings](https://arxiv.org/html/2611.21938), CC BY 4.0.
- [Egocentric-100K](https://huggingface.co/datasets/builddotai/Egocentric-100K) and [Open-HumanWAM-50K](https://huggingface.co/datasets/DAGroup-PKU/Open-HumanWAM-50K), first-person video, both Apache 2.0, access after a click.
- [HiFi-UMI-2K](https://huggingface.co/datasets/simple-world-lab/HiFi-UMI-2K): 2,000 hand-held hours, CC BY 4.0. [YUBI](https://huggingface.co/datasets/airoa-org/yubi-a0-16k-01-6k6): 16,151 hours under the association's own terms.
- [LeRobot community data](https://huggingface.co/datasets/lerobot/community_dataset_v3), Apache 2.0. One filtered selection holds [38,059 examples from 377 owners of SO-100 and SO-101 arms](https://arxiv.org/html/2605.02881).

**Costs of computing**

- ACT on 50 examples takes [30 to 60 minutes on a 24 GB gaming card](https://huggingface.co/docs/lerobot/hardware_guide).
- Fine-tuning π0.5's action part took [6,000 steps of 6.3 seconds on an 80 GB card](https://arxiv.org/html/2610.37170). At [$2.50 an hour](https://huggingface.co/docs/hub/jobs-pricing) that is 10.5 hours or $26 (computed).
- The Robot Utility Models took [24 to 48 hours on two such cards](https://arxiv.org/html/2409.05865): $120 to $240 (computed).

### Inferences

- The bottleneck for a small team is the person who records and resets, not the graphics card.
- "Open" often means open to download. Read the terms before anything commercial: three of the nine rows are gated or unclear.

### Gaps

- I didn't find a published test of any of these on an RTX 5070 Ti laptop. The table rests on memory figures from other cards.
- I didn't check licences of the training data behind the weights.

## 6. What does copying fundamentally not give?

### Takeaway

Copying learns what a person did, not why. It has seen few mistakes, so it doesn't know how to get out of them. It has no force in its data. It doesn't know when it will fail. Speed is the one supposed limit that turned out to be mostly solvable.

### Cited Findings

- **Small errors grow.** A proof from 2025 shows that even in a well-behaved system, any smooth, simple imitator can have [an error that grows exponentially with the length of the task](https://arxiv.org/html/2503.09722), whatever the algorithm, if it learns from expert examples alone. The way out is more spread in the examples or a less simple policy, such as predicting several steps at once.
- **Recovery.** On cheap arms, policies got out of their own mistakes in [3 to 31% of cases](https://arxiv.org/html/2606.08881) (independent). RoboDojo saw policies [carry on with inserting a key they had failed to align](https://arxiv.org/html/2607.04434).
- **Causes.** More information can make a copier worse, because it latches onto [signs that go with the action instead of causing it](https://arxiv.org/html/1905.11979). In the simulated LIBERO-PRO test, models above 90% fell to [0% when objects, positions or instructions changed, and kept grasping when the target had been swapped](https://arxiv.org/html/2510.03827).
- **Force.** Video and most hand-held grippers record no force. The cable clip (0 of 210) and the pipe (13.3 against 63.3%) are the measured price.
- **Speed.** Replaying cleverly ran up to [3.2 times faster than the examples on real robots](https://arxiv.org/html/2506.11948) (authors), and PhAIL's fastest policy beats its human operators.
- **Knowing its own chances.** A study of confidence in VLAs exists, but [only in simulation](https://arxiv.org/html/2507.17383). On recorded runs of real cheap arms, a failure alarm trained on one task ranked failures [little better than chance on another](https://arxiv.org/html/2611.11688). Updating it after every try helped.

**The best critics**

- Rodney Brooks: people use touch all the time, and there's no tradition of recording it. Trying to teach dexterity without being able to measure, store and replay touch is ["probably dumb. And an expensive mistake"](https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/).
- Sergey Levine, a leader of the field: video, simulation and hand-held grippers are ["sporks"](https://sergeylevine.substack.com/p/sporks-of-agi), cheap stand-ins that work only where person and robot happen to match. Stronger models notice the difference more, not less. He has an interest, since his company collects robot data. The 2026 results above partly contradict him.
- Ken Goldberg: vision and language models were trained on [about 100,000 years' worth of data](https://robotics.engineering.nyu.edu/event/ken-goldberg-talk/). [Classical engineering should do the first work](https://www.science.org/doi/10.1126/scirobotics.aea7390), so that robots gather data while useful. I could read only the abstracts.

### Inferences

- Two of these limits, recovery and self-knowledge, are cheap to attack: let the robot fail, record the correction, count the outcomes. That needs a robot and patience, not a data centre.
- The answer to Goldberg is no longer "impossible". A million hours is about 114 years of round-the-clock recording, and it exists. It just hasn't produced reliability: 53% of the possible score at Dyna.

### Gaps

- No study I found asks a copied policy for its chance of success before a real try and checks the answer. For this project that is the most important gap.

## Verdict for Demiurge

1. **What it gives that the others don't.** The shortest way from "a person can do this" to a robot doing it, for motions nobody can write down, without a simulator. It also has a measured recipe for new places: many places, few examples in each.

2. **Best proof in the real world.** Independent: PhAIL, blind, 3,788 tries on 289 tasks. The best copied policy finished [68.3% (200 tries)](https://arxiv.org/html/2612.16633), a person steering 95.6%. In new homes: [90% in 25 unseen environments, 10 tries in each, with retries](https://arxiv.org/html/2409.05865), but tested by its makers and only on five simple tasks. Generalist's [99% on several tasks with one robot hour each](https://generalistai.com/blog/apr-02-2026-GEN-1) is a company's claim, and that system also used reinforcement learning.

3. **Where it breaks.** Several steps in a row: 7 of 18 for the best copied policy. Contact: 0 of 210 on the cable clip. Real two-arm tasks: [12.8%](https://arxiv.org/html/2607.04434) at best on RoboDojo. Changed light and tablecloth: [2.5%](https://arxiv.org/html/2611.06817) without large-scale pretraining. And it doesn't know beforehand.

4. **What it costs.**
   - (a) *Leaders:* 100,000 to a million hours. A million hours at the cheapest bulk prices is about $2 to $4 million before labelling (computed), plus large clusters: NVIDIA's 20,854-hour run used [256 top-end cards](https://arxiv.org/html/2602.16710).
   - (b) *Small team, one task in one place:* an arm kit and cameras for about $350, 100 examples in [about two hours](https://robot-wiki.com/data-hardware/data-market/), an hour or two of training on the laptop (inferred from a 24 GB card).
   - (c) *Small team, one task in any place:* 1,000 to 1,600 examples from 32 to 40 places, two to four person-days with a hand-held gripper (estimate), and $120 to $240 of rented computing. AI agents can't do those person-days.

5. **What a small team could do that large labs neglect.**
   - Ask for the chance of success before every try and publish how often it was right. I found nobody doing this on real robots.
   - Use replay of the best-matching example as a serious method, with its distance as the confidence signal. It needs no training and can be read by a person.
   - Record failures and corrections instead of only clean examples.
   - Report 40 or more tries with the place named. Most papers report 10 to 20.

6. **The smallest experiment** (about $350, two weeks, belongs at rung 4 or beside it).
   - *Kit:* an [SO-101 pair at $259, a scene camera at $52, a wrist camera at $19 and clamps](https://arxiv.org/html/2607.24481), about $346.
   - *Task:* put a named object into a bowl. Record 160 examples in one place with one object (set A), and 160 spread over 8 places with 8 objects (set B). At about 45 examples an hour that is one long day.
   - *Compare four things:* ACT trained on A, ACT trained on B, nearest-example replay on B with no training, and the published SO-101 version of a large model as it comes, on a rented card.
   - *Test:* 4 new places with new objects, 10 tries in each, so 40 per method, in random order. Before each try, commit the chance of success. For replay it comes from the distance to the nearest example. MT3 used a depth camera; I assume one calibrated plain camera over a flat table is enough here, and that is untested.
   - *Drop copying as our main road if* set B stays under 50% in the new places, or beats set A by less than 20 points, or the committed chances are no better than always naming the average. Keep it as a tool if only the third fails.
   - *What 40 tries can show (computed):* a true 60% passes the 50% line in 93 of 100 cases, a true 35% in 4 of 100. A gap of 30 points is visible, one of 20 is borderline.

7. **Borrow.** Take the open arm software, the rule of many places with few examples each, replay, and correction during the run, but don't bet on collecting data: large labs have hundreds of thousands of hours, the best copied policy still finishes only about two thirds of simple tasks, and two models without robot training have passed it. Sure of "don't bet on data": high. Sure that replay with a confidence signal will work for us: low, which is why the experiment is worth its price.
