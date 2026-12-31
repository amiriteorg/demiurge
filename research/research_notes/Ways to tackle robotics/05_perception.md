# Perception: seeing, hearing, mapping, tracking and judging things

Checked 2026-12-31. "Makers" means the people who built the method ran the test. Unless a line says otherwise, numbers come from the linked paper itself, not from a summary of it. Touch sensors on fingers and learned prediction of the future are covered by other notes.

**Short answer.** Naming and outlining things, measuring distance to dull solid objects, and finding your place again in a known building can be taken off the shelf. Glass and shiny metal, hidden things, true size from ordinary pictures, whether contact has really happened, and how heavy or slippery something is can't. Where anyone counted, seeing caused a third to three fifths of failures in robots built from separate modules, but the counts are tiny. Perfect eyes alone would not fix robots.

## How much of robot failure is failure to see?

### Takeaway

Published counts range from 33 % to 59 % for real mobile robots made of separate parts, from only 9 and 12 failures. The cleanest experiment, which swaps real seeing for perfect seeing, says two things at once: bad seeing destroyed almost all success, and perfect seeing still left 85 % of tries failing. In end-to-end systems (one network from camera to motion) nobody can say which part failed.

### Cited Findings

**Real robots, makers' own tests**

| System | Tries | Success | What the failures were put down to |
|---|---|---|---|
| [Opening cabinets and drawers in 10 buildings](https://arxiv.org/abs/2402.17767) | 31 unseen objects | 61 % | Of 12 failures: seeing 59 % (7), execution 25 %, navigation 15 % |
| [CuriousBot, exploring a room](https://arxiv.org/abs/2501.13338) | 50 | 82 % | Of 9 failures: seeing 3 (two were losing track of position), deciding 3, acting 3 |
| [OK-Robot, pick and drop in 10 homes](https://arxiv.org/abs/2401.12202) | 171 | 58.5 %; 82.4 % after tidying | Largest causes: wrong object fetched from memory 9.3 %, awkward grasp 8.0 %, hardware 7.5 % |
| [Four learned policies on an SO-101 arm](https://arxiv.org/abs/2606.08881) | 4 policies × 4 tasks × 20 | 32.5–56 % | Unstable grasp in 91–100 % of failed tries, endless repetition in 91–100 % |

- In the cabinet study the robot did not measure badly, it missed things: undetected handles, a keyhole taken for a handle. Its [average handle error was 2.11 cm](https://arxiv.org/abs/2402.17767), and a door still opened with the hinge radius wrong by 10 cm. Correcting by contact during the pull raised success from 35 % to 61 %.
- The SO-101 percentages add to far more than 100 although the paper says it gives each failure one main cause. We treat the ranking as useful and the shares as unreliable. It is the same arm as our rung 4.
- [Amazon's stowing robot](https://arxiv.org/abs/2505.04572) (100,000 real attempts, makers) names hidden and partly transparent items among its causes, but gives no share.

**Swapping in perfect seeing (simulation)**

- [HomeRobot](https://arxiv.org/abs/2306.11565): the best learned agent finished 14.8 % of fetch-and-place tasks with perfect object outlines and 0.4 % with a real detector. The real robot finished 4 of 20 tries, and its makers blame many failures on the detector. The [2023 challenge report](https://arxiv.org/abs/2407.06939) says current perception models are "essential, but not good enough on their own".

**Evidence that seeing is not the main problem**

- [A 2026 study of a mobile manipulator](https://arxiv.org/abs/2610.19600) (simulation, 100 tries, 19 % success) sorted 81 failures: planning 21 %, driving to a bad spot 26 %, manipulation 53 %. Only one was a misidentified kind of furniture. Fixing one stage mostly moved failures to the next.
- [PhAIL](https://arxiv.org/abs/2612.16633), a leaderboard on real arms run by Positronic Robotics, a company that did not make the models it tests, gives its robots three ordinary colour cameras and no depth. Human operators seeing through cameras finished 95.6 %; the best program finished 81.1 % of 100 runs. On plain pick-and-place that program reached 93.9 %; on thin things such as pens and keys, 70.4 %.

**Older view.** In the 2015 Amazon Picking Challenge, [25 teams rated perception the hardest part](https://arxiv.org/abs/1601.05484) (4.52), just above grasping (4.36), with planning and control at 3.75.

### Inferences

- Adding the two counted real studies gives 10 of 21 failures, or 48 %, with a 95 % range of 28–68 % (our sum). "About half, give or take twenty points, in modular mobile robots" is all the evidence supports.
- "Grasp failure" often hides a seeing error of about a centimetre, so perception shares are probably undercounted in learned policies. PhAIL's gap between pick-and-place and thin objects points the same way.
- The human operators had camera pictures only and still reached 95.6 %. The pictures hold enough information for these tasks; the machine's use of them is what falls short.

### Gaps

- We found no large field trial that published counted causes, and no shared list of causes. PhAIL publishes scores, not causes.
- [CaP-X](https://arxiv.org/abs/2603.22435) also separates perfect from real perception, but its success gap is mainly in charts we could not read as numbers.

## What works well enough to take off the shelf, and how accurate is it?

### Takeaway

Take off the shelf: finding and outlining things from words, stereo depth on dull objects within a metre, the position of an object whose shape file you hold, and returning to a mapped place. Don't rely on: true size from general picture-to-3D models, glass and chrome, following arbitrary points in metres, and confidence scores under bad light.

### Cited Findings

**Finding things from words**

- [SAM 3](https://arxiv.org/abs/2511.16719) (makers' benchmark) scores 54.1 where people score 72.8, so about 74 % of human level, and more than twice the best earlier open detector (24.6). It takes 30 ms per picture on an H200, a data-centre card. It has about 850 million parameters.
- It is sensitive to wording. [CaP-X](https://arxiv.org/abs/2603.22435) reports that asking for a particular soup can by name often fails.

**Depth: cameras against learned stereo.** Stereo means working out distance from two views; learned stereo uses a network to match them.

- An [independent test in Prague](https://arxiv.org/abs/2501.07421) took more than 3,000 frames per camera. The RealSense D435 stayed under 1 cm error up to one metre in every scene; on flat surfaces, under 0.5 cm. The ZED 2 stayed under 3 cm at four metres but needs a computer with a graphics card.
- Prices on the maker's shop: [D435 $375](https://store.realsenseai.com/buy-intel-realsense-depth-camera-d435.html), [D405 $325](https://store.realsenseai.com/buy-intel-realsense-depth-camera-d405.html) (a close-range model).
- [FoundationStereo](https://arxiv.org/abs/2501.09898) is the accurate learned model. [Fast-FoundationStereo](https://arxiv.org/abs/2512.11130) runs in 49 ms (21 ms optimised) on an RTX 3090 against 496 ms, with badly wrong pixels rising from 1.30 % to 2.12 % on a standard set.
- Amazon's switch to learned stereo [cut depth error from 2.14 to 1.16 cm](https://arxiv.org/abs/2505.04572), makers' test.

**Glass, chrome and other awkward surfaces**

- On a test set full of them, Fast-FoundationStereo has [6.6 % badly wrong pixels against 18–23 %](https://arxiv.org/abs/2512.11130) for the older fast method.
- [Learned correction of depth cameras](https://arxiv.org/abs/2509.02530) took a robot trained only in simulation from 0/30 to 26/30 on a kitchen task with a glass microwave door, and from 0/30 to 14/30 on a canteen task (real, makers).
- [Robo3R](https://arxiv.org/abs/2602.10101) (real, makers) grasped transparent or reflective things in 10 of 16 tries, against 7 of 16 with a depth camera; ordinary things, 14 against 12. The 95 % ranges are 39–82 % and 23–67 % (our sum), so this is a hint, not a proof.

**3D from ordinary pictures in one pass** ("feed-forward" models such as VGGT, π3, Depth Anything 3, MapAnything)

- On a [rendered tabletop benchmark of 2,000 scenes](https://arxiv.org/abs/2602.10101), general models had point errors of 0.061–0.126 and scale errors of 0.47–0.66: shapes look right, but the size is off by about half. A model trained for robots scored 0.006 and 0.007. In that paper's real grasping test the general models yielded no usable grasps.
- A [December 2026 robustness test](https://arxiv.org/abs/2612.02105) (rendered) found large drops for every model under fog, low light and motion blur, and that the models' own confidence becomes less trustworthy as pictures get worse.

**Position and turn of an object ("6D pose")**

- With a shape file, unseen objects now [score 82.1 against 85.6](https://arxiv.org/abs/2504.02812) for objects trained on, but the winner needs 24.9 s per picture. A practical one scores 75.9 in 0.8 s. The bottleneck is finding the object at all: 2D detection of unseen objects is still 35 % behind.
- [FoundationPose](https://arxiv.org/abs/2312.08344) follows a known object at about 32 Hz on an RTX 3090 after about 1.3 s to start.

**Following arbitrary points**

- [TAPVid-MV](https://arxiv.org/abs/2609.01899) (December 2026, 228 sequences, more than 30 methods) concludes that nothing comes close to solving it. No method scores above 6.0 out of 100 on its robot scenes, and several cameras don't reliably beat one. The weak link is geometry, not matching: given true depth, one tracker went from 5.8 to 39.3 on those scenes.

**Mapping and finding your place**

- [CROSS 2](https://arxiv.org/abs/2612.23926) (December 2026, makers) found its place again in 95–96 % of trials across 14 months and at night, against at most 33 % for other complete systems. On a real walking robot over 1.5 km: 96–99.5 % against at most 57 %. Of the poses it returned, 94–96 % were right, so about one in twenty was confidently wrong.
- [MASt3R-SLAM](https://arxiv.org/abs/2412.12392) maps with one uncalibrated camera at 15 pictures a second on an RTX 4090, with about 4 cm average path error on a standard indoor set.
- A [hand-held gripper with a sports camera](https://arxiv.org/abs/2402.10329) tracked itself to 6.1 mm and 3.5° against motion capture.

**Doors and drawers**

- From sight alone, one detector got [hinge directions wrong by 34.9° and called only 54 % of hinges hinges](https://arxiv.org/abs/2609.21751). When a person opened the thing once with an instrumented gripper, direction error fell to 1.5°, hinge position error to 23 mm, and every joint type was right.

### Inferences

- One gentle pull is worth more than a better camera for articulated things.
- Scale is the cheap fix for picture-to-3D models: one printed marker of known size, or two calibrated cameras, removes most of a "half the size" error.
- SAM 3's weights should take about 1.7 GB at 16 bits (850 million × 2 bytes), so a 12 GB card should hold them. That is arithmetic, not a test. Expect far more than 30 ms.
- FoundationPose, Fast-FoundationStereo and MASt3R-SLAM were timed on desktop cards. A laptop RTX 5070 Ti should run each alone, but not all three live. That is a guess until timed.

### Gaps

- No measured speed or memory for SAM 3 or the stereo models on a laptop RTX 5070 Ti; only vendor blogs, which we left out.
- No independent accuracy test of the D405 at close range. Luxonis and Stereolabs shop pages refused our requests, so no confirmed OAK-D or ZED prices.
- No home benchmark that gives position error in centimetres after furniture has moved.
- Several of these models come with their own licences. We did not check them clause by clause.

## How well can physical properties be judged before and during touch?

### Takeaway

From sight, expect friction wrong by a quarter to a half, and mass wrong by about a fifth for familiar small things but far more when contents are hidden. One lift, push or slide cuts the error several-fold. Nobody we found checks whether their stated ranges hold as often as claimed, which is the very thing we care about.

### Cited Findings

**From a picture**

| Property | Method | Error | Test |
|---|---|---|---|
| Friction | [GPT-4V](https://arxiv.org/abs/2609.18920) | 0.209, or 55 % | six measured points |
| Friction | [NeRF2Physics](https://arxiv.org/abs/2404.04242) | 0.155, or 36 %; [rerun by others](https://arxiv.org/abs/2609.18920): 0.217 | the same six points |
| Friction | [PhysVGGT, 2026](https://arxiv.org/abs/2609.18920) | 0.102, or 22.5 % | the same, makers |
| Mass, mostly furniture-sized | [PhysVGGT](https://arxiv.org/abs/2609.18920) | 4.73 kg average; smaller-over-larger ratio 0.655 | 100 objects |
| Mass, small graspable things | [Gemini 3.1 Pro](https://arxiv.org/abs/2603.16958) | ratio 0.778; 0.806 with visual hints | real objects, makers |

- The field's friction-from-pictures results rest on [six measured points on six objects](https://arxiv.org/abs/2404.04242).
- Comparing is easier than measuring. After training, a language model picked the [heavier of two objects 80 % of the time and the more fragile 94.6 %](https://arxiv.org/abs/2309.02561), from 42 % and 65 % before.

**From a video of something sliding.** [PhysVid](https://arxiv.org/abs/2510.02311) filmed objects leaving a slope and sliding across a flat surface, with true friction from a spring gauge (0.105–0.544). This is nearly our rung 1. Agreement with truth (correlation, 1 is perfect):

- plain tracking of the object plus fitting a curve: 0.83;
- video models adapted to the task: 0.73–0.80;
- GPT-4o 0.38, Gemini 2.5 Pro 0.12, Qwen 0.06.

An [earlier real test](https://arxiv.org/abs/2309.15703) that estimated friction while tracking boxes from colour-and-depth video had a mean error of 0.082 where always answering zero gave 0.164, and blamed the rest on physics missing from its model.

**From a lift.** [PhysCaP](https://arxiv.org/abs/2608.21031) (real arm, five objects of 13–963 g, makers):

- picture alone: wrong by 151.5 g on average (755 answers);
- the same, with raw motor torque, the object's name or both handed to the language model: no significant improvement (134.5–217.4 g);
- ordinary arithmetic on the same torque after a lift: 38.1 g (250 lifts).

The sensing was fine; the language model could not do the sum. The same system told ripe from unripe avocados by squeezing.

**From a push**

- [PhyPush](https://arxiv.org/abs/2605.26284) estimates mass and friction from one push using only the arm's own motion. In simulation the relative error is 2.4 % for mass and 5.4 % for friction in the trained range, and about 15 % outside it. Real tests cover 47 object–surface pairs with ten pushes each, shown only as plots. It ran on an RTX 5070 Ti.
- [Poke and Strike](https://arxiv.org/abs/2509.00178) pokes until its own uncertainty is low enough, then hits a puck at a target: 90 % success in simulation against 40 % at most for others; 8 of 9 on a real robot (makers).

**From handling**

- For doors and drawers, [one instrumented opening](https://arxiv.org/abs/2609.21751) gave inertia errors of 10–14 % for the heavier objects and 30–64 % for light ones. A language model's guess was too low every time, by 83.5 % for a full drawer. With the measured model robots reached the goal in 87 % of tries; with the guess, 60 %.
- Amazon's vision [underestimated free space by 36 mm](https://arxiv.org/abs/2505.04572) on average; after feeling with the arm the bias was 0.15 mm. The spread hardly changed (40 against 34 mm): touch removed the bias, not the scatter.

**An old idea worth keeping.** [Choosing the next poke by how much it should teach](https://arxiv.org/abs/2404.07344), with explicit probabilities for material, mass, volume and stiffness, was shown on a real arm in 2024 with simple tools.

### Inferences

- For our slide: an object leaving a ramp at 1 m/s stops after v²/(2µg). With friction 0.30 that is 17 cm; with 0.40, 13 cm; with 0.20, 25.5 cm. So the best published sight error (±0.1) turns into a 13–25 cm range. A camera good to a millimetre is about a hundred times finer than the ignorance about friction. **For rung 1, seeing is not the limit; knowing the surface is.**
- This fits the archived project's failure: naming a material pair and looking up a number is the 36–55 % error method.
- Recipe: sight for a wide first range, one poke to narrow it, plain arithmetic (not a language model) to turn the poke into a number, then commit.

### Gaps

- We found no paper that scores stated ranges, such as "how often did the 90 % range hold?", for mass or friction judged from sight.
- Centre of mass and fragility in absolute terms: only rankings and small demonstrations.
- Mass, friction and stiffness change with dust, wear and damp. We found no perception benchmark that repeats a measurement on another day.

## How many cameras, where, and do 3D inputs beat pictures?

### Takeaway

One wrist camera plus one fixed camera is a sound default, but more cameras can hurt. Moving to look helps when things are hidden. Zooming in on the relevant patch may matter more than the number of cameras. Good 3D beats pictures; bad 3D can be worse than none.

### Cited Findings

**Wrist against fixed.** A [real sponge-grasping test](https://arxiv.org/abs/2203.12677) trained both views on 360 demonstrations to the same 85 %. When table height, clutter or table texture changed (20 starts each), the wrist view kept 52 % and the fixed view 20 %.

**More is not better.** [AV-ALOHA](https://arxiv.org/abs/2409.17435) compared seven camera layouts (50 tries in simulation, 20 real):

- picking a hidden object: moving camera plus wrist 60 %, fixed only 40 %, fixed plus wrist 35 %, all together 15 %;
- putting a peg in a hole in plain view: moving camera 42 %, fixed 48 %, all together 36 %.

**Zooming.** [FoveaVLA](https://arxiv.org/abs/2610.20064) (real, 2026, makers) crops and enlarges the relevant region. One outside depth camera with crops reached 70.8 %, two reached 77.1 %, and the best wrist-camera rival 52.1 %. Without crops its own two versions fell to 6.3 % and 41.7 %.

**Moving to look**

- [ActiveScale](https://arxiv.org/abs/2609.18514): 30 % to 70 % on five real tasks (makers).
- [A language model that asks for new views](https://arxiv.org/abs/2612.20083): 22.4 % to 56.5 % with perfect views, 49.4 % with views rebuilt from depth pictures, at about $2.35 per success (17 simulated tasks).

**Fragility.** One team saw a [3 cm shift of the wrist camera halve success](https://arxiv.org/abs/2603.05868).

**3D against pictures**

- For: across [125 simulated tasks](https://arxiv.org/abs/2402.02500) point clouds often beat colour and colour-plus-depth. [DP3](https://arxiv.org/abs/2403.03954) improved on picture-based policies by 24.2 % over 72 simulated tasks and reached 85 % on four real ones with 40 demonstrations each.
- Both ways: [Robo3R's real tests](https://arxiv.org/abs/2602.10101), 16 tries each, ran the same policy on three inputs:

| Task | Colour | Depth camera | Better 3D |
|---|---|---|---|
| Sweeping beans | 10 | 4 | 14 |
| Driving a screw into a 2 mm-clearance hole | 2 | 7 | 15 |
| Making breakfast | 5 | 11 | 12 |
| Pouring | 9 | 16 | 16 |

- Against: the best program on the third-party [PhAIL board](https://arxiv.org/abs/2612.16633) uses colour cameras alone.

### Inferences

- 3D mostly pays when data is scarce or clearance is small. That describes a small team, not a large one.
- Camera position belongs in the prediction. Before every session, check that the camera hasn't moved, by looking at a fixed marker.

### Gaps

- We found no independent real-world comparison of one, two, three and four cameras on the same tasks. Every gain above comes from the makers.

## What cheap sensing measures well?

### Takeaway

A fixed camera close above a flat printed pattern measures position to about a millimetre for next to nothing. The same markers a few metres away are wrong by centimetres. Phone LiDAR (the phone's laser depth sensor) is useless for millimetres. In every cheap set-up we read, a fixed offset from calibration was larger than the random error, and only an outside check finds it.

### Cited Findings

| Method | Measured accuracy | Conditions, tester | Cost |
|---|---|---|---|
| [AprilTag](https://arxiv.org/abs/2105.13731) (printed square code) | 0.39 mm, 0.77°, found every time | within 50 cm and 60°; tested on a programmed moving platform by authors of a rival tag | paper |
| The same, further or steeper | 3.6 mm, 4.6°, found 65 % | the same test | paper |
| [AprilTag at 1–3 m](https://arxiv.org/abs/2608.28830) | about 33, 26 and 17 mm for 4, 6 and 12 cm tags (our sum from the ratios given) | against motion capture, by makers of a rival | paper |
| [BlobBoards](https://arxiv.org/abs/2608.28830) (2026, printed dots) | 3.6–5.0 mm at 1–3 m | the same, makers; 2 s per picture on an RTX 4070 | paper |
| [Camera over a printed chessboard floor](https://arxiv.org/abs/2509.17346) | 0.92 and 0.69 mm average, worst 6.4 mm; 0.36° | makers; truth labelled by hand in the same pictures | about $100 camera, $5–10 per m² |
| [Home-made motion capture](https://dergipark.org.tr/tr/download/article-file/6097084) | repeats to 0.09–0.20 mm; distances wrong by 0.2–3.4 mm | makers; still or slow targets; reference good to ±2 mm | comparable build it cites: about $1,620, against about $27,000 professional |
| [Phone LiDAR](https://www.nature.com/articles/s41598-021-01763-9) | ±1 cm on things larger than 10 cm | independent, 2021 | a phone |

- Hiding only 10 % of an AprilTag dropped detection [from 74 % to 11 %](https://arxiv.org/abs/2608.28830). Small tags at a distance sometimes flip: in the worst tenth of readings the angle was off by 25° or more.
- In a [2026 drone test](https://arxiv.org/abs/2610.06215) the random error at about 2 m was 12 mm, but a constant 46 mm set-up offset sat on top. The home-made motion capture shows the same pattern: its worst distance was wrong by 3.36 mm, of which 3.357 mm was a fixed offset.

**Sound**

- A [contact microphone](https://arxiv.org/abs/2406.19464) (it hears vibration through the gripper) raised wiping from 40 % to 85 % and flipping from 25 % to 90 %, 20 tries each, real, makers. An ordinary room microphone was no substitute.
- A [microphone array](https://arxiv.org/abs/2612.28126) that turns sound into a picture raised success by 21 % over five contact tasks (400 real tries across four policies, December 2026, makers).

### Inferences

- For rung 1: camera fixed square-on above the table, a printed board flat on the surface, a tag on the object, all within about 50 cm where possible. If the object is thicker than the board, correct for its height. An object 5 cm tall under a camera 100 cm up looks about 5 % further from the picture's centre than it is, which is 10 mm at 20 cm (our sum: 20 × 5/95). This one error is bigger than all the others.
- Lay a steel ruler in every film. It is the outside check that finds the fixed offset.
- A phone microphone samples 44,000–48,000 times a second (from memory, unchecked), so it can time an impact far more finely than a 240 pictures-a-second film. That makes bounce tests nearly free.

### Gaps

- No measured accuracy found for phone sound timing: [the phyphox paper](https://arxiv.org/abs/1804.06239) describes the tool without an error figure.
- No test of a current phone's LiDAR against a good reference, and none of cheap motion capture on fast movement.

## What do frontier vision-language models still get wrong?

### Takeaway

They are now good enough to steer a robot arm through everyday picking, yet poor judges of contact, unsteady in 3D geometry, and biased towards saying "it worked". Use them to propose, never to score.

### Cited Findings

**Judging the outcome**

- [FailBench](https://arxiv.org/abs/2609.03611) (September 2026; 2,197 attempts from 14 sources, 12 of them real; 13 judges): the best reached 0.77 where a coin gets 0.50. On tasks decided by contact none passed 0.60. Specially trained failure detectors did worse than general models. Cropping to the part that decides the outcome helped by about 2 points.
- [TouchSafeBench](https://arxiv.org/abs/2605.31196) (2026, mainly simulated): on spotting a present or coming collision the best model scored 56 % and an expert person 74 %. Adding depth did not reliably help.

**Space**

- [SpatiaLab](https://arxiv.org/abs/2602.03916) (1,400 questions on real pictures): best 54.9 % against 87.6 % for people.
- [PhAIL](https://arxiv.org/abs/2612.16633): two slower models spent 43–62 % of their reasoning working out how the wrist camera's picture maps to the robot's axes, and guessed the lens.

**Physics and doing**

- [CHAIN](https://arxiv.org/abs/2602.21015) (simulation, February 2026): best model 22.9 % of tasks; interlocking puzzles about 3 %.
- [RoboMetriX](https://arxiv.org/abs/2612.08560) (simulation, December 2026): asked to estimate a shape attribute, GPT-6 Astra scored 70.5; asked to act on it, 30.0. Five of nine models scored below 10 overall on acting. Step-by-step guidance lifted one task from 22.5 % to 62.5 %.
- [QuantiPhy](https://arxiv.org/abs/2512.19526) (size, speed and acceleration from video): the best model scored 53.1 and people judging by eye 55.6. The authors find that models lean on what things usually are, rather than on what the video shows.
- [PhysVista](https://arxiv.org/abs/2610.00559) (October 2026): on judging relative scale no model passed 45 %, while simple spatial questions reached 72–85 %.

**Evidence the other way.** With no robot training GPT-6.2 Astra finished [81.1 % of 100 real runs](https://arxiv.org/abs/2612.16633), ahead of every specialised robot model on that board. On thin objects it completed 77 % where the previous version managed 35 %. [RoboX](https://arxiv.org/abs/2612.46910) reports 60 % to 88 % on a real two-armed robot by giving a model better tools (makers). The benchmarks above are partly behind the newest models.

### Inferences

- "Knows but can't do" (70.5 against 30.0) and "had the torque but couldn't do the sum" are the same lesson: give the model a ruler and a calculator, not more pictures.
- An AI agent that both acts and marks its own work would overstate success. Our measurement step must be a camera, a scale or a switch.

### Gaps

- FailBench, SpatiaLab and QuantiPhy, as we read them, did not test the newest models. We found no independent contact benchmark that includes GPT-6.2.

## Verdict for Demiurge

**1. What it gives that the others don't.** It turns the world into numbers that can be checked. Every other way of tackling robotics needs it twice: to know the start, and to find out afterwards whether the prediction was right.

**2. Best proof in the real world.** On ordinary colour cameras alone, a general model finished [81.1 % of 100 real manipulation runs](https://arxiv.org/abs/2612.16633) and 93.9 % on pick-and-place, scored by operators who did not know which system was running, at a company that did not make the models (it does run the leaderboard, so this is third-party rather than academic). Human operators with cameras reached 95.6 % over 263 runs. For measuring, an [independent test of over 3,000 frames per camera](https://arxiv.org/abs/2501.07421) puts a $375 depth camera under 1 cm error within a metre.

**3. Where it breaks.** Hidden contents: a full drawer's effective mass was [guessed 83.5 % too low](https://arxiv.org/abs/2609.21751). Contact: no model judged contact-heavy assembly [better than 0.60, where chance is 0.50](https://arxiv.org/abs/2609.03611). Glass: a depth-camera policy went [0 for 30](https://arxiv.org/abs/2509.02530) until its depth was corrected.

**4. What it costs.**

- (a) Leaders: data-centre cards and very large labelled sets. We found no published training bill for SAM 3 or FoundationStereo.
- (b) A small team: the model weights are free to download, with licences to check. A camera already owned plus printed boards costs a few tens of dollars (our estimate). A depth camera is $325–375. Letting a language model choose views and act cost [about $2.35 per success](https://arxiv.org/abs/2612.20083) in simulation. One person, one laptop graphics card, days rather than months.

**5. What a small team could do that large labs neglect.** Publish *honest ranges* for friction and mass. The standard friction-from-pictures test has [six points](https://arxiv.org/abs/2404.04242), and we found nobody scoring whether a stated 90 % range holds 90 % of the time. Twenty household objects on two surfaces, measured on more than one day, with predictions committed first, would be several times larger and the first of its kind that we know of. Labs skip it because it is dull, not because it is hard.

**6. The smallest experiment.** Two weeks, under $100 beyond a phone or webcam (our estimate): kitchen scale, spring gauge, printed board, lamp.

- *Days 1–2, the ruler.* Place an object 20 times at positions set by a steel ruler and compare. Continue only if the worst error is under 2 mm.
- *Days 3–10.* Take 20 objects × 2 surfaces = 40 pairs. For each, commit a 90 % range for sliding distance three ways: (A) one fixed range for everything, ignoring the picture; (B) from a photograph, by a vision-language model; (C) from the photograph plus one filmed slide, with friction worked out by plain curve fitting. Then film five more slides per pair, some on another day; that makes 240 slides in all.
- *Score.* How often the ranges held the median of the five slides, and how wide they were. An honest 90 % method holds at least 33 of 40; it would score 32 or fewer only about 4 % of the time (our binomial sum).
- *Drop judging by sight* if B, once widened to hold 33 of 40, is no narrower than A. *Drop the one-poke idea* if C is not at least twice as narrow as B while holding 33 of 40. If C fails only on the other day, the limit is the surface and not the seeing, and no camera will fix it.

**7. Borrow.** Seeing is improving fastest where the largest labs spend most, so a small team should take it ready-made and put its own effort into measuring, and into honest ranges after one touch. **Sure: high** on borrowing the seeing; **medium** that ranges from one poke will hold, since no one has published that test.
