# The plan

**Draft of 2026-12-31, waiting for the owner.** Numbers marked *proposed* are starting points, not measurements.

## The goal

Robotics counts as solved when a machine can be told a task in words, in a place it has never seen, and

1. does it in the real world,
2. without having been tuned for that task, that place or that body,
3. says beforehand how likely it is to succeed, and is right about that.

Nobody can promise this. What the plan promises is that each step tests one real unknown, costs little, and tells us
whether to go on.

Four numbers say how close we are, all measured in the real world:

| Number | Why |
|---|---|
| Success on things it hasn't seen | Success on things it has seen can be memory |
| Real minutes of practice for a new skill | Computed experience is cheap, real experience is not |
| Predicted against actual success | A robot that knows when it will fail can be trusted |
| Human interventions per hour | What it costs to have around |

## First principles

1. **Only a measurement is true.** A simulator is a guess written as code. Every result says "measured" or "simulated".
2. **A robot changes the world only through force.** So motors and contact come before behaviour.
3. **Nobody sees everything.** A prediction is a range, and we check how often reality falls inside it.
4. **Errors grow with time, and feedback shrinks them.** A fast loop with a rough model can beat a slow one with a good
   model.
5. **Heat and energy run out.** A motion that a motor can't hold for a minute isn't a skill.

## Why start over

Genos, a two-legged robot, went far in simulation in six days: walking, running, hopping, getting up. None of it was ever
compared with a real part, and the simulator was wrong four times:

| Fault | What it did |
|---|---|
| Limbs passed through each other | The walking policy fell from passing to 1 of 20 once the robot was solid |
| An invisible block 2.8 mm under the feet | Hopping fell from passing to 2 of 10 without it |
| The robot started inside the floor, which threw it | The motion for getting up worked in 0 of 10 with a proper start |
| Floor grip was set to 0.9 but ran at 1.0 | Every result was affected |

We found these by looking. Others may still be there. A single real part would have shown some of them on the first day.

Bonk found the same from the other side. It checked its guessed friction for "plastic on wood" against published throws of
a real cube: 20 % of them fell inside a range that should have held 90 %.

## The loop

Predict, act, measure, correct. **The prediction is committed before the measurement**, so the history shows that nobody
adjusted it afterwards.

## The ladder

Each rung is the smallest real thing with one new unknown. No physical rung starts before the one below has passed.
Preparing the next one in simulation is fine.

| | The thing | The new unknown | Passes when (*proposed*) |
|---|---|---|---|
| 0 | **The ruler.** A pendulum, a sliding block and a bounce, computed only | Is our own arithmetic right? | Two independent engines agree with the exact formulas within 1 %, and halving the time step moves no answer by more than 0.1 % |
| 1 | **One slide.** An object slides off a small ramp and across a table, filmed from above beside a tape measure | Friction | See below |
| 2 | **One joint.** A geared servo with its own position sensor, a link, a known weight | The motor: torque, drag, delay, play | In 20 new motions with a weight it hasn't seen, the measured angle stays inside the predicted 90 % range in at least 16, and that range is no wider than ±2°. [What to measure](docs/rung-2.md) |
| 3 | **One touch.** The same joint taps and presses on a plate that measures force | Making and breaking contact | Peak and holding force fall inside the predicted range in 16 of 20 |
| 4 | **One arm.** A small bought arm picks up a known object in a real room | Grasping and seeing | Real success over 50 tries is within 10 points of what the simulation said |
| 5 | **Many tasks.** Unseen objects and places, told in words | Generalising | Set when rung 4 has passed |
| 6 | **Another body.** The same system on a machine it has never controlled. Legs come back here | What transfers | Set when rung 5 has passed |

Position, rotation and outcome are always reported separately. Bonk fitted them together once, and position got worse than
with the published values.

### Rung 1, in detail

1. Practise with 10 slides from one height. They give the friction and how much the distance scatters.
2. Set the width of the range from that scatter, and commit a prediction for **another** height, about double.
3. Then make 20 slides from there. It passes if the 90 % range holds at least 16.

**The height has to change.** From the same height, the average of the practice slides predicts the next ones without any
physics. That average and the formula v²/2μg are scored beside the simulator. A block that only slides is the easy half,
and the formula should do as well there. Then comes an object that turns or tips, where the simulator has to do better.

Bonk's agent worked out what 16 of 20 is worth: a range that truly holds 90 % passes 96 % of the time, and one that holds
only 70 % still passes 24 %. So one pass is good evidence, not proof.

**When a rung fails** we write down which principle or model was wrong, change that, and predict again with new trials.
If three rounds don't narrow the gap, we stop and rethink the approach, not the threshold.

## Who does what

| Project | Its part | Exists today |
|---|---|---|
| **Demiurge** | All of the robotics: the world, the machine, learning, and the score of prediction against reality | This plan |
| **Hostile** | Running the work on the owner's machines | See Compute |
| **Giteon** | Hosting the repository later | Not used yet: Demiurge is on GitHub for now, by the owner's decision |

Bonk, Bonkbuild and Genos are [archived](archive/README.md). We take lessons and measurements from them, not code. Their
tools still run, so Bonkbuild can draw a rig and Bonk can give a second opinion on a prediction.

## Repositories

- **`demiurge`** is the only one for now: the plan, the code, the predictions and the small measurements.
- It is public, on GitHub.
- A second one for data comes when real recordings outgrow Git, not before.
- **Scans and films of the owner's home stay on the owner's machines.** They go into no repository and onto no server. A
  measurement is numbers only.

## Compute

**Computing isn't what holds this up until about rung 4.** Genos had 18 joints and trained in 20 to 43 minutes on 8 to 12
processor threads, without a GPU. One joint should need much less, though that is an estimate. So nothing is rented now.

| Rung | Needs | Exists today | Missing |
|---|---|---|---|
| 0, 1 | One computer, minutes | The owner's Mac | Nothing |
| 2, 3 | Many short runs with different seeds, each under an hour on 4 threads, and their results back | Hostile on one of the owner's servers: 4 processors, 16 GiB, 1 hour, one run at a time, the last 40 KiB of output | **Files out of a run.** No package has it yet; Hostile's agent will propose one to the owner. Then runs from our own image |
| 4 | Physics together with camera pictures | A laptop with an RTX 5070 Ti, not connected to Hostile | GPU machines in Hostile, which come late in its plan. Decide between that and renting once rung 3 gives numbers |
| 5, 6 | Unknown | | Measure at rung 4 first |

Our side of the bargain: every job runs within 4 processors and one hour, can go on where it stopped, takes its seed as its
only input, and writes one result folder that says which commit, seed and settings made it.

## Tools

- **Two physics engines.** We write a small one of our own that a person can read in an afternoon, and use MuJoCo as the
  second opinion. Bonk's fitted values hid faults in its solver, and one engine alone can't show that.
- **Rust** for the engine and for control, Python where the learning tools need it.

## Open points

1. The owner's word on this plan, and on the sixteen changes that the research asks for. None is worked in yet. Eight come
   from the report on [motors and gears](research/reports/Robot%20actuation%20and%20automation.md#what-this-means-for-demiurge), eight
   from the one on [ways to tackle robotics](research/reports/Ways%20to%20tackle%20robotics.md#eight-proposed-changes-to-the-plan).
2. Which hardware the owner has. There is a decent amount, but no list yet, and rungs 2 to 4 depend on it.
