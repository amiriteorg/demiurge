# Written-down robotics: planning, control, and agents that write robot programs

Research note 04, 31 December 2026. It covers the explicit way to tackle robotics: models and rules a person can read, and language-model agents that write, test and reuse such programs. Learned policies as such are in other notes.

**Short answer.** Written methods still win most fair tests on objects and places nobody trained for. They lose at tight contact when touch is left out, and at extreme agility. Coding agents have become a serious third way during 2026, mainly as *programmers* whose code is frozen before testing, much less as live drivers. Nearly all their results are the makers' own, on 5 to 30 tries. The cheapest neglected gain is old: let the parts guide each other through softness, tilt and touch.

How to read the numbers: "real" means a physical robot, "sim" means simulation. Unless a line says "independent", the people who built the method also tested it.

## 1. What does classical robotics solve almost perfectly, and where does it still fail?

### Takeaway

Finding a collision-free path is solved whenever the shapes are known: it takes microseconds to milliseconds. Driving around a mapped building is close to solved. Following a planned motion is routine. What fails is everything before and after the plan: seeing the object properly, choosing a grasp, and handling contact that the model didn't predict.

### Cited Findings

- **Motion planning** (finding a path for all joints that hits nothing). A planner using ordinary processor instructions takes a median of [40 microseconds for a 7-joint arm](https://arxiv.org/abs/2309.14545) on one processor core, about 500 times faster than a common older package. It solved 99.7% of Panda-arm problems and 94.7% for the larger Fetch robot in one of its test sets (sim).
- **Trajectory optimisation** (also making the path smooth and fast). [cuRobo](https://arxiv.org/abs/2310.17274) does this on a graphics card in roughly 30 to 50 milliseconds, about 60 times faster than earlier methods.
- **Behaviour trees** (a readable tree of "try this, if it fails do that"). Two robots running the open-source Navigation2 system drove [37.4 miles in 22.8 hours among students on a campus](https://arxiv.org/abs/2003.00368) with no collisions and no emergency stops. They did need 168 automatic recoveries, 37.4 / 168 = one every 0.22 miles. Real, makers' test. The reliability came from written recovery steps, not from never failing.
- **Model-predictive control** (re-planning a short stretch of future many times a second). On a real arm catching balls, planner and learned policy were level at 80 to 85% on machine throws. When people threw by hand, the planner caught [68.9% of 196 and the learned policy 2.0% of 150](https://arxiv.org/abs/2306.08205).
- **Task-and-motion planning** (choosing the order of steps and the movements together). [TiPToP](https://arxiv.org/abs/2603.09971) solves everyday multi-step tidying with about 7 seconds of planning in an example task. Of 55 failures in a 173-trial analysis, only 5 were the planner's. Grasping caused 31, guessing the hidden side of objects 13, and the vision-language model 6.
- **Impedance and hybrid force control** (behaving like a spring, or controlling force in one direction and position in another). With it, a real arm whose own error is 1 to 2 mm put pegs into holes with 0.4 to 0.8 mm of room in [87 of 90 tries, against 27 of 90 with plain position control](https://arxiv.org/abs/2506.22766).
- **The other side: tight fits.** In a real test, a learned insertion policy succeeded [13,069 of 13,096 times (99.8%)](https://arxiv.org/abs/2103.11512) and tolerated more misalignment than a professional integrator's written spiral search. In a sim comparison over eight tasks, four written searches reached [20 to 29%, a learned policy with force sensing 91.9%](https://arxiv.org/abs/2609.24511). The learned method's authors ran those written baselines.
- **The other side: extreme agility.** In real drone racing, learning beat optimal control, reaching [108 km/h](https://arxiv.org/abs/2310.10943). The authors trace this to the objective: learning could optimise "get through the gates" directly instead of following a planned line. In their more realistic simulator the two written controllers finished 0% and 20% of the time.
- **The ceiling of careful hand-work.** Engineers' own program for a simulated crate-washing cell succeeded [148 of 150 times, at 19.3 crates an hour](https://arxiv.org/abs/2607.05369). The same authors put the industry standard at about 500 units an hour.

### Inferences

- Planning is no longer the bottleneck, so buying or writing a better planner won't help Demiurge. Seeing and touching will. (Inference from the TiPToP failure count.)
- The ball-catching result matters most here. The method that carried its physics with it survived a new situation, and the one that had only seen examples didn't. It is one task and one team, from 2023.
- "Classical" fails at contact mainly when it uses position alone. With compliance (deliberate softness) it does well at sub-millimetre room. For 0.02 mm room, learned policies with force sensing now have the better evidence.

### Gaps

- No neutral team was found that tuned a spiral search properly and ran it against a learned policy on a real robot. In the comparisons above the competitor tuned the baseline, or a hired integrator supplied it.
- No failure rates from factories (stops per thousand cycles) were found for written programs. They surely exist inside companies.

## 2. Written or modular systems against end-to-end policies on real robots: who wins on unseen things?

"Modular" means separate parts for seeing, planning and moving. "End-to-end" means one learned network from camera to motor.

### Takeaway

On unseen objects and rooms, modular systems won every direct real-world comparison we opened, by 20 to 67 points. The strongest example includes an outside team. The lead is not perfection: 56 to 61% in the recent tests. When the test looks like the training data, end-to-end policies catch up or win.

### Cited Findings

| Test (all real unless noted) | Modular | End-to-end | Tries each | Who tested |
|---|---|---|---|---|
| [TiPToP v. π0.5-DROID](https://arxiv.org/abs/2603.09971), table-top, all scenes (50 of 165 in sim) | 59% | 33% | 165 | Makers plus outside team |
| Same, only the outside team's 15 scenes (my sum of its rows) | 42/75 = 56% | 27/75 = 36% | 75 | **Outside team** |
| [MOSART v. Robot Utility Models](https://arxiv.org/abs/2402.17767), unseen cabinets and drawers | 13/20 | 6/20 | 20 | Makers of MOSART |
| [Finding objects in six unseen homes](https://arxiv.org/abs/2212.00922) | 90% | 23% (77% in sim) | 60 (6 homes × 10) | Research team comparing all |

- **Details that matter in TiPToP.** The policy it beat had been trained on 350 hours of demonstrations on this same type of set-up; TiPToP used no robot data. By type: simple 22/40 against 27/40 (**the learned policy won**), clutter 27/45 against 12/45, meaning-based choice 26/40 against 10/40, multi-step 23/40 against 6/40. It runs its plan blind and doesn't retry. The outside team ran it on a gaming laptop with an RTX 3080.
- **When training matches the test, the order flips.** On a simulated benchmark TiPToP scored 46.1%, the best of the methods not trained on that simulator, but a policy trained on it reached [60.1%](https://arxiv.org/abs/2603.09971).
- **A small shift can break a policy.** In sim, π0.5 fell from 0.96 to [between 0.15 and 0.24](https://arxiv.org/abs/2607.05369) when objects swapped places, while written graphs stayed at 0.93 to 0.99.
- **Correction by touch.** MOSART opened 61% of cupboards (19/31) with a written contact correction and [35% (11/31) without](https://arxiv.org/abs/2402.17767). Seeing caused 59% of its failures.
- **OK-Robot**: 58.5% pick-and-drop in ten unseen homes, [82.4% once the clutter was tidied](https://arxiv.org/abs/2401.12202). The previous challenge winner had 33%.
- **TidyBot**: put away [85.0% of objects](https://arxiv.org/abs/2305.05658) in real tests. The language model wrote the sorting rule; planning and motion were written code.
- **AnyGrasp**: a learned grasp finder with a planner cleared bins of 300+ unseen objects at [93.3%, against 93.9% for people](https://arxiv.org/abs/2212.08333). This is the best "learned eyes, written hand" result found. Makers' test.
- **Long household tasks (sim).** On 14 BEHAVIOR tasks, a language agent using written tools scored [0.639 on average against 0.108](https://arxiv.org/abs/2611.14432) for the same team's learned policy. Their submission still finished only 27.3% of tasks completely.

### Inferences

- Taking out TiPToP's 50 sim trials leaves 70/115 = 61% against 36/115 = 31% in the real world (my sum). The lead is not produced by simulation.
- The pattern is consistent: modular wins as soon as a task needs *selection, order or a new layout*. The learned policy wins on simple pick-ups like those it has seen.
- 56 to 61% is far from "solved". A machine that fails four times in ten and doesn't notice is unusable at home. The missing part in most of these systems is noticing and retrying.

### Gaps

- No comparison by a team with no stake in either side, on many robots, was found for 2026. TiPToP's outside team is the closest.
- None of these papers reports whether the system could *say beforehand* that it would fail, which is Demiurge's own goal.

## 3. Agents that write robot code: does it work, does it improve, does it carry over, what does it cost?

### Takeaway

Yes, on known table-top tasks, if the agent practises on the real robot and the program is then frozen: the best result is 221 of 240. Improvement through practice is real, but practice successes overstate later success. Code carries over poorly to another body or a new scene; the rebuilt world model and the success test carry over better. A live agent steering every move is flexible but takes minutes to an hour and several dollars per task. Tight plug insertion is where agents fail most sharply.

### Cited Findings

**The survey, checked.** ["Weights or Skills?"](https://arxiv.org/abs/2608.01851) (August 2026) covers 77 systems and argues that robots should improve by rewriting readable code instead of retraining networks. The idea is useful, but don't use it as evidence:

- It lists CaP-X as tested only in simulation. The original has [real Franka tests](https://arxiv.org/abs/2603.22435): a small model reached 84% cube lifting and 76% stacking after training (25 tries each); people's code reached 92% and 84%.
- It says systems with the full loop use no gradient training (the usual way to adjust a network). One of them, [ENPIRE](https://arxiv.org/abs/2606.19980), uses imitation and reinforcement learning by its own abstract.
- It gives almost no success rates or costs. By December the area it calls sparsely populated is crowded.

**Success on real robots**

| System | What ran in the test | Result | Remark |
|---|---|---|---|
| [ACE-CaP-0](https://arxiv.org/abs/2611.16872) | Frozen program, no agent | **221/240 = 92.1%**, 8 two-arm tasks | Plug into charger 30/30; test conditions like practice |
| [RESET](https://arxiv.org/abs/2611.31894) | Frozen program, improved in a rebuilt sim | 223/280 = 80%, 4 robots | 95% on two Frankas, 13/40 on a humanoid |
| [SEAR](https://arxiv.org/abs/2610.18792) | Frozen, on scenes a person set up | 70%, 41%, 36% for three models | Starts the agent had not chosen |
| [HexaShell](https://arxiv.org/abs/2610.23479) | Agent live, no task-specific help | 117/140 = 83.6%, 14 tasks | Another AI model judged 90 of the 140 |
| [Agent as Policy](https://arxiv.org/abs/2609.12541) | Agent live | 8/10 to 10/10 on most tasks | 11 to 51 minutes per try |
| [Test of GPT-6 Astra on 8 robots](https://arxiv.org/abs/2610.22471) | Agent live | Simple moving 17/18, cloth 2/4, **plugs 0/11** | Did not build the model it tested |

**Evidence against**

- *Tight fits.* 0/11 plugs above. HexaShell failed [all 54 judged tight-fit records](https://arxiv.org/abs/2610.23479). Another group had [no agent-free network-cable insertion after 240 hours](https://arxiv.org/abs/2611.06768); with the agent live it got 10 of 17.
- *Cheap arms.* In HexaShell's usage log, a low-cost LeRobot SO100 arm with plain cameras, no depth and no calibration succeeded in [7 of 180 records](https://arxiv.org/abs/2610.23479). That is a log, not a controlled test, but it is the closest match to Demiurge's likely first arm among the systems in this note. Notes [02](02_learning_by_practice.md) and [13](13_general_models_as_drivers.md) report 73 of 80 and 120 of 150 on the same kind of arm, both makers' tests.
- *Rivals' numbers disagree.* When the Agent as Policy team ran a frozen-program method (ASPIRE) on their robot, it got [2/5, 0/10 and 1/10](https://arxiv.org/abs/2609.12541), after 20 to 25 of 25 in sim. Its makers report [11 to 20 of 20](https://arxiv.org/abs/2607.00272) on other real tasks. In the same way, TiPToP scored [8/25, 10/30 and 0/20](https://arxiv.org/abs/2607.05369) in a competitor's hands.
- *Endless busy-work.* One team let an agent improve itself for 123 rounds. Changes kept passing their tests, but the target fridge task [never succeeded](https://arxiv.org/abs/2609.31760), and people made about two repairs to the framework per accepted change.
- *With only its own senses.* On 456 core sim tasks the best agent solved [34%, against 77% with perfect knowledge of the scene and free restarts](https://arxiv.org/abs/2611.12177). This is the closest thing to a neutral exam found: 47 robots, several universities.

**Does trying again help?**

- Yes, on the task practised. In sim, skills written from practice raised one benchmark by [10 points, written memories by 2](https://arxiv.org/abs/2610.18792).
- But ten practice successes in a row did not predict the test: only [one of six such programs](https://arxiv.org/abs/2610.18792) then succeeded in all ten staged scenes. Of 116 failures examined, 87 (29 + 32 + 26) came from limits the agent had written itself, such as giving up early.
- Rehearsing in simulation first can mislead. For the charger, sim first and then transfer gave [0%, simulation used on demand during real practice 100%](https://arxiv.org/abs/2611.16872) (30 trials each, one development run each). The simulated depth camera lacked the real one's blind zone.
- Asking a person for a demonstration *when stuck* gave 86.7%, demonstrations handed over at the start [53.3%](https://arxiv.org/abs/2611.16872). A second paper agrees: [80 to 100% with requested demonstrations](https://arxiv.org/abs/2612.20904), 0 to 20% with text advice, on few trials.

**Does it carry over to another body?**

- RESET says it plainly: what carries over is ["the verified world and criterion, not the code"](https://arxiv.org/abs/2611.31894). Unchanged programs worked on a similar arm for 5 of 8 tasks, on a different two-arm robot for none.
- That verified simulated world gave the same outcome as the real robot in [95% of 80 trials on one robot and 90% on another](https://arxiv.org/abs/2611.31894).
- Notes from one body do save effort on the next. In ASPIRE, picking up a can on a new real robot went from [13/20 to 19/20 and from 61.9 to 6.6 million tokens](https://arxiv.org/abs/2607.00272) (tokens are the word-pieces a language model reads and writes, and bills for). Opening a drawer went from 0/20 to 11/20.
- In sim, success fell from [87.8% on practised tasks to 59.7% in changed scenes, 33.3% on new tasks and 28.7% in a new simulator](https://arxiv.org/abs/2610.18792).

**Cost per task**

| Way of working | Time | Tokens or money |
|---|---|---|
| Live agent, block and dice tasks | [21 to 38 min](https://arxiv.org/abs/2609.12541), about two thirds of it thinking | $10 to $21 per try |
| Same, sped up | [4 to 17 min](https://arxiv.org/abs/2609.12541) | $1.69 to $7.52 |
| Writing a program that is then frozen | [2.6 to 7.2 h for the charger](https://arxiv.org/abs/2611.16872); [1.5 to 45 h](https://arxiv.org/abs/2611.06768) elsewhere | 0.75 to 2.14 million output tokens |
| Running the frozen program | [1 to 2.3 min](https://arxiv.org/abs/2611.16872) | None |
| Freezing a live solution (air fryer) | [72 min to 18 s](https://arxiv.org/abs/2610.22496) | None at run time |
| Local 27-billion-parameter model on one workstation | [3.4 to 67.5 min](https://arxiv.org/abs/2609.26499) | No bill; 30/45 on toy tasks (real) |

### Inferences

- The honest range for frozen agent-written programs is **about 35 to 92%, depending mostly on who sets up the test scenes**. The 92% used conditions like those in practice; the 35 to 70% used staged starts. The papers use different tasks, so this is a reading, not a measurement.
- An agent is best used as a programmer that hands over a finished tool, with the live agent as fallback when the tool reports trouble. Freezing removes cost and delay, but also the ability to improvise: in sim, a pre-written program got [0 of 40 when objects were moved unannounced, a live agent 23 of 40](https://arxiv.org/abs/2609.39018).
- RESET's 95% agreement is the nearest thing to Demiurge's own goal found in this field. It means "test in a rebuilt world, then say how likely success is" may work for table-top tasks. RESET didn't turn it into a stated probability; that step is open.

### Gaps

- **No test of a code-writing agent on real robots by a team with no stake in agents** was found.
- ACE-CaP-0 gives no dollar cost, doesn't count the effort of demonstrations, and made one development run per condition. Nobody shows how much repeat runs of the *same* agent on the *same* task vary.
- Reported tokens are not comparable: some papers count output only, some everything.
- RoboClaw, the survey's third "full loop" system, was not checked.

## 4. Mixed designs: slow planner, fast skills, contracts, guarantees

### Takeaway

The working recipe of 2026 is learned eyes, written sequence, and touch-based or learned skills only where contact is hard. Checkable contracts around skills help, though evidence on real robots is thin. Formal guarantees exist only for systems with a good physics model and a known bound on disturbances.

### Cited Findings

- **Graph as Policy**: an agent assembles written skills into a readable graph. Real: groceries [25/25, packing 28/30, popcorn 18/20](https://arxiv.org/abs/2607.05369). USB-C insertion **121/130 (93%)**, about 30 seconds each: camera estimate, then a touch search over a 1 by 1 cm area in 2 mm steps with force limits. The shapes of the objects were known in advance.
- **Written skills around a slow planner.** One-page skill descriptions lifted a live agent from [59.3 to 85.6%](https://arxiv.org/abs/2610.23479) over 1,500 sim episodes. Shared, general tools beat tools the agent had made for single tasks, 74.0 against 44.8%.
- **Contracts** (what must be true before a skill, and what it promises after). [RoboRSI](https://arxiv.org/abs/2610.12424) gives each skill explicit inputs and outputs and limits repairs to the branch at fault. It led in sim by 2.7 to 11 points. Its real clean-up run took 104 tries over 24 hours and is a case study with no separate test.
- **Gatekeeping.** Without a held-out check before accepting a new version, RESET's drawer task scored [0%, with it 98%](https://arxiv.org/abs/2611.31894) (sim).
- **Turning agents into cheap machinery.** One system compiles an agent's navigation decisions into a fixed graph: 82.1% on unseen sim routes with [no agent calls at run time](https://arxiv.org/abs/2612.49133). Another has the agent write a "teacher" program and trains a small network from it, [98.4% and 94.4% in sim](https://arxiv.org/abs/2612.46251), with only 15 real tries per task.
- **Written structure, learned numbers.** For a real peg task, a behaviour tree without search got 20%, with random search settings a median of 53%, with settings learned in about 75 minutes on the robot a [median of 100%](https://arxiv.org/abs/2109.13050) (one run stayed at 53%). This is an unglamorous 2021 result and a good model for a small team.
- **Guarantees.** Funnel libraries store manoeuvres together with a proven region from which each one works. They were [tested on a real small aeroplane at about 12 miles an hour](https://arxiv.org/abs/1601.04037). The proof holds only within the assumed model and wind limits.

### Inferences

- "Contract" and "prediction" fit together. A skill could promise "from this start region I succeed at least 80% of the time", and the start region is the funnel idea with a measured instead of a proven edge. We found nobody who does this with agent-written skills on a real robot.
- Learning only a handful of numbers inside a readable skill needs minutes to hours on the robot, against hundreds of hours of demonstrations for general policies. That suits one person with one arm.

### Gaps

- No real-robot study separating the effect of contracts from the rest of a system was found.
- A search summary says a mix of agent-written pipelines and learned policies won the 2026 BEHAVIOR challenge. The page wasn't opened and the leaderboard gave an error, so this is unconfirmed.

## 5. Which old knowledge is being forgotten?

### Takeaway

The older literature solved precision without precise robots: give way in the right place, touch on purpose, and choose motions after which the uncertainty is smaller than before. It is cheap, and it aims at the exact task where coding agents score zero. Agents given enough time rediscover it.

### Cited Findings

- **Softness instead of accuracy (real).** A Yale group used an arm with errors of up to 2.6 cm and a soft hand, no force sensor, and holes with under 0.25 mm of room: [47 of 60 inserted](https://arxiv.org/abs/2106.14070). On the three shapes used in both tests, the soft system got 29/36 and an all-rigid one 8/36. Softness alone wasn't enough: without the strategy of tilting and searching it got 0/36. The camera mattered too: 5 mm of added noise cut success to 15/36.
- **Tilt and push into the corner (real).** The Rice and NIST result of section 1, 87/90 against 27/90, used no camera. The peg enters tilted, touches one side, and the shape of the hole guides it upright. The hole position counted as known, and touch-sensing fingertips were used.
- **Remote centre compliance.** A passive wrist whose softness is placed so that side forces shift the part and twisting forces turn it, with no computer. It came out of [work by Whitney and colleagues in the 1970s and 80s](https://par.nsf.gov/servlets/purl/10086073) and is still sold. One model allows [2.2 mm sideways and 1.1 degrees of tilt](https://ati.novanta.com/product/remote-center-compensators/); that it "eliminates jamming" is the maker's claim.
- **Sensorless handling.** Goldberg proved in 1993 that any flat part with straight edges can be [turned to a known orientation (up to its symmetry) by blindly squeezing it](https://goldberg.berkeley.edu/Orienting-Polygonal-Parts-without-Sensors-Algorithmica-1993.pdf) in a computed series of directions. It worked in "almost all trials" on two real robots. The proof assumes frictionless jaws and a known shape.
- **Guarded moves** (go down until you feel something, then stop) and **planning with stated error.** Lozano-Pérez, Mason and Taylor set out in 1984 to [derive compliant motions from the geometry and "explicit estimates of errors in sensing and control"](https://ri.cmu.edu/?p=15616). Only the abstract was available to us.
- **Agents find it again.** In a 2026 test, an agent put three pegs without chamfers (bevelled edges) into holes with 3, 1 and 0.1 mm of room. It lowered a closed gripper in 1.5 mm steps to feel the surface, probed for the hole and hit it on the 36th probe, tilted a corner in and [rocked the peg upright](https://arxiv.org/abs/2610.22496). A person supervised, and it took about 55 minutes. A learned policy also drifted into a [spiral-like search](https://arxiv.org/abs/2610.02811).
- **The author's own warning.** Mason's 2018 review says that of people's vast range of handling behaviour ["we understand little"](https://par.nsf.gov/servlets/purl/10086073), and that written robots stay brittle when small things vary.

### Inferences

- Score table for tight fits, all real: agents without a touch strategy 0/11, 0/54 and 0/4; with one, 121/130 and 87/90; ACE-CaP-0's charger 30/30 after a requested demonstration. Tasks and robots differ, so this is a pattern, not a controlled comparison. It suggests the missing part is *method*, not intelligence.
- For a small arm, by likely gain per dollar: (1) a soft printed finger or wrist; (2) bevelled edges and corners to push against, so the *world* does the aligning; (3) guarded moves using motor current as a rough touch sense; (4) tilt entry and small searches; (5) sensorless squeezing before the pick. Items 1, 2 and 5 cost almost nothing.
- These tricks also make outcomes easier to *predict*, because many different starts end in the same state. That matters more to Demiurge than raw success.

### Gaps

- Whitney's papers, Erdmann and Mason on tray tilting, and the first funnel papers were not opened; they are cited here only through Mason's review. The full 1984 paper was refused by two archives. Caging (surrounding an object loosely so it can't escape) was looked at only in passing, and no reliability figures for it were found.
- No published test was found of these methods on an arm under $500, or of field failure rates for compliance wrists.

## Verdict for Demiurge

**1. What it gives that the others don't.** Programs that can be read, tested, repaired and frozen, with no training data for a new task. And physics carried along in the program, so a prediction before acting has something to stand on.

**2. Best proof in the real world.** Agent-written, frozen: [221 of 240 (92.1%)](https://arxiv.org/abs/2611.16872) over eight two-arm tasks, tested by the makers under conditions like those of practice. Best proof with outside testers: [TiPToP, 42 of 75 against 27 of 75](https://arxiv.org/abs/2603.09971) for a policy trained on 350 hours of demonstrations. The first shows how good it can be on a known task, the second how far it is from general.

**3. Where it breaks.** Tight contact without a touch method: [0 of 54](https://arxiv.org/abs/2610.23479) and [0 of 11](https://arxiv.org/abs/2610.22471). Changed scenes: [87.8 to 59.7%](https://arxiv.org/abs/2610.18792) in sim. Cheap uncalibrated arms: [7 of 180 records](https://arxiv.org/abs/2610.23479). A program that passed its own practice test usually isn't as good as it looks.

**4. What it costs.**
- *(a) Leaders:* fleets and long runs. ENPIRE used [eight robots](https://arxiv.org/abs/2606.19980) to cut one task from over 1.5 hours to about 40 minutes; ASPIRE used up to [335 million tokens](https://arxiv.org/abs/2607.00272) on one real drawer task. Arms with depth cameras and force sensing are standard. Team hours are not reported.
- *(b) Small team:* an arm of about $122 in parts ([round one](../../reports/Robot%20actuation%20and%20automation.md)) or more, a depth camera, and by the figures above 3 to 45 hours of robot time and about 1 to 2 million output tokens per finished task. Planning runs on a gaming laptop. One group ran everything on [a single workstation with a local model](https://arxiv.org/abs/2609.26499), but on a proper industrial arm. A person still has to reset scenes and set up fair tests; that will be the scarce hour.

**5. What a small team could do that large labs neglect.**
- Make every skill state its chance of success *before* it moves, and score that. A word search through the 2026 papers opened found confidence scores for grasps and object detection, but none for the success of a whole task.
- Test the old compliance tricks on a cheap arm, with a rigid arm as the control.
- Let a person choose the starts, and repeat the whole development run several times. Both are cheap in money, and almost nobody reports the second.

**6. The smallest experiment.** Under $300 and two weeks, if a low-cost arm is used (my estimate, no quotes obtained).
- *Build:* arm, a depth camera or a calibrated plain one, and a printed board with pegs at 1.0 and 0.5 mm of room. Two sets of fingers, one stiff and one soft.
- *Compare:* (A) go to the measured position and push; (B) an agent-written skill with guarded descent, tilt entry and small search, stiff fingers; (C) the same with soft fingers. The agent gets at most two days and a fixed token budget, and then the code is frozen.
- *Test:* 50 starts per variant, chosen by a person and hidden from the agent, the same 50 for all. Before each try the system records its chance of success, taken from 20 runs with random errors in a simple simulator.
- *Drop it if:* the best of B and C doesn't beat A by at least 20 points, or stays under 70%; or if the recorded chances are no better than always stating the average success rate. With 50 tries, 70% has a margin of about ±13 points (1.96 × √(0.7 × 0.3 / 50) = 0.127), so smaller differences would mean nothing.
- *Learn either way:* if C beats B clearly, hardware softness is worth more than code. If success is good but the predictions are poor, the simulator lacks the right contact physics, which is itself a result.
- *Order:* this belongs after the one-touch rung of the ladder, since it uses the touch model from there.

**7. One word: bet.** Bet on readable skills with touch, softness and a stated chance of success, written by agents and frozen before the test, not on an agent steering every move, because this is the only way found that needs no training data, runs on a small budget and can explain its prediction. Sureness: **medium**. High that modular beats end-to-end on unseen layouts today; medium that agents can write the skills on good hardware; **low** that it holds on a very cheap arm, where the only record found is 7 of 180. Learned grasp finding and vision should be borrowed, and learned insertion too if room drops well below 0.5 mm.
