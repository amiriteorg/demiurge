# The SO-101 arm pair and the Bambu A1 and P1S: what they can do, and what to add first

Checked 31 December 2026. "Makers" means the people who built the thing also tested it. "Computed" means I worked it out from the arm's published [model file](https://github.com/TheRobotStudio/SO-ARM100/tree/main/Simulation/SO101). Torque is turning force: 1 N·m is about 10 kg·cm. Prices exclude shipping and tax.

**Short answer.** The arm is a good bench for cutlery, sponges, socks, small cloths and light cups within about 30 cm. It cannot carry a normal dinner plate, a wet towel or a pan. Its position error at the tip is millimetres, not tenths. Spend first on cameras, light, a weighing plate and soft parallel jaws, not on a bigger arm.

## 1. The arm itself

### Takeaway

Plan with **130 g at 30 cm reach for a 7.4 V follower on its 5 V supply, and 260 g held for long or 460 g lifted briefly for a 12 V one**. Expect the tip to land within about 4 mm when it always arrives from the same side, and 9 mm when it does not.

### Cited Findings

**Size and joints.** Five joints and a gripper, so it cannot take every hand angle. [A maker of a stronger version puts reach at 441 mm](https://github.com/roboninecom/SO-ARM102/blob/main/docs/specifications.md). The model file gives links of 116, 135 and 160 mm and a mass of 632 g.

**Two versions.** The [parts list](https://github.com/TheRobotStudio/SO-ARM100) offers a 7.4 V servo (16.5 kg·cm stall at 6 V, run from a 5 V supply) and a 12 V servo (30 kg·cm). Stall is where the motor stops. The follower uses gear ratio 1:345 on every joint. The [leader](https://huggingface.co/docs/lerobot/so101) uses 1:191 (base, elbow), 1:345 (shoulder) and 1:147 (wrist, gripper), so a hand can push it, and is always 7.4 V.

**What the servo may do for long.** Far less than stall: [10 kg·cm for the 12 V servo](https://www.dfrobot.com/product-2962.html) and [4 to 5 kg·cm for the 7.4 V one](https://www.mantech.co.za/Datasheets/Products/STS3215-200620A.pdf).

**Payload reports.** A project collaborator wrote ["around 200g roughly" at 7.4 V and 300 g at 12 V](https://github.com/TheRobotStudio/SO-ARM100/issues/56), depending on orientation. Robonine, the maker cited above, rates the SO-101 at 150 g. A [paper](https://arxiv.org/abs/2603.09051) claims 1 kg for a 12 V arm printed with four walls, but that is a push at 18.6 cm, near the base.

**Play and repeatability.**
- [371 public arms](https://github.com/CyberNative-AI/holdcheck), measured from recordings: median lost motion 0.75° (base), 0.79° (shoulder), **2.59° (elbow)**, 1.14° (wrist). At the tip, 95 % of positions fall within 3.6 mm when approached from one side and 9.2 mm from any side. Bending of the printed parts comes on top.
- [One seller's bench test](https://github.com/TheRobotStudio/SO-ARM100/issues/134) of a 12 V servo found 0.87° play against a stated maximum of 0.5°, and errors of 1.8 to 2.6° under load.
- LeRobot halves the servo's stiffness setting to stop shaking. [One user](https://github.com/huggingface/lerobot/issues/3400) measured the target missed by 63 encoder steps (5.5°) instead of 27.

**Speed.** On [a real 7.4 V follower](https://github.com/KarinaKKarinaK/ActuatorID.jl/blob/main/docs/RESULTS_REAL.md) top speed was 4.4 to 4.7 rad/s (about 260° per second), with 11 to 34 ms between command and motion.

**Heat.** In the same seller's test, holding 15 kg·cm settled at 48 °C, while swinging ±90° reached 60 °C after 50 minutes and 71 °C after about 110. [Datasheets](https://akizukidenshi.com/goodsaffix/ST-3215-C044%20SEPC.pdf) say the servo cuts out above 70 °C, though the test first saw no cut-off.

**Failures people report.** [Gripper servos burnt out by squeezing too long](https://github.com/huggingface/lerobot/issues/2819), [shoulder overloads](https://github.com/TheRobotStudio/SO-ARM100/issues/66), and [voltage dips along the thin servo cable](https://github.com/TheRobotStudio/SO-ARM100/issues/132). The real follower above saw its supply swing between 5.2 and 8.6 V at the elbow ([telemetry](https://github.com/KarinaKKarinaK/ActuatorID.jl/blob/main/hardware/results/so101_telemetry.md)). The same datasheets state **"Waterproof: No"**.

**Telling the versions apart.** The servo label carries the type: [C001, C044 and C046 are 7.4 V; C018 and C047 are 12 V](https://wiki.seeedstudio.com/robotics/soarm_physical_ai_course_chapter_6/). A 7.4 V servo on 12 V reports ["Input voltage error"](https://github.com/TheRobotStudio/SO-ARM100/issues/174). The usual driver board passes the supply straight through.

### Inferences

**Payload, computed.** Best pose found for each reach, out of about 54,000 tried.

| Reach from base axis, gripper level | 7.4 V on 5 V, short lift (0.68 N·m) | 12 V, long hold (0.98 N·m) | 12 V, short lift (1.47 N·m) |
|---|---|---|---|
| 20 cm | 289 g | 470 g | 761 g |
| 25 cm | 237 g | 396 g | 652 g |
| 30 cm | 135 g | 260 g | 460 g |
| 35 cm | 60 g | 166 g | 335 g |
| 40 cm | 2 g | 91 g | 235 g |
| 45 cm | none | 42 g | 168 g |

With the gripper pointing down at 30 cm, the three figures fall to 43, 169 and 372 g. The 0.68 N·m column is half of a stall torque I scaled down to 5 V, so treat it as a guess. The rest agrees with the 200 g, 300 g and 150 g reports.

**Why reach costs so much.** Stretched level, the arm's own parts load the shoulder with 0.103 kg × 89 mm + 0.104 × 214 mm + 0.178 × 318 mm, times 9.81 = 0.86 N·m. [Another person got the same figure](https://github.com/A11Bots/so101-arm). That is 88 % of the 12 V servo's long-term rating and about twice the 7.4 V one's.

**A cheap gain.** A 7.4 V servo run at 7.4 V stalls at [19.5 kg·cm](https://www.dfrobot.com/product-2961.html), against roughly 13.5 at 5 V. Short lifts then approach the 12 V "long hold" column. Heat limits do not improve nearly as much, and such servos refuse anything [above 8.0 V](https://github.com/KarinaKKarinaK/ActuatorID.jl/blob/main/hardware/results/so101_registers.md).

**Safe way to identify an unknown arm.** Read the labels and the power brick. If still unsure, power it from 5 V: the 12 V servo accepts [4 to 14 V](https://www.dfrobot.com/product-2962.html), so 5 V harms neither. Then read the servo's stored maximum voltage. A value of 80 means 8.0 V, so a 7.4 V servo.

**Gripper.** From the meshes, the gap between the tips is 48 mm at 20° opening, 76 mm at 40° and 101 mm at 60°. One jaw swings, so the jaws form a wedge that pushes round things out. LeRobot limits the gripper to half torque, which gives about 18 N at 12 V and 8 N on 5 V, halved again after an overload.

**What it can lift at 30 cm, gripper level**

| Object | Mass | 7.4 V on 5 V | 12 V |
|---|---|---|---|
| Fork, spoon, knife | [30 to 34 g](https://www.eng.yale.edu/grablab/pubs/Calli_ICAR2015.pdf) | yes | yes |
| Sponge | 6 g (same source) | yes | yes |
| Sock | about 30 g, assumed | yes | yes, also wet |
| Light mug | 118 g (same source) | just | yes |
| Ceramic mug | about 350 g, from memory | no | short lifts |
| Bowl | 147 g (same source) | only nearer | yes |
| T-shirt, dry | 105 g (same source) | just | yes |
| T-shirt, wet | 200 to 300 g, assumed | no | short lifts |
| Hand towel 50 × 100 cm | 250 g at an assumed 500 g/m² | no | dry only |
| Full 0.5 litre bottle | about 520 g, assumed | no | only within 25 cm |
| Test-set plate | 279 g (same source) | no | by weight, not by grip |
| 26 cm dinner plate | [0.73 kg](https://www.ikea.com/ee/en/p/daggaster-plate-dotted-grey-10607828/) | no | **no** |
| Frying pan | 950 g (same source) | no | **no** |

A dinner plate fails twice. Held level by its rim it twists the jaws with 0.73 × 9.81 × 0.13 m = 0.93 N·m, which 2 cm pads could only resist with some 47 N.

### Gaps

No published wear-life study or independent payload test over reach. Gripper force of the stock jaws has no direct measurement that I found.

## 2. Can one joint serve as the test rig of rung 2?

### Takeaway

**Yes, as a rehearsal, and it is worth doing before buying the rig.** Use the **wrist-roll joint** with the forearm clamped level. It cannot replace the bought rig for torque accuracy without a small power meter.

### Cited Findings

- [ActuatorID](https://github.com/KarinaKKarinaK/ActuatorID.jl) (MIT, December 2026, makers, one real follower and one leader) fits a whole SO-101 from about three minutes of its own motion. Error against the real arm fell from 51 to 8 milliradians (2.9° to 0.47°) on 42 recordings made a day later.
- It fails in two places that matter here. With 250 g in the gripper, values fitted on the empty arm were off by 15.7 milliradians, against 9.3 when loaded recordings were included. A fit made on cold servos went from 10.9 to 46 milliradians (2.6°) off at the leader arm's loaded elbow two hours later.
- In one pose, weight and stiffness cannot be told apart, so use several weights or poses.
- Published fits exist for [both voltages](https://github.com/Rhoban/bam/tree/main/bam/params) from a pendulum rig (Apache-2.0).

### Inferences

**Why wrist roll.** With the forearm level the joint's axis is level, so a printed bar with a weight swings in a vertical plane, as rung 2 wants. The model gives −157° to +163° of travel and an empty gravity load of only 0.002 N·m. The shoulder and elbow already carry 0.8 and 0.4 N·m of arm. All six servos are the same type, so another joint can later show how much they differ.

**Set-up without buying anything.** Clamp the base, print a saddle that grips the forearm and wrist housing, and clamp that to the table. Bolt a 25 cm printed bar to the gripper body, not between the jaws, which would add their own give. Weigh coins or bolts on a kitchen scale: 200 g at 25 cm is 0.49 N·m. Add printed end stops at ±100° and a box around the swing.

**What gets in the way**
- *Strength.* 1 N·m is twice the long-term rating of a 7.4 V servo. Stay at or below 0.5 N·m there.
- *Torque accuracy.* The servo reports current in 6.5 mA steps and drive level, both uncalibrated. The 5 % goal needs a power meter, either rung 2's $6.90 one or [this one](https://www.adafruit.com/product/5832) ($14.95).
- *Play.* The encoder sits at the output shaft, so it misses the bending of printed parts. Play needs a dial gauge, or at least a phone camera on a long pointer.
- *Settings.* Read the servo's stiffness, dead zone and limits first, and set them explicitly. LeRobot changes them on connect.
- *Wear.* Burn-out here costs the arm. Keep a [spare servo](https://www.dfrobot.com/product-2962.html) ($19.90 for 12 V, [$17.90](https://www.dfrobot.com/product-2961.html) for 7.4 V).

**The rung's own bar.** It allows a predicted range of up to ±2°. A free tool's typical error is already about 0.5°, so passing on a cold, lightly loaded joint proves little. The honest test is the third, heavier weight and a **hot** repeat, where that tool's fit missed by 2.6° on one joint. The same joint tapping the weighing tray from list A could later rehearse rung 3.

### Gaps

I found nobody using an SO-101 joint this way. ActuatorID's results come from one author and are three weeks old.

## 3. Household jobs shown on these arms

### Takeaway

Light, flat, close-by jobs work: folding a small towel, placing bread, wiping. **I found no measured dish-washing or laundry-loading result on this arm.** Good results come from 50 to 250 demonstrations per task, or from a general model that takes minutes per try.

### Cited Findings

| Job (all real world) | Result | Method and tester |
|---|---|---|
| Fold a small towel in half | [15/15 for two large models, 9/15 for the small ACT model](https://arxiv.org/abs/2605.20774) | 50 demonstrations per task; the benchmark's authors |
| Bread onto plate; open toy oven; erase whiteboard | best 14/15; 8/15; 8/15 | same |
| Ten such tasks | [120/150, against 0.53 for the best trained model](https://arxiv.org/abs/2612.42946) | open general model (Qwen4-35B) writing code, one hand-guided demonstration per object, **one wrist camera only**; makers |
| Same method, a second arm and a kitchen counter | 41/50 | makers |
| Clean a toilet, two arms on a small mobile base | [60 % strict over 20 tries; 90 % with one human nudge](https://arxiv.org/abs/2611.15381) | 250 demonstrations; makers. SmolVLA and GR00T scored 0 |
| Pick household objects by description | [29/45 agent, 24/45 best model](https://arxiv.org/abs/2610.36420) | benchmark authors |
| Press lift buttons, XLeRobot | [12 presses, 5.8 to 12.3 minutes each](https://arxiv.org/abs/2609.31770) | makers |
| Pick and place, two arms on wheels | [98.7 % of 75](https://arxiv.org/abs/2603.09051) | a person steering; makers |

- The toilet team names five joints and short reach as limits.
- In the 150-try study, objects stood 20 to 35 cm from the base and a try took a median of 4 to 15 minutes, depending on the task. It ran on a 7.4 V arm; the second arm was 12 V.
- Mobile versions: [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) (Apache-2.0; [base from $184](https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/BOM.md)) and [XLeRobot](https://github.com/Vector-Wangel/XLeRobot) (Apache-2.0; two arms on a cart, from about $660).
- My search of public Hugging Face recordings found 100 or more SO-101 sets named after folding and after towels, 32 after socks, 5 after laundry and 3 after dishes. A recording is not a success.

### Inferences

Towel folding works because cloth is light and forgives millimetres. The same trained models scored 0 to 5 of 15 on stacking blocks. First chores should forgive position error too: wiping, sorting socks, dropping cutlery into a tray.

### Gaps

No independent repeat of any household result, no LeKiwi success rates, nothing about hot water or steam.

## 4. Printable parts

### Takeaway

Print a **parallel gripper with soft fingers** first; it removes the wedge problem and forgives errors. Print structural parts with **four walls**. Keep printed plastic away from food surfaces and hot water unless covered.

### Cited Findings

**Grippers**

| Part | Licence | Facts (makers) |
|---|---|---|
| [ParaFlex](https://github.com/FrederikHasecke/paraflex-gripper) | Apache-2.0 | Soft fin-ray fingers (ribs that wrap round an object), 50 mm opening, 5.9 to 8.8 N on a kitchen scale, under $20, keeps the stock servo |
| [Robonine parallel](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper) | CERN-OHL-P-2.0 | 84 mm, claims 120 N, slow (14 mm/s), 170 g, about $50 |

**Touch**
- [eFlesh](https://github.com/notvenky/eFlesh) (MIT): a printed soft block with magnets over a magnetic sensor. [Force error 0.27 N, position error 0.5 mm](https://arxiv.org/abs/2506.09994); tested with TPU 95A on a Bambu X1C. A comparable sensor board costs [$9.95](https://www.adafruit.com/product/4022).
- [FlexiTac](https://flexitac.github.io) (CC BY-SA 4.0): thin pressure pads, 32 × 12 points, about $2.50 each to make, with a LeRobot version. The reader board is extra.
- Contact microphone ([$0.95 piezo](https://www.adafruit.com/product/1739)). On a different, industrial arm, adding one raised [whiteboard wiping from 40 % to 85 %](https://arxiv.org/abs/2406.19464) over 20 tests.

**Other.** A [tool changer](https://github.com/chaseab/so101-toolchanger) (CERN-OHL-W-2.0; code GPL-3) made 100 of 100 scripted swaps (maker's test, one arm). The [arm's own folder](https://github.com/TheRobotStudio/SO-ARM100/tree/main/Optional) (Apache-2.0) has wrist and overhead camera mounts and a raised base. The [SO-1016](https://github.com/agafua/SO-ARM1016) (Apache-2.0) adds a sixth joint for about $30.

**Strength.** Links with [four walls and 15 % infill held 18.5 N, two walls 11.1 N](https://arxiv.org/abs/2603.09051) (five pieces each).

**What the printers do well**

| | A1 | P1S |
|---|---|---|
| Frame | open; [256 mm cube](https://cdn.shopify.com/s/files/1/0635/8247/0318/files/A1_Spec_EN_1.pdf) | enclosed, not actively heated |
| Good at | PLA, PETG, TPU | the same, plus [ABS and ASA](https://uk.store.bambulab.com/en/products/P1S) |
| Softest TPU | [90A](https://wiki.bambulab.com/en/knowledge-sharing/tpu-printing-guide) | 85A, with a 0.6 mm nozzle |
| Fibre-filled plastics | needs a [hardened nozzle](https://wiki.bambulab.com/a1/manual/faq) | needs a [hardened nozzle and gears](https://wiki.bambulab.com/en/p1/manual/faq) |

[Bambu's own table](https://cdn1.bambulab.com/filament/a5e185aed14e6/filament-guide-en-4.pdf) gives impact strength across layers as 13.8 kJ/m² for PLA and 13.6 for PETG, but 4.9 for ASA and 88.7 for TPU. PLA softens at 57 °C, PETG at 69 °C, ASA at 100 °C.

**Food and water.** In a [2025 study](https://real.mtak.hu/247468/1/446-article-p135.pdf), printed PETG cups washed in a dishwasher carried fewer bacteria ten days later than hand-washed ones, but adhesion between layers fell by 24 % and impact strength by 23 %.

### Inferences

- TPU 95A for fin-ray fingers on either printer; 85A or 90A only for thin grip pads. Feed TPU from an outside spool, not the AMS.
- PETG for brackets near warm water; PLA, which is stiffer, for dry arm links. Let the bending load run along the layers.
- Printed fingers are acceptable on dirty dishes. For clean ones, cover the gripper with a replaceable food-grade glove.
- **Shoulder spring.** I found no published one for this arm. Cancelling 0.4 N·m with a spring fixed 5 cm above the shoulder and 5 cm along the arm needs 0.4 / (0.05 × 0.05) = 160 N/m. That adds about 110 g at 37 cm, until the elbow becomes the limit. It changes the arm's model, so leave it until after rung 2.

### Gaps

No force figures for these grippers from anyone but their makers. No test of printed fingers in soapy water. AnySkin's price page would not open.

## 5. Software at the end of 2026

### Takeaway

Use **LeRobot 0.7.1** for calibration, recording and training, and a **small local program that alone owns the serial port** for anything a rented model commands. LeRobot by itself does not stop a wrong command.

### Cited Findings

- [0.7.1 appeared on 10 December 2026](https://github.com/huggingface/lerobot/releases). It needs macOS 14, or 15 for the Mac's graphics chip; on Linux, NVIDIA driver 580.65 or newer. For logged-in users it now sends training logs to a private Hugging Face space unless told not to.
- **Few guards.** The step limit is [off by default](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/robots/so_follower/so_follower.py), only the gripper gets reduced force, and there is no table check ([open discussion](https://github.com/huggingface/lerobot/issues/5372)). On disconnect the motors go limp and the arm falls.
- **Other traps.** A joint can keep a [hidden one-turn offset](https://github.com/huggingface/lerobot/issues/5324) until the power is cycled. The follower jumps to the leader's pose at the start. Automatic calibration is [still an open proposal](https://github.com/huggingface/lerobot/pull/4826).
- **Memory.** [Official guide](https://huggingface.co/docs/lerobot/hardware_guide): ACT 2 to 6 GB, SmolVLA 10 to 16 GB, large models 24 to 40 GB. ACT on 50 recordings takes 30 to 60 minutes on a large gaming card and 6 to 14 hours on a Mac.
- **Simulation.** The official MuJoCo model's motor values were [adapted from another robot](https://github.com/TheRobotStudio/SO-ARM100/blob/main/Simulation/SO101/README.md). Its stiffness is 998 N·m/rad where [a real arm behaves like 40 to 90](https://github.com/KarinaKKarinaK/ActuatorID.jl/blob/main/docs/RESULTS_REAL.md), and it allows [more torque than the 7.4 V servo has](https://github.com/TheRobotStudio/SO-ARM100/pull/195). Its elbow zero differs from LeRobot's by [about 5 to 7°, some 3 cm at the tip](https://github.com/TheRobotStudio/SO-ARM100/issues/199).

**Open programs that let a general model drive the arm**

| Program | Licence | How commands are limited |
|---|---|---|
| [CRANE](https://github.com/sunnyraj10411/CRANE) | MIT | Model writes code; 3 cm/s; only the jaw tips are kept in a box. The 120/150 result |
| [so101-control](https://github.com/Danykrane/so101-control) | MIT | One local process owns the port; 2° per step at 30 Hz; table height limit; corrects sag; human stop button |
| [so101-claude-code](https://github.com/ayuugoyal/so101-claude-code) | Apache-2.0 | Tool calls clamped to the calibrated range, 100° per second at most, parks before going limp |
| [so101-dashboard](https://github.com/Hashtag-Robotics/so101-dashboard) | Apache-2.0 | Latching stop, human approvals |

All are tiny projects, most of them weeks old. None I read limits contact force.

**Cost of the rented model.** In one [simulated comparison](https://arxiv.org/abs/2610.36420), 60 tasks cost $14.68 with the best model (85 %) and $1.40 with a cheap one (65 %). Letting the model write code and hand the grasp to a trained model beat direct tool calls, 85 % to 35 %.

### Inferences

**Three layers of limits, each on the owner's side of the network**
1. *In the servos:* position range, maximum torque and overload time for all six joints. These survive a software crash.
2. *In the local program:* step and speed limits, a box for every link and not just the tips, a stop when servo current rises or the weighing plate jumps, and a stop when commands cease.
3. *In the power line:* a switch within reach. The arm will drop, so keep the space under it soft and empty.

**Which computer.** The Mac is fine for the arm, cameras and rented model. A 12 GB laptop card trains ACT comfortably and SmolVLA only just; larger models need a rented card.

### Gaps

I read these programs' descriptions and parts of LeRobot's code, and ran none of them.

## 6. Cameras and light

### Takeaway

One [InnoMaker U20CAM-1080P](https://www.inno-maker.com/product/u20cam-1080p/) ($18.69, 32 × 32 mm, 102° wide) on the wrist and one [Logitech C920s](https://www.logitech.com/en-us/shop/p/c920s-pro-hd-webcam) ($54.99 on sale, $69.99 list) above. A printed calibration board is good enough for this arm **if measured with calipers**.

### Cited Findings

- An [evaluation lab](https://arxiv.org/abs/2607.24481) uses the same InnoMaker camera at the wrist. It reported a misaligned front camera and a blurry wrist view as possible causes of lower scores.
- LeRobot suggests [640 × 480 at 30 frames per second](https://huggingface.co/docs/lerobot/cameras). Full-HD streams [made a follower lag](https://github.com/TheRobotStudio/SO-ARM100/issues/125).
- On macOS, camera numbers can swap after replugging, compressed video may be refused, and [two cameras together may time out](https://github.com/huggingface/lerobot/pull/5897). RealSense depth cameras are called unstable there.
- Room light [cut from 520 to 45 lux](https://arxiv.org/abs/2611.13810) barely changed success in one study (−2.5 points, uncertain by about 20 either way).
- On a Bambu P1P, [20 mm cubes came out about 0.1 mm small](https://terrapinworks.umd.edu/sites/terrapinworks.umd.edu/files/P1P%20vs%20MK3%20Report%202023.pdf). [Flatness matters as much as the pattern](https://nikolasent.github.io/computervision/opencv/calibration/hardware/2024/12/12/Tips-for-better-camera-calibration.html), and laser-printed matte paper is recommended.

### Inferences

0.1 mm in 20 mm is 0.5 %, or 1.5 mm at 30 cm, smaller than the arm's own 4 to 9 mm. Print a two-colour board in matte plastic, let it cool flat on the plate, check it with a steel ruler, and enter the measured square size. For lens calibration, laser-print the pattern on matte paper and glue it to glass.

Compare with a reference picture before each session.

### Gaps

No direct comparison of printed plastic and paper boards. No flatness figures for either printer.

## 7. The bench: two shopping lists

### Takeaway

About **$256 to $270** removes the limits that stop learning now. The second list can wait until the first bench has produced numbers.

### Cited Findings

**List A, under $300**

| Item | Price | Limit it removes |
|---|---|---|
| Wrist camera, [U20CAM-1080P](https://www.inno-maker.com/product/u20cam-1080p/) | $18.69 | Hand hides the object |
| Overhead camera, [C920s](https://www.logitech.com/en-us/shop/p/c920s-pro-hd-webcam) ([C270](https://www.logitech.com/en-us/shop/p/c270-hd-webcam) is $21.99) | $54.99 | No view of the whole table |
| Two [LED work lamps](https://www.ikea.com/us/en/cat/work-lamps-20502/) | $49.98 | Pictures change with the daylight |
| Weighing tray: [5 kg load cell](https://www.adafruit.com/product/4541), [amplifier](https://www.adafruit.com/product/4538), [small controller](https://www.adafruit.com/product/4600) | $17.40 | No independent proof that something was picked up, put down or pressed |
| [Power meter board](https://www.adafruit.com/product/5832) | $14.95 | Uncalibrated current; needed for rung 2 |
| Networked plug, [about $22](https://arxiv.org/abs/2607.24481) | $22 | No power cut within reach |
| [Spare servo](https://www.dfrobot.com/product-2962.html), matching voltage | $19.90 | One burnt servo stops everything |
| [TPU 95A HF](https://us.store.bambulab.com/products/tpu-95a-hf), 1 kg | €20.99 on sale, €34.99 list | Rigid jaws; prints fingers |
| [PETG](https://us.store.bambulab.com/products/petg-hf), 1 kg | about €16 | Softening near warm water |
| [Magnetic sensor](https://www.adafruit.com/product/4022) and two [piezo discs](https://www.adafruit.com/product/1739) | $11.85 | Cannot feel contact |
| Table clamps | [about $9](https://github.com/TheRobotStudio/SO-ARM100) | Base shifts |

Sum, counting euros as dollars and TPU at list price: about $270; about $256 with the TPU on sale. A dial gauge with magnetic stand would add roughly $30 (guess; I could not open a shop price).

**List B, up to $1,500 in total**

| Item | Price | Limit it removes |
|---|---|---|
| List A | $270 | |
| Second follower, same voltage | [$122 in parts](https://github.com/TheRobotStudio/SO-ARM100) | One hand: cannot hold and wipe, or fold larger cloth |
| Wrist joint, [SO-1016](https://github.com/agafua/SO-ARM1016) | about $30 | Hand angles it cannot take |
| Stronger arm, [SO-ARM102](https://github.com/roboninecom/SO-ARM102) (CERN-OHL-P) | $388 with material | Weight and sag: rated 300 g (makers), 3.4 to 3.9 mm bend against 7.5 mm |
| [Light box](https://arxiv.org/abs/2605.20774) | $153 | Changing background and light |
| LeKiwi [wired base](https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/BOM.md) | $184 | Works only within 45 cm |
| Depth camera, [RealSense D405](https://store.realsenseai.com/buy-intel-realsense-depth-camera-d405.html) | $325 | Distance guessed from flat pictures |

Sum: about $1,472.

### Inferences

The weighing tray is the best $17 here. It judges success without a camera and warns when the arm presses on the table.

Skip small inline barrel switches: [Adafruit's is rated 2 A](https://www.adafruit.com/product/1125), and one stalled 12 V servo draws [2.7 A](https://github.com/TheRobotStudio/SO-ARM100/issues/132).

### Gaps

Prices were read on one day; shipping and import fees are unknown.

## What this means for Demiurge

**Now, for nothing**
1. Read the servo labels and power brick. Every number above depends on the voltage.
2. Set torque and position limits in all six servos before any software moves the arm.
3. Weigh the actual cups, plates and cloths. Write down which ones the table in section 1 forbids.
4. Once rung 1 has passed, run the wrist-roll joint as a rung-2 rehearsal: calibrate with known weights, commit the prediction for a heavier one, then repeat hot. Compare with the published fits.

**Next, list A (about $256 to $270), in this order**
1. Power meter, networked plug, spare servo.
2. Weighing tray, two cameras, two lamps.
3. TPU and PETG; print ParaFlex and the camera mounts.

First chore on the bench: **cutlery from a tray into a sorted holder**, or socks into two boxes. All pieces weigh under 40 g, small position errors are forgiven, and the weighing tray scores each try. Measure 20 tries with a person steering before trying any model. If a person cannot reach 18 of 20, the hand is the problem, not the software.

**Later**
- A second follower once one arm sorts reliably; then small-towel folding, the best-supported household result for this arm.
- The sixth joint or the stronger arm only when a written test fails because of hand angle or weight.
- A wheeled base last.

**Do not buy**
- A depth camera first. The 120/150 result used about $214 of hardware and a wrist camera alone.
- A second pair, a ready-made XLeRobot or tactile skins before list A has produced data.
- Bigger servos for this printed arm in the hope of lifting plates. The grip and the bending links fail too.

**Unrealistic with this arm:** dinner plates, pans, loading a dishwasher, wet laundry, anything in or under water. Those need a different body, not a better model.

**What would change my mind**
- A repeatable 700 g lift at 30 cm on this arm, measured by someone who does not sell parts for it.
- A person steering the arm who cannot sort cutlery in 18 of 20 tries, even with soft jaws. Then buy a better hand before anything else.
- A rehearsal in which the hot repeat stays within 1°. Then the bought rung-2 rig may be unnecessary and the money is better spent on the second arm.
