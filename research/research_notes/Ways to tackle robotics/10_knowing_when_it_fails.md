# Knowing when it will fail, and measuring robots honestly

*Round two, researcher 10. Written 2026-12-31.*

**Short answer.** Watching a robot fail while it moves is a crowded field: a December 2026 survey counts 157 papers on the uncertainty of robot foundation models, 115 of them from 2026 — [survey](https://engrxiv.org/preprint/view/9061). Saying the odds **before** the first movement, on real tasks nobody tuned for, and being scored on it, is a different thing. We found nobody doing it. Where published numbers let us check the "before" part, it is worth about nothing: no better than quoting the average.

**Words used here**

- *Calibrated*: when it says 80%, it works 80% of the time.
- *Brier score*: the average squared gap between the stated probability and what happened (1 or 0). Lower is better.
- *Skill*: how much smaller that gap is than for someone who always states the plain average. Zero means no information, and negative means worse than quoting the average.
- *Balanced accuracy*: the average of "failures caught" and "successes left alone". A coin gets 50%.
- *Area under the curve (AUC)*: how well a score ranks failures above successes. A coin gets 50.
- *Policy*: the program, usually learned, that turns camera pictures into movement.

## 1. Can a robot say beforehand whether it will succeed?

### Takeaway

For one narrow act, picking things up, yes, and it has paid off since 2017. For general robots told a task in words, the published "before" forecasts carry almost no information about the single try. No system was found that states a probability before each real try on unseen tasks and gets scored on it.

### Cited Findings

**Picking, where it works**

- Dex-Net 2.0 (2017) judged each planned grasp before closing the gripper. On 40 household objects it had never seen, 68 of the 69 grasps it called robust held. Real robot, makers' own test — [Dex-Net 2.0](https://arxiv.org/pdf/1703.09312).
- Amazon trained a small "will this pick work" model on 394,000 real picks. AUC was 75 to 85. In a live comparison of about 1.16 million picks per method, choosing picks by predicted success raised success from 92.24% to 93.73%, which cut failures from 89,866 to 72,789. The paper reports how well it ranks picks, and doesn't show whether the stated probabilities were right. Makers' own test — [Amazon, 2023](https://arxiv.org/pdf/2305.10272).

**General robots, where it mostly doesn't**

- KnowNo (2023) lets a language model list possible next steps and ask a person when more than one is plausible. In 50 real table-top tries with a target of 75%, task success was 74%, with help asked in 92% of tries. In a kitchen the *plan* was right 87% of the time (target 85%) but the *task* worked only 76% of the time, with help in 67% of cases. The arm's own movements worked about 86% of the time, and the promise doesn't cover them — [KnowNo](https://arxiv.org/pdf/2307.01928).
- The main study of confidence before the first action (Columbia, reviewed, October 2026) covers 22 combinations of model and task set, 500 tries each, all simulated. Its authors say the same study on hardware "would require thousands of robot executions" — [Zollo and Zemel](https://arxiv.org/pdf/2507.17383).
- VLAConf (2026) is the closest real test. Three tasks, 151 real tries, average Brier score 0.16. The robot had been taught these tasks, and the table doesn't say at which moment of the run the forecast was taken — [VLAConf](https://arxiv.org/pdf/2605.29605).
- Disagreement among several copies of one policy, measured on the starting pictures, tracks which *tasks* are hard for it, with rank correlations from 0.44 to 0.71. That is simulated, per task, and not a probability — [velocity-field disagreement](https://arxiv.org/pdf/2606.18043).
- Asking a language model how sure it is doesn't help. Six open models were asked why a robot had failed. Their stated confidence "carries no information about correctness", and moving the "I don't know" option in the list changed refusals from 78–100% to 0–6% in three of six cases. Simulated failures — [When should a failing robot ask?](https://arxiv.org/pdf/2609.21942).

**"Simulate it first"**

- Google predicted success rates by editing camera pictures to show new lighting, objects and heights. Over 12 changed conditions and more than 500 real tries, the average error was 10 and 19 points for two policies. The authors say this is about the noise of 20-try measurements — [Predictive red teaming](https://arxiv.org/pdf/2502.06575).
- Google's video model ranked eight policies well against 1,600+ real tries (correlation 0.88), but its predicted success rates were too low in absolute terms — [Veo evaluation](https://arxiv.org/pdf/2512.10675). The survey reports that the correlation falls to 0.56 when the objects change — [survey](https://engrxiv.org/preprint/download/9061/14625).
- An audit of such evaluators found that 25 of 36 published correlations can't rule out zero — [Selection regret](https://arxiv.org/pdf/2612.47170).

### Inferences

- **"Before" forecasts have almost no skill (our calculation).** Always stating the average success rate p gives a Brier score of p × (1 − p). Example: 88% success gives 0.88 × 0.12 = 0.106.

| Source | Cases | Skill of the published forecast against "always say the average" |
|---|---|---|
| Zollo and Zemel, Table 5, raw first-step confidence, simulated | 22 | Worse in all 22 |
| VLAConf, Tables VII and VIII, before moving, changed conditions, simulated | 22 | Between −5% and +3% |
| VLAConf, same tables, while moving | 22 | +56% to +89% in 20 of 22, −4% in two |
| VLAConf, Table V, real robot, 151 tries | 3 tasks | −37%, −1% and −9%. Together 0.158 against 0.146 for the averages |

- The averages come from the same tries they are scored on, which flatters them a little. Leaving each try out of its own average gives 0.152, still better than 0.158.
- So a low "calibration error" proves little. A forecaster that always says the average is perfectly calibrated and useless. Skill has to be reported beside it.
- The jump once the robot moves may partly be the clock. In that study's experiment on asking for help, runs end at success, so one that is still going late has probably failed.
- Part of the failure may be unknowable from the first picture, because it depends on millimetres and friction. Then the honest answer is a middling number, and a small test touch would tell more than a bigger model.
- General robots still succeed rarely: 23 of 180 real tries for the best policy in [RoboDojo](https://arxiv.org/pdf/2607.04434), and at most 13% in open tasks at 124 sites in [RoboColosseum](https://arxiv.org/pdf/2611.02497). There, "it will fail" is a safe forecast. Forecasts are only worth scoring where the outcome is in doubt.

### Gaps

- **How open is the ground?** We searched arXiv, its metadata, OpenAlex and the web with about ten different phrasings. We found no real-robot work that commits a probability before each try on unseen tasks and scores it against the plain average. That is absence in our search, not proof. OpenAlex and two other search services cut us off during the day.
- We found nothing public on calibration from warehouse picking companies, who probably have the best data.

## 2. Noticing failure while it happens

### Takeaway

Monitors now work well on tasks and policies they were trained on, and much less well elsewhere. In the one side-by-side hardware comparison we found, the best of 12 reached 74% balanced accuracy, and typical alarms were 4 to 15 seconds away from the real moment of failure.

### Cited Findings

| Monitor | Real-world test, by its makers unless noted | Result |
|---|---|---|
| [Sentinel](https://arxiv.org/pdf/2410.04640) (2024) | One task, 10 good and 10 failed runs | 95% accuracy |
| [SAFE](https://arxiv.org/pdf/2506.09937) (2025) | Franka arm, 13 tasks, 60 runs each | AUC 87 on known tasks, **64 on unseen ones** |
| SAFE | WidowX arm, 8 tasks, 532 runs | 89 known, 88 unseen |
| [FIPER](https://arxiv.org/pdf/2510.09459) (2025) | Two real and three simulated tasks | 78% accuracy overall |
| [Hide-and-Seek](https://arxiv.org/pdf/2605.30834) (2026) | xArm 6, 8 tasks | 91 to 97% balanced accuracy |
| [Foresight](https://arxiv.org/pdf/2606.23085) (2026) | Two arms, four settings | AUC 87 to 93 in the three settings where it came first |
| [Rewind-IL](https://arxiv.org/pdf/2604.16683) (2026) | Six long two-handed tasks | 95% balanced accuracy, where the older FAIL-Detect got 78 to 80% |
| [RoboMonitor](https://arxiv.org/pdf/2609.30715) (Siemens, 2026) | One packing task, 40 runs | Caught 15 of 18 failures, no false alarm |
| [REGAIN](https://arxiv.org/pdf/2612.43849) (2026), **not by the monitors' makers** | 12 monitors on the same 100 hardware runs | See below |

**What REGAIN found on hardware** ([Table E.3](https://arxiv.org/pdf/2612.43849)):

- SAFE scored the highest balanced accuracy, 74%, but caught only 55% of failures, and its alarms were 7.7 seconds off on average.
- The best on timing caught 78% of failures, 4.6 seconds off, at 66% balanced accuracy.
- Hide-and-Seek got 70%, against 91 to 97% in its own paper. The tasks and robots differ, so this is a transfer gap, not proof of a wrong claim.

**Where monitors break**

- *Unseen tasks.* In simulation, one widely used detector fell to chance or below on tasks left out of its training — [Introspective features](https://arxiv.org/pdf/2612.06308).
- *Another policy.* On a real arm, a detector trained on one policy scored 0.94 on a second. Trained the other way round, it scored 0.56 (AUC, on a scale to 1) — [Foresight](https://arxiv.org/pdf/2606.23085).
- *After an update.* A guaranteed safety limit held on 84% of data splits for the policy it was tuned on, and on 42% when its data came from another. Of 117 papers that measure uncertainty, only 7 carry it across a change of policy — [survey](https://engrxiv.org/preprint/view/9061).
- *Slow judges.* A leading chat model took 5.5 seconds per look. Showing it short windows instead of the whole history raised its false alarms from 9.9% to 89.3%, in simulation — [REGAIN](https://arxiv.org/pdf/2612.43849).

**Real probabilities during the run.** Training the forecast so that each moment's odds agree with the next moment's, a standard trick from reinforcement learning, gave Brier scores of 0.215 (Franka) and 0.153 (WidowX) on unseen real tasks, using SAFE's recordings — [Temporal difference calibration](https://arxiv.org/pdf/2604.20472).

### Inferences

- Against always saying the average, that is a skill of about 14% and 38% (computed: 1 − 0.215/0.25 and 1 − 0.153/0.248). It is the best evidence that real skill on unseen tasks is possible at all. It is averaged over the run, and the recordings were balanced to about half failures, so it isn't what a deployed robot would get.
- A guarantee tuned on one policy's runs is a warranty for that policy only. Any retraining voids it. A project that improves its robot weekly has to re-measure weekly, so measuring must be cheap.

### Gaps

- False alarms per hour in ordinary use: nobody we found reports them.
- "Failure" is judged by the makers' own rules in every paper, and those rules differ.

## 3. What is noticing worth?

### Takeaway

An alarm is worth only what you do next. Going back to a known good position helped clearly on a real robot. Handing over to a separate "rescue" program often did more harm than good. Improving the policy itself has so far cut failures at least as much.

### Cited Findings

- **Same alarm, two responses.** Rewind-IL returns the arm to a remembered good state and tries again. Over six real tasks, 20 tries each, success went from 66.7% to 80.0%, and with someone disturbing every run from 18.3% to 76.7%. With the *same* detector but a simpler way of going back, it was 66.7% and 20.8%: no gain. Makers' own test — [Rewind-IL](https://arxiv.org/pdf/2604.16683).
- **Rescue can harm.** REGAIN ran each system with rescue on and off from the same starts, in simulation. Success rose in 4 of 10 pairings, by at most 6.1 points, and fell in 5, by up to 22 — [Table IV](https://arxiv.org/pdf/2612.43849). Adding up the table gives 42 runs saved and 63 good runs spoiled (our sum).
- **Repair is hard.** The strongest agent repaired 33.1% of 750 failures. On real arms it managed 60% of one-armed cases against 28% for simply carrying on, and 27% against 17% with two arms, 15 tries per task. A tennis ball was out of reach 0.6 seconds after it dropped — [REGAIN](https://arxiv.org/pdf/2612.43849).
- **The false-alarm budget is tiny when the robot is good.** If the only response is to stop and start over, even a perfect, instant detector pays off only while it stops fewer than 2.0 to 3.3% of good runs. None of the five real monitors tested beat never interrupting, in 15 checks. Simulated, 128,340 branches — [RESCUE](https://arxiv.org/pdf/2610.13516).
- **Detect and retry in a factory-like cell.** In Siemens' 40 real packing runs, 13 of 18 failures were caught and repaired, giving 35 of 40 finished — [RoboMonitor](https://arxiv.org/pdf/2609.30715).
- **The rival: a better policy.** Physical Intelligence used a learned "how is this going" estimate to train, not to interrupt. It reports about half the failures and more than twice the throughput on its hardest tasks. Company claim with data — [RECAP](https://arxiv.org/pdf/2511.14759).
- **Cheap robots barely recover alone.** On the low-cost SO-101 arm, four policies recovered from 3 to 31% of their slips, 20 tries per task — [SO-101 benchmark](https://arxiv.org/pdf/2606.08881).

### Inferences

- The gain is largest where failures are frequent and reversible, and turns negative as the robot gets good. A robot that works 98% of the time needs a very quiet alarm.
- The same estimate serves three purposes: choose among actions (Amazon), train (RECAP), interrupt (monitors). The first two have the better evidence.
- Declining a task beforehand is the cheapest response of all, since nothing has been spoiled yet. We found no real-world measurement of it.

### Gaps

- No real-robot trial compared the same hours spent on a monitor with those hours spent on more training.

## 4. How to measure a robot honestly

### Takeaway

Most published comparisons are too small to show what they claim. The cure is known and cheap: more tries, random order, a scorer who doesn't know which program ran, a daily check run, and rules fixed beforehand.

### Cited Findings

**How many tries**

- Toyota's institute ran 1,800 blind, randomised real tries, 50 per task, policy and condition. It warns of "significant risk that many robotics papers are measuring statistical noise" — [TRI](https://arxiv.org/pdf/2507.05331).
- In another study, 100 tries each at 59% and 68% success did not settle which policy was better. Even the best possible test would need about 500 each for an 80% chance of an answer — [STEP](https://arxiv.org/pdf/2503.10966).
- Tests that let you look after every try and stop early, without cheating, cut tries by up to 32% against rival methods — [STEP](https://arxiv.org/pdf/2503.10966). Scoring partial progress rather than only pass or fail saves up to 70% against fixed-size tests — [Beyond binary success](https://arxiv.org/pdf/2603.13616).
- Adding simulation to pairs of real tries saved only 20 to 25% of the real ones — [SureSim](https://arxiv.org/pdf/2510.04354).
- A self-resetting cell ran about 850 tries a day with over 99% less human time — [AutoEval](https://arxiv.org/pdf/2503.24278).

**Drift**

- The same policy, from the same marked starts, went from 13 of 20 to **0 of 8** after a lab was reorganised — [Robot learning as an empirical science](https://arxiv.org/pdf/2409.09491).

**Blinding**

- RoboArena (seven universities, 612 paired comparisons, neither side told which policy ran) and RoboColosseum (5,699 at 124 sites) show it can be done at scale — [RoboArena](https://arxiv.org/pdf/2506.18123), [RoboColosseum](https://arxiv.org/pdf/2611.02497).

**Claims that didn't hold up**

- Models scoring over 90% on a standard simulated test fell to 0% when objects, positions or wording changed. Their movements stayed the same even when the instruction was garbage — [LIBERO-PRO](https://arxiv.org/pdf/2510.03827).
- A safety leaderboard's judge had a bug: it accused a robot that never moved of knocking over 87% of teapots. 26 of 30 entries are compatible with the faulty version — [Audit](https://arxiv.org/pdf/2611.39445).
- All working ones among 13 automatic judges were worse at telling near-misses from successes than obvious failures — [Near-misses](https://arxiv.org/pdf/2612.30279).
- An open success judge had a calibration error of 3% on its own robot type and 15% on unseen labs, which its author says openly — [RoboJev](https://arxiv.org/pdf/2610.33718).

**Fixing the rules in advance**

- Our search for "pre-registered" in robot-policy summaries on arXiv found six papers. The three we opened tested in simulation only, for example [AEGIS](https://arxiv.org/pdf/2606.06660).

### Inferences

Our own arithmetic, with exact 95% ranges:

| Result | What it really says |
|---|---|
| 16 of 20 | 56 to 94% |
| 40 of 50 | 66 to 90% |
| 160 of 200 | 74 to 85% |
| 59 tries, no failure | Fails less than 5% of the time |
| 299 tries, no failure | Fails less than 1% of the time |

- Telling 50% from 80% takes about 39 tries per side, 70% from 80% about 294, and 90% from 95% about 435 (5% error, 80% chance to detect).
- **Forecasts are cheaper to test than robots.** A robot that says 90% but succeeds 75% of the time is exposed within 50 tries with 84% probability, and within 100 with 99%.
- Pairing helps most: the same start, the same hour, both programs, random order.

### Gaps

- No study measured how much success rates wander from day to day on an unchanged robot. The 0 of 8 is one anecdote.

## 5. What other fields worked out

### Takeaway

Weather forecasting transfers most directly: state a number, wait, score it, compare with the plain average, publish. Pressure testing gives the second idea: a small, safe test before the real thing.

### Cited Findings

- **Weather.** For 249,486 one-day rain forecasts, the US weather service said 20.0% on average and it rained 23.0% of the time. Even so, several of its middle values were off. The same paper notes that quoting the long-run average "will be well calibrated, but not sharp", and scores skill against that average — [Bickel and others](https://ams.confex.com/ams/pdfpapers/161669.pdf).
- **Medicine.** Of large US heart trials published before 2000, 17 of 30 (57%) reported a benefit. After 2000, when all of them had to register their main outcome in advance, 2 of 25 (8%) did. The authors can't prove that registration caused it — [Kaplan and Irvin](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132382).
- **Aviation.** A simple, checkable program watches a complex one, or a pilot, and takes over only at the last safe moment. Its duties include staying quiet otherwise, called "nuisance freedom" — [Run-time assurance tutorial](https://arxiv.org/pdf/2110.03506). The fighter-jet version is credited with 12 saves by its maker — [Auto GCAS](https://www.lockheedmartin.com/en-us/products/autogcas.html).
- **Self-driving.** Rare harm needs huge numbers. To show a 90% cut in serious injuries takes about 56 million miles, and Waymo reported on 56.7 million. Written by Waymo staff — [Waymo](https://arxiv.org/pdf/2505.01515).
- **Pressure cylinders.** Many types must be re-tested at 5/3 of working pressure every 5 to 12 years — [49 CFR 180.209](https://www.law.cornell.edu/cfr/text/49/180.209). One that stays stretched by more than 10% of the total expansion is condemned — [180.205](https://www.law.cornell.edu/cfr/text/49/180.205).
- **Lifts.** Every five years the brake must hold 125% of the rated load. This is from a contractor's guide, since the standard itself is not free — [Lift test guide](https://materialift.com/guides/5-year-elevator-load-test).

### Inferences

- Weather offices get their answer the next day, thousands of times. That fast feedback is what a robot also has: a try takes a minute.
- A **proof test** for a grasp would be: close, lift one centimetre, tug, measure, and then restate the odds. It fits the finding in section 1 that information arrives once contact begins.
- Certification rests on margins and periodic tests, not on a model's opinion of itself. A robot's stated odds should never replace force and speed limits.

### Gaps

- The original 1977 study of weather forecasters wasn't open to us, so we used a later one.

## 6. Physical safety with probabilities

### Takeaway

A simple guard around a learned policy reliably cuts collisions on real robots, in tests of 10 to 20 runs. We found no formal proof that reaches the real machine: the proofs stop at the model. And where a plain planner could do the job, it alone was the most reliable.

### Cited Findings

| Method | Real test (makers' own) | Result |
|---|---|---|
| Learned policy with a certified planner as back-up — [DeSimplex](https://arxiv.org/pdf/2612.47515) | Wheeled robot, 20 runs per method | Learned only: 70% success. Combined: 95%. **Planner only: 100%**, but slower (27.1 against 23.1 s) |
| Same | Drone, 20 flights per method | A person had to step in 7 times (learned), once (combined), never (planner only) |
| Barrier around the arm — [Multi-link filter](https://arxiv.org/pdf/2609.40007) | SO-101 low-cost arm, 16 runs each | Touched the hazard in 3 runs instead of 11 |
| Learned "point of no return" — [Latent safety filter](https://arxiv.org/pdf/2502.00935) | Franka arm lifting an open bag of sweets, 15 runs each | Spilled in 26% instead of 73% of runs |
| Learned recovery switch — [Agile But Safe](https://arxiv.org/pdf/2401.17583) | Go1 robot dog, 10 runs per site | 9 or 10 of 10 |

- **Safety costs success.** One filter cut a policy's collisions from 68.2% to 2.0% of simulated runs, while task success fell from 49.8% to 30.6%. Its authors say their guarantees "do not extend through the unmodeled robot controller to the real robot" — [PRESAGE](https://arxiv.org/pdf/2612.14886).

### Inferences

- 3 of 16 still means anything from 4 to 46% (95% range). These are demonstrations of an effect, not safety cases.
- The verified fallback for a table-top arm is boring: limit current, speed and workspace, and stop. That needs no learning.

### Gaps

- No long-run accident rate for any learned policy behind a guard.

## Verdict for Demiurge

**1. What it gives that the others don't.** A number that can be checked. Every other way says "it works", while this one says how often, in advance, and shows when it was wrong. It also finds the faults in a simulator faster than watching videos does.

**2. Best proof in the real world.** For choosing actions by predicted success: Amazon, about 19% fewer failures over 1.16 million real picks per method, makers' own test — [Amazon](https://arxiv.org/pdf/2305.10272). For "it says yes and is right" on unseen objects: 68 of 69 grasps, makers' own test, range 92 to 100% — [Dex-Net 2.0](https://arxiv.org/pdf/1703.09312). There is no independent proof for general tasks. The best neutral test of monitors reached 74% balanced accuracy on 100 runs — [REGAIN](https://arxiv.org/pdf/2612.43849).

**3. Where it breaks.** On anything new. A leading monitor dropped from 87 to 64 on unseen real tasks — [SAFE](https://arxiv.org/pdf/2506.09937). The best real test of stated probabilities did no better than quoting each task's average (our calculation from [VLAConf](https://arxiv.org/pdf/2605.29605)). It also doesn't make a weak robot strong: at 13% success, perfect honesty is mostly the word "no".

**4. What it costs.**

| | Leaders | A small team |
|---|---|---|
| Real tries | 1,800 ([TRI](https://arxiv.org/pdf/2507.05331)), 1,600+ ([Google](https://arxiv.org/pdf/2512.10675)), 2.3 million picks for two methods (Amazon) | 100 to 300 per question, about 2 to 5 hours at one to two minutes each (estimate) |
| Money | Robot fleets and staff; no figures found | Rungs 1 to 3: almost nothing beyond the parts. A low-cost working arm is about $122 in parts by [its makers' list](https://github.com/TheRobotStudio/SO-ARM100) |
| Computing | Large models as monitors | A laptop. A simulator run 1,000 times gives a probability |
| People | Blind scorers, several sites | One person for resets, plus a camera rule as judge |

**5. What a small team could do that large labs neglect.**

- **Commit the odds before every try, in public, and publish the running score against the plain average.** We found nobody who does this on a real robot. The repository's history already proves the order of events.
- **Report skill, not just calibration.** Our check of 22 published cases shows why.
- **Carry one forecaster across changes of robot, policy and place**, and measure how fast it goes stale. Only 7 of 117 papers did anything like it.
- **Keep a daily check run**: the same 10 tries every morning, for months. Nobody has published how much an unchanged robot drifts.

**6. The smallest experiment.** *About $50 with ramp and objects only, or about $200 to $300 with the low-cost arm (estimates). Two weeks. Fits rung 1, and again at rung 4.*

- *Task.* An object slides or tips down a ramp towards a marked zone: does it end inside, yes or no? Vary object, height and zone, so that some tries are nearly sure, some nearly hopeless, and at least a third in doubt.
- *Learn.* 30 practice tries give friction and scatter.
- *Commit.* 100 new tries with at least three objects the forecaster hasn't practised with. For each, four sealed forecasts: our simulator, the formula v²/2μg with the measured scatter, the plain average from practice, and a language model shown a photo.
- *Run.* Random order. Whoever scores doesn't see the forecasts. The same 10 check tries open and close each day.
- *Score.* Brier skill against each rival, and a table of stated against actual in three groups.
- *Pass.* The simulator's skill is at least 15% against the **best** rival, and the lower end of the 95% one-sided range is above zero. Our simulated trial of this design detects a good forecaster 97 to 100% of the time when most outcomes are clear, but only about 70% when most are toss-ups. A forecaster without knowledge never passed in 4,000 simulated rounds.
- *Then with an arm.* The same with picking, plus the right to decline. Report success on accepted tries together with the share declined, and test whether a one-centimetre lift and tug improves the forecast.

**Drop it if**, after two fresh rounds of 100, the simulator doesn't beat the average, or never beats the formula. Then keep the scoring rules and stop claiming that simulation tells us the odds.

**Three changes this suggests for the plan** (proposals):

1. Score every rung's forecast against a dull rival, not only against its own range. A wide range that holds 90% can be empty.
2. "Within 10 points over 50 tries" at rung 4 is weak, since 40 of 50 already means 66 to 90%. Scoring each try separately gets more out of the same 50.
3. Restate the odds after first contact, and score both numbers.

**7. Bet.** It is cheap, it is the loop the project already runs, and the exact gap (odds before each real try, unseen tasks, scored against the average) looks unfilled. Borrow the rest: go back to a good state after an alarm, plain limits as the guard, and early-stopping tests. *How sure:* high that honest scoring is worth doing, medium that the ground is open, low that useful skill before the first touch is possible on truly unseen tasks.
