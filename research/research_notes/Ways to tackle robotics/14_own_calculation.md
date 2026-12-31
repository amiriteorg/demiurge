# 14. Our own calculation: one scale for all the ways, and what noticing is worth

*Computed on 31 December 2026 with [`what_each_way_buys.py`](../../what_each_way_buys.py) from
[`ways_compared.csv`](../../data/ways_compared.csv). The script checks itself by simulation. Every pair of numbers was
opened at its source for this note.*

## 1. Which share of the failures did each change remove?

### Takeaway

"From 53% to 92%" and "from 92% to 94%" can't be compared as they stand. The share of failures that went away can:
1 − (failures after ÷ failures before). On that scale the changes at the point of contact did most, choosing beforehand
did least, and nearly every large number was measured by the people who made the method.

### Computed from cited findings

| Change | Success before → after | Failures removed | 95% range | Tested by |
|---|---|---|---|---|
| Practise on the real robot ([HIL-SERL](https://arxiv.org/abs/2410.21845)) | 49.3 → 100% | 100% | 99 to 100% | makers |
| Yield while inserting a peg ([paper](https://arxiv.org/abs/2506.22766)) | 30 → 96.7% | 95% | 85 to 98% | makers |
| Give a general AI model force tools ([ForceHarness](https://arxiv.org/abs/2611.21099)) | 3.3 → 90% | 90% | 78 to 95% | makers |
| Grip again when it slips ([FORTE](https://arxiv.org/abs/2506.18960)) | 52.6 → 91.9% | 83% | 75 to 89% | makers |
| A person steers instead of the best program ([PhAIL](https://arxiv.org/abs/2612.16633)) | 81 → 95.8% | 78% | 55 to 89% | outsiders |
| Look ahead across the delay, catching ([AHEAD](https://arxiv.org/abs/2606.02486)) | 0 → 63.3% | 63% | 41 to 77% | makers |
| Learned correction on top of physics, throwing ([TossingBot](https://arxiv.org/abs/1903.11239)) | 58.5 → 82.3% | 57% | 50 to 63% | makers |
| Easier surroundings, peppers ([SWEEPER](https://doi.org/10.1002/rob.21937)) | 18 → 61% | 52% | counts not published | makers |
| General AI model instead of the best robot-trained one ([PhAIL](https://arxiv.org/abs/2612.16633)) | 67.5 → 81% | 42% | 8 to 63% | outsiders |
| Go back and retry after an alarm ([Rewind-IL](https://arxiv.org/abs/2604.16683)) | 66.7 → 80% | 40% | 7 to 61% | makers |
| Written plan instead of a copied policy ([TiPToP](https://arxiv.org/abs/2603.09971)) | 36 → 56% | 31% | 7 to 49% | outsiders |
| Refuse shaky grasps, refusals counted as failures ([TU Dresden](https://arxiv.org/abs/2610.10283)) | 49.5 → 59.2% | 19% | 2 to 34% | makers |
| Try the likeliest grasp first ([Amazon](https://arxiv.org/abs/2305.10272)) | 92.3 → 93.7% | 19% | 18 to 19% | makers |
| Add 45,900 hours of human video ([Open-HumanWAM](https://arxiv.org/abs/2611.06817)) | 20 → 30.5% | 13% | 3 to 23% | makers |

![Share of failures removed by fourteen changes, with 95% ranges](../../reports/ways.svg)

### Inferences

- The changes that act *during* contact (yielding, force, slip) removed 83 to 95% of failures, each on a job chosen to
  need exactly that. On plain picking the same tricks add little ([note 7](07_hands_and_touch.md)).
- The changes that act *before* contact (refusing, ranking, more examples) removed 13 to 19%.
- Practice stands at the top only in its makers' hands. Two rival groups who ran the same method on their own tasks got
  [14%](https://arxiv.org/abs/2612.26856) and [5.5 of 30](https://arxiv.org/abs/2605.25477), or 20 of 30 after more
  training. Rivals have a reason to make it look weak, so the truth lies somewhere between.

### Gaps

- The practice row pools all 13 task rows (597 of 1,210). The paper prints 49.7%, the average over 12 tasks.
- **This isn't a ranking.** The tasks, robots and starting points differ, and papers print what worked. A weak starting
  point makes a change look strong.
- The ranges cover chance only, not differences between days, robots or testers.
- The two PhAIL rows use raw counts from task lists that differ slightly between systems. The planner's row covers the 15
  real scenes run by the outside team, summed from the paper's table.

## 2. What is noticing worth in a job of several steps?

### Takeaway

An alarm removes about *(share of failures it catches) × (chance to put things back)* of the failures. It also spoils
good tries through false alarms. The better the robot already is, the more good tries there are to spoil. So the same
alarm can help a weak robot and harm a good one.

### Computed

An alarm helps only while p ÷ (1 − p) is smaller than (caught × put back) ÷ (false alarms × spoiled), where p is the chance
that one try works.

Ten steps in a row, two retries per step. Assumed: a scene can be put back 60% of the time, and a needless rescue spoils
30% of good tries. The two camera alarms have the rates that [REGAIN](https://arxiv.org/abs/2612.43849) measured on
100 real runs (Table E.3), with false alarms worked out from its balanced accuracy.

| Each try works | 80% | 90% | 95% | 99% |
|---|---|---|---|---|
| No alarm | 10.7% | 34.9% | 59.9% | 90.4% |
| Camera alarm, catches 55%, 7% false | 17.2% | 39.4% | 57.2% | 75.6% |
| Camera alarm, catches 78%, 46% false | 6.5% | 12.8% | 17.2% | 21.5% |
| Check by contact, catches 95%, 1% false (assumed) | 34.5% | 60.7% | 77.6% | 92.9% |

The first camera alarm harms any robot better than 94% per step, the second any better than 77%, the contact check only
one better than 99.5%.

### Inferences

- At 90% per step, a good check by contact is worth as much as halving the failure rate (60.7% against 59.9%). A switch, a
  scale or the width of the closed gripper is such a check, and costs a few dollars.
- This would explain why rescue programs saved 42 runs and spoiled 63 in REGAIN's own simulated tests
  ([note 10](10_knowing_when_it_fails.md)).
- Ten steps need 99% each for a 90% job. No method in this round shows that on unseen tasks.

### Gaps

- REGAIN's rates are per run, not per step. Using them per step is our simplification, probably unkind to the alarms.
- 60%, 30% and the contact check's 95% and 1% are guesses. We should measure them at rungs 3 and 4.

## 3. A ball that bounces higher than its file says

### Takeaway

The public benchmark [GAUGE](https://arxiv.org/abs/2608.05948) gives its rubber ball a bounciness of 0.58. The ball's own
recorded motion says about 0.73. So part of the large error it reports for all engines on that task probably comes from
the input, not from the engines.

### Computed

- From heights, all 22 recorded trials: √(216 ÷ 410) = 0.726 ([note 3](03_simulators_and_world_models.md)).
- From the shape of the flights, without needing the floor's height: 0.737 ± 0.003 at the first bounce, 0.719 ± 0.007 at
  the second (mean and scatter over the trials; the curves miss the recorded points by 0.3 mm).
- The paper measured its value in a separate collision test, so both numbers may be right for their own situation.

### Gaps

- We ran no engine with the corrected value. That is a cheap first job for rung 0 or 1, and worth telling the authors if it
  holds.
