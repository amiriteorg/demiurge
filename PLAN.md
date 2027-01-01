# The plan

**Version 2.3, 2026-12-31.** The owner has approved the sixteen changes that the research asked for, and they are worked in. Version 2.1
added their requirements for the body: no stairs, but doors, finding its way, and lifting more than 2 kg. Version 2.2 borrows a
[planner that rehearses in a copy of the room](research/research_notes/Household%20robot/25_planning_in_a_scanned_home.md) (*proposed*).
Version 2.3 adds [a body on paper](robot/README.md) (*proposed*) and [our own way to scan a home](scan/README.md).
Numbers marked *proposed* are starting points, not measurements.

## The goal

Robotics counts as solved when a machine can be told a task in words, in a place it has never seen, and

1. does it in the real world,
2. without having been tuned for that task, that place or that body,
3. says beforehand how likely it is to succeed, and is right about that.

**The work it is for: household chores.** Dishes, laundry, sorting and cleaning, in rooms built for people. So the robot in the end
has to fit where a person fits: it opens doors, finds its way from room to room, and lifts more than 2 kg. It doesn't climb stairs.
The first chore is sorting clean cutlery, for reasons in the
[household report](research/reports/Household%20robot.md).

Nobody can promise this. What the plan promises is that each step tests one real unknown, costs little, and tells us
whether to go on.

Four numbers say how close we are, all measured in the real world:

| Number | Why |
|---|---|
| Success on things it hasn't seen | Success on things it has seen can be memory |
| Real minutes of practice for a new skill | Computed experience is cheap, real experience is not |
| Predicted against actual success | A robot that knows when it will fail can be trusted |
| Human help per hour of work: interventions, and minutes of steering | What it costs to have around. Paid robot cleaning today [needs all 60](research/research_notes/Household%20robot/24_doors_driving_lifting_tau.md#1-tau-robotics-people-already-pay-for-this) |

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

**When a robot handles things, each try gets two sealed forecasts:** one before it moves, and one after the first touch but before
anything that can't be undone. Both are published.

**A range must also be useful.** At rungs 1 to 3 its width is reported beside three simple rivals: the average of earlier trials, a
formula, and the nearest earlier trial. A range that holds but is no narrower is recorded as "true but empty".

## The layers

What goes on top of the joints, and what of it is ours:

| Layer | Who does it | Ours? |
|---|---|---|
| Choose the next step, notice trouble | A rented general AI model | No, replaceable |
| Find and outline things | Ready-made seeing models | No |
| Where to stand, which grip, the arm's way there | A planner that tries many ways in a copy of the room (*proposed*) | No. How far the copy is wrong: **yes** |
| Touch: approach, press, tilt, let go | Written skills, soft fingers, a local force loop | **Yes** |
| Limits on speed, force and reach | Our own controller, below the model, and the servos' own settings below that | **Yes** |
| Odds, before moving and after touch | Physics and past tries, scored | **Yes** |
| Verdict | A switch, a scale or a camera rule | **Yes** |

- A model is replaced about every year, so every result names its version and the date.
- Its pictures go to a supplier, so it only ever sees a bare test table.
- Its own word never counts as a result.
- It never commands the arm directly. One program of ours owns the wire, and a person can cut the power.

## The ladder

Each rung is the smallest real thing with one new unknown. No physical rung starts before the one below has passed.
Preparing the next one is fine: simulation, printing, and a person steering the arm.

| | The thing | The new unknown | Passes when (*proposed*) |
|---|---|---|---|
| 0 | **The ruler.** A pendulum, a sliding block and a bounce, computed only | Is our own arithmetic right? | Two independent engines agree with the exact formulas within 1 %, and halving the time step moves no answer by more than 0.1 %. **Passed on 31 December 2026, [third round](rungs/0-ruler/RESULT-3.md)** |
| 1 | **One slide.** An object slides off a small ramp and across a table, filmed from above beside a tape measure. Then a tray that tilts by itself, hundreds of times | Friction | [See below](#rung-1-in-detail). [What to print and do](docs/rung-1.md) |
| 2 | **One joint.** A geared servo with its own position sensor, a link, a known weight. Then a second kind of joint | The motor: torque, drag, delay, play, heat | In 20 new motions with a weight it hasn't seen, the measured angle stays inside the predicted 90 % range in at least 16, and that range is no wider than ±2°. [What to measure](docs/rung-2.md) |
| 3 | **One touch.** The same joint goes down until it feels something, taps, and presses on a plate that measures force | Making and breaking contact | Peak and holding force fall inside the predicted range in 16 of 20 |
| 4 | **One arm.** An SO-101 sorts cutlery into a tray and may skip a piece | Grasping and seeing | Real success over 50 tries is within 10 points of what the simulation said. [See below](#rung-4-in-detail) |
| 5 | **Many tasks.** Two arms on a table: towels, socks, mixed small things. Unseen objects and places, told in words | Generalising | Set when rung 4 has passed |
| 6 | **Another body.** The same system on a machine it has never controlled: first the arm with a locked joint, then a body on wheels with a lift. [See below](#rung-6-in-detail) | What transfers | Set when rung 5 has passed |

Position, rotation and outcome are always reported separately. Bonk fitted them together once, and position got worse than
with the published values.

### Rung 1, in detail

**First by hand, with a ramp:**

1. Practise with 10 slides from one height. They give the friction and how much the distance scatters. Note their order, because
   surfaces wear.
2. Set the width of the range from that scatter, and commit a prediction for **another** height, about double.
3. Then make 20 slides from there, spread over two days. It passes if the 90 % range holds at least 16.

**The height has to change.** From the same height, the average of the practice slides predicts the next ones without any
physics. That average and the formula v²/2μg are scored beside the simulator. A block that only slides is the easy half,
and the formula should do as well there. Then comes an object that turns or tips, where the simulator has to do better.

**Then by itself, with a rocker.** A tray on one servo tilts, the block slides across, and the tray tilts back: each tilt is a trial
and also the reset. First a person plants 20 faults, such as a missing block or a nudged camera. If the rig misses more than one,
nothing it says counts. Once it is trusted, the test is **200 trials with at least 170 inside the range**. The agent that proposes,
the rig that moves and the script that scores can't change each other's files.

Bonk's agent worked out what 16 of 20 is worth: a range that truly holds 90 % passes 96 % of the time, and one that holds only
70 % still passes 24 %. So one pass is good evidence, not proof. The bar of 170 in 200 is much sharper: a range that truly holds
80 % passes it 4 % of the time.

### Rung 3, in detail

The first written skill: **go down until you feel something, then stop, without asking a camera.** It runs with a stiff tip, with a
rubber pad and with a fast reflex. If the pad does as well as the reflex, we take the pad. Both kinds of joint from rung 2 try it, and
we note the smallest force each one feels through its own motor.

The plate reads about 2,500 times a second, because a hard hit can be over in 4 ms. The common cheap sensor board reads 80 times.

### Rung 4, in detail

| Stage | What is new | Judged by |
|---|---|---|
| A person steers the arm | Nothing. If they can't sort 18 of 20 pieces, the hand is the problem | Camera and scale |
| Pieces lie flat and apart, known set | The robot decides | The pass mark: 50 tries over several days |
| At least 10 pieces it has never seen | New shapes | Success, share skipped, seconds of human help |
| A loose heap, then the basket | Overlapping metal | The same |

- **The planner gets a fair try.** In a [simulated test](research/scanned_home/RESULT.md) a planned grip still worked 88 % of the time with
  the hand 10 mm off, and 54 % at 20 mm. So the camera has to be right to about 10 mm, and a failed grip is tried again another way.
- **A skip is a valid answer.** Right, skipped and wrong are counted apart.
- The odds are committed before each try, and scored against the running average and a person's guess.
- It begins with help: a lamp, a dark mat, markers, a tray. These are taken away one at a time.
- Sharp knives stay out.

### Rung 6, in detail

**It starts with a locked joint on the rung 4 arm**, which costs nothing. Three joints in turn, 20 tries each. The robot gets at most
ten free movements to find out what has changed, then commits its odds. "I can't do this any more" is a valid answer.

**Before a body is bought, one shoulder is tested** on a bench: the motor of the arm we would buy, 3 kg at 60 cm, for an hour, with and
without a spring. It can start as soon as rung 2 has passed. [How](docs/rung-2.md#the-shoulder-test).

**A body works in a copy of the home before it is bought.** [Our scan](scan/README.md) is good enough for that: in public rooms that it had never
seen, distances were off by about 7 mm or less in half of all cases. One in ten was off by 25 mm or more, so [it failed two of its three marks](scan/RESULT-2.md),
and every size that matters is checked with a tape. To grasp by, it isn't good enough: there the robot looks again with its own camera.

**Then a body that fits a home.** [Our design](robot/README.md) (*proposed*, only simulated) is 53 cm wide and weighs 55 kg: a small base that
drives in any direction, and two flat arms, each on its own lift. It fails two of its own marks. It costs about $6,230 instead of $6,000,
and it reaches 107 things in a scanned flat instead of 110. **Its weakest assumption is tested first and alone:** the worm gear in the
wrist, for [about $360](robot/README.md#what-to-test-first). The body adds one unknown at a time:

| Step | What is new | Ours or borrowed |
|---|---|---|
| Drive | Finding its way between named places, with people and chairs in it, all doors open | Borrowed. We only test it |
| Doors | Push or pull, felt through the arm's motors. Then doors that close by themselves | Ours: it is the touch skill of rung 3 with wheels |
| Lift and carry | 3 kg in one hand, a laundry basket in both | Ours: odds and limits |
| Chores | Everything together | A person steers first. Each job goes over to the robot when its sealed odds are good enough |

**No walking body.** The home needs no stairs climbed, and legs cost load, running time and a safe way to fail.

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
  measurement is numbers only. Claude may see full scans, pictures included; no other AI service may (the owner, 31 December 2026).

## Equipment

At hand: an SO-101 arm with its leader arm, and Bambu Lab A1 and P1S printers. There is more, but no list yet. What to buy next, with
prices, is in the [household report](research/reports/Household%20robot.md#what-to-buy-now). The owner places every order.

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
  second opinion. Bonk's fitted values hid faults in its solver, and one engine alone can't show that. Rung 0 settled
  [what each is good for](rungs/0-ruler/RESULT-3.md#what-the-three-rounds-taught-us).
- **A third engine for contact** before rung 3, probably Drake. On tossed cubes MuJoCo was [off by 25 % of the cube's
  width, and Drake by 13.5 %](https://arxiv.org/abs/2110.00541) (2021 and 2022 versions).
- **Public recordings as rehearsal.** Before rung 1 is measured, the engines try to predict recorded slides, bounces and tossed cubes.
  The answers already exist, so this can't pass a rung.
- **Rust** for the engine and for control, Python where the learning tools need it.

## What we don't do

Collect training data as the main road, build a hand, train a large model, run swarms, build our own motors, or buy a walking
humanoid. We reopen an item when an outside test shows it beating what we borrow, on tasks it hasn't seen.

## Open points

1. **Does a "true but empty" range pass?** We propose: no, except for the plain slide at rung 1, where the formula may do as well. The
   owner decides before rung 1 is measured.
2. The version of the arm's servos, 7.4 V or 12 V. It decides the servos of rung 2 and what the arm can lift.
3. The rest of the equipment.
4. The real doors and loads: the pull at each handle, clear widths, thresholds, and the heaviest thing to lift. They decide the weight
   and the arms of the last body, and nothing before it. The numbers stay with the owner.
5. A fresh scan of the rooms the robot will work in. The owner allows a full one, and only for Claude. [`scan/`](scan/) says how to make it.
