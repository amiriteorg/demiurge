# Quasi-direct-drive actuators: what has been measured, for and against

## 1. What is a quasi-direct drive (QDD), and why does a low gear ratio help?

### Takeaway

A QDD actuator is a wide, high-torque motor behind a small, low-friction gear, usually 3:1 to 10:1. It feels pushes from outside and lets motor current stand in for a torque sensor. The price is that the motor must make most of the torque itself, so it heats up whenever it holds a load.

### Cited Findings

How every number in these notes is labelled:

- **[I]** measured by someone other than the maker of the part.
- **[A]** measured or modelled by researchers on their own design.
- **[M]** maker's or seller's claim.
- **[C]** computed for these notes, formula shown.
- **[E]** estimate.

**Where the line is drawn**

- The Berkeley Blue arm paper calls a drive quasi-direct when the reduction is below 1:10, and uses 7.125:1 belts itself. [Source](https://arxiv.org/pdf/1904.03815)
- A 2026 engineering explainer puts the band at 3:1 to 10:1 and calls QDD a specialised tool, not a general upgrade. [Source](https://www.etedal.net/2026/06/qdd-actuator.html)
- MyActuator, a maker, applies the QDD label only to its single-stage models (X6-8, X8-32, X10-40), not to the rest of the same product line. [M] [Source](https://www.myactuator.com/rmd-x-planetarymotor)
- OpenArm's documentation says plainly that the 40:1 Damiao J4340 in that arm "is not a QDD motor", although the arm is often described as a QDD arm. [Source](https://docs.openarm.dev/1.0/hardware/specifications/motor/)

**Why low ratio matters**

- The outside world feels the motor's rotor through the gear as (rotor inertia) x (ratio squared). The MIT Cheetah paper builds its argument on this. It used 5.8:1, about the largest reduction available from one standard planetary stage. [Source](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- That paper also defines the **impact mitigation factor**: 0 means the leg hits the ground as if its joints were locked, 1 means the joints give way freely. On average the Cheetah scored 90% of what an imagined spring-jointed Cheetah would score. The HUBO humanoid, with high-ratio drives, scored 52% of an imagined spring-jointed HUBO. Part of HUBO's gap comes from heavy actuators low in the leg. [A, model] [Source](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- The torque estimate is simple: motor current x torque constant x ratio. It works only while gear friction is small next to the load. Berkeley Humanoid gives this as its reason for using 9:1 in all its joints: less uncertain friction makes simulation match the hardware better. [Source](https://arxiv.org/pdf/2407.21781)

**The nuance that is usually left out**

- The same MIT paper shows that, for an ideal gearbox, a fixed motor mass and a fixed output torque, reflected inertia comes out the same whatever ratio you choose. The real gains come from a motor that is wide for its mass, fewer gear stages, and less friction. [A, analysis] [Source](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- Going fully gearless would have needed a motor about 76 cm across for the Cheetah's legs, which is why "quasi" exists at all. [A, calculation] [Source](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- A later paper on motor metrics argues that "widest gap radius wins" is also too simple, and that motors should be compared with measures that don't change with the ratio. [A] [Source](https://arxiv.org/pdf/2202.12365)

**Milestone designs**

| Design | Ratio | Main figures (authors' own) | Source |
|---|---|---|---|
| MIT Cheetah 2 | 5.8:1 | Motor about 27 Nm/kg against about 9 Nm/kg for an industrial one | [paper](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf) |
| Stanford Doggo | 3:1 belt | 1.51 Nm continuous, 4.8 Nm peak, about $120 per motor and drive | [paper](https://arxiv.org/pdf/1905.04254) |
| Berkeley Blue arm | 7.125:1 belt | 2 kg payload, parts $3,328 | [paper](https://arxiv.org/pdf/1904.03815) |
| Solo (Open Dynamic Robot Initiative) | 9:1 belt | 150 g module, 2.7 Nm at 12 A, about €4,000 of parts for 8 joints | [paper](https://arxiv.org/pdf/1910.00093) |
| MIT Humanoid | 6:1, knee 12:1 | 34 Nm and 68 Nm modules, no torque sensors | [paper](https://arxiv.org/pdf/2104.09025) |
| Berkeley Humanoid | 9:1 | Four sizes, 9.7 to 81 Nm peak, 4.6 to 34 Nm sustained | [paper](https://arxiv.org/pdf/2407.21781) |
| ATHENA ZERO arm (RAI Institute, 2026) | 5:1 to 10.6:1 | Shoulder 90 Nm peak, 66 rad/s | [paper](https://arxiv.org/pdf/2609.19194) |

### Inferences

- "Quasi-direct" is a behaviour as much as a number. A 9:1 motor with a heavy rotor can feel worse than a 20:1 motor with a light one, because inertia depends on both rotor and ratio. Compare reflected inertia and friction, not the ratio printed on the box.
- About 10:1 is a sensible upper limit for the word, though some researchers stretch it: the DexWrist authors use it for 13:1 ([paper](https://arxiv.org/abs/2507.01008)). Between 10:1 and 25:1 is a middle group that keeps some of the benefits. Several robots marketed next to QDD designs live there (see section 6).

### Gaps

- The Mini Cheetah actuator thesis, a common reference for low-cost QDD motors, could not be opened: the [record page](https://dspace.mit.edu/handle/1721.1/118671) loads but the PDF refuses automated download. No numbers from it are quoted here.
- Seok's earlier MIT papers and the TWIX robot papers were not read.

## 2. What do independent measurements say about torque accuracy, friction, bandwidth, backlash, efficiency and heat?

### Takeaway

Uncalibrated torque from current is typically off by about 5 to 25%, and by a third in one test; a one-time calibration brings that to roughly 3 to 6% of rated torque. Friction is low and response is fast, but the heat limit is severe: RobStride's own tables allow only 22 to 35% of the advertised peak to be held still indefinitely.

### Cited Findings

**Torque accuracy without a torque sensor**

| Actuator | What was found | Label | Source |
|---|---|---|---|
| RobStride RS03, RS06, EL05 | True torque was 1.17, 1.24 and 1.24 times the commanded torque, so 17 to 24% too much. One unit each. Loads were small next to the ratings. | [I] | [ActuBench](https://github.com/orribbie/ActuBench) |
| CubeMars AK10-9 V1.1 | Linear up to rated torque with error below 1 Nm. Above 30 A the magnets saturate: with the maker's constant, error passes 5 Nm at 35 to 50 A (3.07 Nm RMS over the full range), and falls to 0.93 Nm with a fitted curve. | [I] | [TU Darmstadt](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6720369c-1ee4-45f1-a18c-cf3c1f4a25c6/content) |
| CubeMars AK10-9 in a leg exoskeleton | Mean error 0.88 Nm, 5.9% of the 15 Nm rating, after calibration; 1.25 Nm with the maker's constant | [I] | [TU Darmstadt](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6720369c-1ee4-45f1-a18c-cf3c1f4a25c6/content) |
| CubeMars AK80-9 | 95% of errors below 0.39 Nm once friction and saturation are modelled. The torque constant falls from 0.147 to 0.125 Nm/A by 20 A. | [I] | [Univ. of Michigan orthosis](https://arxiv.org/abs/2110.01562) |
| CubeMars AK10-9, AK80-9, AK60-6 | All three gave less torque per amp than specified | [I] | [StaccaToe](https://arxiv.org/abs/2404.05039) |
| MyActuator RMD-X8 V2 | 33% less torque per amp than quoted (1.393 against 2.09) | [I] | [spring retrofit study](https://arxiv.org/abs/2605.24127) |
| Motor in the ATHENA ZERO arm | Very linear (R² 0.997), but the maker's constant was too high: 0.115 quoted, 0.099 measured. The authors say 15 to 20% inflation is routine. | [I] | [paper](https://arxiv.org/pdf/2609.19194) |
| Stanford Doggo leg | Force estimate off by 2.8% on average for a step and 5.3% for a sine wave | [A] | [paper](https://arxiv.org/pdf/1905.04254) |
| MIT Cheetah 2 foot force while bounding | Off by 14 to 23% vertically and 24 to 34% fore-aft, against measured ground force | [A] | [paper](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf) |

- Direction of the error differs. RobStride units gave **more** torque than asked. The CubeMars, MyActuator and ATHENA ZERO motors gave **less** per amp than the data sheet says. Sources are in the table above.

**Friction and back-driving (torque needed to turn the output by hand)**

- AK80-9: below 0.5 Nm from rest, below 2 Nm when moved at 1 to 2 Hz. Gear friction also grows with load, by about 8.8% of the torque being carried. [I] [Source](https://arxiv.org/abs/2110.01562)
- AK10-9: about 0.4 Nm from rest, under 2 Nm walking and about 3 Nm running at 2.2 m/s. Torque ripple with no current was 1.86 Nm peak to peak. [I] [Source](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6720369c-1ee4-45f1-a18c-cf3c1f4a25c6/content)
- RobStride RS03 / RS06 / EL05: sliding friction 0.35 / 0.22 / 0.022 Nm. Breakaway torque on a free shaft was 1.26 / 0.43 / 0.17 Nm. [I] [Source](https://github.com/orribbie/ActuBench)
- Berkeley Blue: 0.89 Nm per belt stage, of which 0.47 Nm was the motor's own magnetic cogging, not the gear. [A] [Source](https://arxiv.org/pdf/1904.03815)
- For contrast, CubeMars lists 0.51 Nm for its [9:1 AK80-9](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) and 4.7 Nm for its [64:1 AK80-64](https://www.cubemars.com/product/ak80-64-kv80-robotic-actuator.html). [M]

**Reflected inertia (how heavy the joint feels)**

- RS03 0.074 kg·m², RS06 0.020, EL05 0.008 with a pendulum test. A second method on the same RS03 gave 0.119, and the tester could not explain the gap. [I] [Source](https://github.com/orribbie/ActuBench)
- AK10-9: 0.0132 kg·m², the same in two units. [I] [Source](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6720369c-1ee4-45f1-a18c-cf3c1f4a25c6/content)
- AK80-9: 0.0092 kg·m². [I] [Source](https://arxiv.org/abs/2110.01562)
- ATHENA ZERO's 90 Nm shoulder unit: 0.00625 kg·m². [A] [Source](https://arxiv.org/pdf/2609.19194)

**Bandwidth (how fast torque can follow a command)**

- Tests differ in size of command and in what is attached, so these are not a ranking.
- MIT Cheetah: 400 Hz for motor current, about 104 Hz for force at the foot, limited by the leg flexing. [A] [Source](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- AK10-9: 59 Hz torque. [I] [Source](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6720369c-1ee4-45f1-a18c-cf3c1f4a25c6/content)
- Hip exoskeleton QDD: 62 Hz, tracking error 1.09 Nm RMS (5.4%). [A] [Source](https://arxiv.org/pdf/2004.00467)
- Whole Berkeley Blue arm: 13.8 Hz torque and 7.5 Hz position. [A] [Source](https://arxiv.org/pdf/1904.03815)
- **Against QDD:** an RMD-X8 V2 managed at most 10.3 Hz without output sensing, held back by sticking friction. Adding a £25 spring and closing the loop on its bend raised the best result to 30.3 Hz. The authors warn that closed-loop figures flatter the comparison. [I] [Source](https://arxiv.org/abs/2605.24127)

**Backlash (free play)**

- AK80-9: 0.15° measured, better than the 0.19° claimed. [I] [Source](https://arxiv.org/abs/2404.05039)
- RMD-X8 V2: 0.334° measured, four times the 0.083° claimed. The authors suspect tooth wear from vibration in shipping. [I] [Source](https://arxiv.org/abs/2605.24127)
- Berkeley Blue, with belts: repeatability averages 2.6 mm at the hand, 3.7 mm worst case. [A] [Source](https://arxiv.org/pdf/1904.03815)

**Efficiency**

- 10:1 cycloidal QDD: 82% peak mechanical efficiency. [A] [Source](https://arxiv.org/abs/2410.16591)
- Berkeley Humanoid Lite's 3D-printed cycloidal gear: about 90%. [A] [Source](https://arxiv.org/pdf/2504.17249)
- MyActuator lists 78% for its 8:1 [X6-8](https://aifitlab.com/products/myactuator-rmd-x6-8-motor) and 79% for its 20:1 [X8-120](https://aifitlab.com/products/myactuator-rmd-x8-120-motor), so ratio alone didn't separate them. [M]
- At the same output torque, a QDD's total efficiency can be equal to or worse than a harmonic drive's, because heat in the windings replaces friction in the gear. [Secondary source] [Source](https://www.etedal.net/2026/06/qdd-actuator.html)

**Heat while turning and while holding still**

RobStride publishes unusually honest tables. They were taken on large aluminium plates at 25 °C. When the output is stalled, one winding phase takes more than its share, so the limits are much lower. All values [M]:

| Model (peak / rated Nm) | Peak torque, held still | Rated torque, held still | Can be held still indefinitely | Share of peak [C] | Source |
|---|---|---|---|---|---|
| RS04 (120 / 40) | 1 s | 130 s | 28.5 Nm | 24% | [manual](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS04/RS04User%20Manual261223.pdf) |
| RS03 (60 / 20) | 1 s | 190 s | 13 Nm | 22% | [manual](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS03/RS03User%20Manual261013.pdf) |
| RS06 (36 / 11) | 1 s | 200 s | 8 Nm | 22% | [manual](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS06/RS06User%20Manual260713.pdf) |
| RS02 (17 / 6 to 7) | 6 s | 867 s at 7 Nm | 6 Nm | 35% | [manual](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS02/RS02User%20Manual260713.pdf) |

- The plates are part of the rating. RS04 is rated 40 Nm on a 345 x 345 mm plate but 35 Nm on a 220 x 200 mm one. [M] [Source](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS04/RS04User%20Manual261223.pdf)
- mjbots qdd100 in still 20 °C air: 12.5 Nm for under 5 s, 10 Nm for 30 s, 6 Nm for 300 s, 2.5 Nm indefinitely. The maker adds that some competitors' "continuous" may mean 30 seconds. [M, published test] [Source](https://blog.mjbots.com/2020/08/07/up-rating-the-qdd100-beta-thermal-bounds/)
- Berkeley Blue rates 2 kg, but held outstretched that lasts about 2 minutes, followed by about 7 minutes of rest. The continuous outstretched figure is about 0.5 kg, with fans. [A] [Source](https://arxiv.org/pdf/1904.03815)

**Life**

- The only endurance figure found is for a 3D-printed gear: 60 hours, with efficiency recovering and backlash rising slightly. [A] [Source](https://arxiv.org/pdf/2504.17249)
- RobStride's warranty is one year and excludes mechanical wear, impact, going over peak torque and commercial use. [M] [Source](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS04/RS04User%20Manual261223.pdf)

**Power needed just to hold 8 Nm [C]**

Formula: P = (torque / (ratio x Km))², where Km is the motor constant on each maker's page. This is winding heat only. It ignores gear friction (which helps a high-ratio drive hold) and electronics, and assumes a cold motor.

| Actuator | Ratio | Km (Nm/√W) | Heat to hold 8 Nm | Mass |
|---|---|---|---|---|
| [AK80-6](https://www.cubemars.com/product/ak80-6-kv100-robotic-actuator.html) | 6:1 | 0.25 | 28 W | 485 g |
| [AK80-9 V3](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) | 9:1 | 0.239 | 14 W | 490 g |
| [AK70-10](https://www.cubemars.com/product/ak70-10-kv100-robotic-actuator.html) | 10:1 | 0.24 | 11 W | 621 g |
| [AKE80-8](https://www.cubemars.com/product/ake80-8-kv30-quasi-direct-drive-actuator.html) | 8:1 | 0.34 | 9 W | 570 g |
| [AK10-9 V3](https://www.cubemars.com/product/ak10-9-v3-0-kv60-robotic-actuator.html) | 9:1 | 0.32 | 8 W | 940 g |
| [AK45-36 V3](https://www.cubemars.com/product/ak45-36-v3-0-kv80-robotic-actuator.html) | 36:1 | 0.15 | 2.2 W | 349 g |
| [AK60-39 V3](https://www.cubemars.com/product/ak60-39-v3-0-kv80-robotic-actuator.html) | 39:1 | 0.15 | 1.9 W | 750 g |
| [AK80-64](https://www.cubemars.com/product/ak80-64-kv80-robotic-actuator.html) | 64:1 | 0.29 | 0.2 W | 850 g |

### Inferences

- Plan with the "held still indefinitely" figure for any joint that fights gravity. If a maker gives none, a quarter of advertised peak is a reasonable first guess [E], taken from the RobStride table above and the qdd100 (2.5 of 12.5 Nm, or 20%).
- One calibration on a lever arm with a scale is worth more than a dearer motor. The CubeMars tests that fitted their own curve cut the error by roughly 30 to 70% (1.25 to 0.88 Nm, and 3.07 to 0.93 Nm, both in section 2's first table).
- The same 8 Nm costs roughly 4 to 70 times more holding heat at 8:1 to 10:1 than at 36:1 to 64:1. That is the clearest number against QDD for arms.
- "QDD means good force control" is only half true. The RMD-X8 study shows a sticky QDD without output sensing losing to the same motor with a cheap spring.

### Gaps

- No independent bench test was found for Damiao, Unitree GO-M8010-6, Encos, High Torque or the MyActuator X6 to X10 range (beyond the X8 V2 above). A public [benchmark list](https://actuatorlist.com/benchmarks) shows the same scarcity: nearly all its entries come from makers or people linked to them.
- For cheap metal-geared units, no hours-to-failure or wear data were found from anyone.
- The RobStride tests covered one unit per model and never came near rated load. The two inertia methods disagree by up to 60% on RS03.
- Torque-constant figures use different current conventions between papers, so compare each only with its own maker's value.
- An exosuit paper reporting about 60% peak efficiency for a pulley-type QDD was seen only as a search excerpt, so it is not relied on: [paper](https://www.mdpi.com/2076-0825/12/1/21).

## 3. Which QDD actuators can be bought, and at what price per Nm?

### Takeaway

Large RobStride and Damiao units are by far the cheapest torque: RS04 and DM-J10010L both cost $255 for 40 Nm rated and 120 Nm peak. CubeMars units with a driver cost roughly three to four times more per rated Nm at similar size, but CubeMars publishes backlash and rotor inertia, which those two don't.

### Cited Findings

Notes for reading the table:

- Specifications are makers' claims [M]. Prices are shop prices read on 30 and 31 December 2026, before tax and shipping.
- The last four columns are computed [C]: torque / mass, and 100 x torque / price.
- Reflected inertia is [C], rotor inertia x ratio², from CubeMars data, unless marked [I]. A dash means not published.
- Speed is the maker's no-load figure unless noted.
- In the backlash column, ' means arcminutes; 60' is 1°.

**Ratio 10:1 or less**

| Actuator | Mass g | Ratio | Rated / peak Nm | Speed rpm | Reflected inertia kg·m² | Backlash | Bus | Price | Rated Nm/kg | Peak Nm/kg | Rated Nm per $100 | Peak Nm per $100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RobStride EL05 | 242 | 9 | 1.8 / 6 | - | 0.0082 [I] | - | CAN | [$80](https://www.seeedstudio.com/Robostride-05-Edulite-Actuator-p-6667.html) | 7.4 | 24.8 | 2.3 | 7.5 |
| RobStride RS05 | 191 | 7.75 | 1.8 / 5.5 | 480 | - | - | CAN | [$110](https://www.seeedstudio.com/Robostride-05-Actuator-p-6666.html) | 9.4 | 28.8 | 1.6 | 5.0 |
| RobStride RS00 | 310 | 10 | 5 / 14 | 315 | - | - | CAN | [$125](https://www.seeedstudio.com/Robostride-00-Actuator-p-6664.html) | 16.1 | 45.2 | 4.0 | 11.2 |
| RobStride RS01 | 380 | 7.75 | 6 / 17 | 315 | - | - | CAN | [$130](https://www.seeedstudio.com/Robostride-01-Actuator-p-6773.html) | 15.8 | 44.7 | 4.6 | 13.1 |
| RobStride RS02 | 380 | 7.75 | 6 / 17 | 410 | - | - | CAN | [$145](https://www.seeedstudio.com/Robostride-02-Actuator-p-6665.html) | 15.8 | 44.7 | 4.1 | 11.7 |
| RobStride RS06 | 621 | 9 | 11 / 36 | 480 | 0.020 [I] | - | CAN | [$210](https://www.seeedstudio.com/Robostride-06-Actuator-p-6668.html) | 17.7 | 58.0 | 5.2 | 17.1 |
| RobStride RS03 | 880 | 9 | 20 / 60 | 195 | 0.074 to 0.119 [I] | - | CAN | [$225](https://www.seeedstudio.com/Robostride-03-Actuator-p-6774.html) | 22.7 | 68.2 | 8.9 | 26.7 |
| RobStride RS04 | 1420 | 9 | 40 / 120 | 200 | - | - | CAN | [$255](https://www.seeedstudio.com/Robostride-04-Actuator-p-6775.html) | 28.2 | 84.5 | 15.7 | 47.1 |
| Damiao DM-J3507 | 150 | 7 | 0.8 / 3 | 460 (24 V) | - | - | CAN | [$120](https://aifitlab.com/products/damiao-dm-j3507-2ec-motor) | 5.3 | 20.0 | 0.7 | 2.5 |
| Damiao DM-J4310 V1.1 | 306 | 10 | 3 / 7 | 200 (24 V) | - | - | CAN | [$125](https://aifitlab.com/products/damiao-dm-j4310-2ec-v1-1-servo-motor) | 9.8 | 22.9 | 2.4 | 5.6 |
| Damiao DM-J6006 | 335 | 6 | 4 / 11 | 226 (24 V) | - | - | CAN | [$150](https://aifitlab.com/products/damiao-dm-j6006-2ec-servo-motor) | 11.9 | 32.8 | 2.7 | 7.3 |
| Damiao DM-J8006 V1.1 | 559 | 6 | 8 / 20 | 194 (24 V) | - | - | CAN | [$210](https://aifitlab.com/products/damiao-dm-j8006-2ec-v1-1-servo-motor) | 14.3 | 35.8 | 3.8 | 9.5 |
| Damiao DM-J8009P | 963 | 9 | 20 / 40 | 168 (24 V) | - | - | CAN | [$395](https://aifitlab.com/products/damiao-dm-j8009p-2ec-servo-motor) | 20.8 | 41.5 | 5.1 | 10.1 |
| Damiao DM-J10010L | 1372 | 10 | 40 / 120 | 100 (24 V) | - | - | CAN | [$255](https://aifitlab.com/products/damiao-dm-j10010l-2ec-servo-motor) | 29.2 | 87.5 | 15.7 | 47.1 |
| Damiao DM-J10010 | 1485 | 10 | 40 / 150 | 150 | - | - | CAN | [$355](https://aifitlab.com/products/damiao-dm-j10010-2ec-servo-motor) | 26.9 | 101 | 11.3 | 42.3 |
| CubeMars AK40-10 V3 | 190 | 10 | 1.3 / 4.1 | 435 | 0.0010 | 18' | CAN | [$135.90](https://www.cubemars.com/product/ak40-10-v3-0-kv170-robotic-actuator.html) | 6.8 | 21.6 | 1.0 | 3.0 |
| CubeMars AK45-10 V3 | 262 | 10 | 2.5 / 7 | 150 | 0.0016 | 18' | CAN | [$155.90](https://www.cubemars.com/product/ak45-10-v3-0-kv75-robotic-actuator.html) | 9.5 | 26.7 | 1.6 | 4.5 |
| CubeMars AK60-6 V3 | 380 | 6 | 3 / 9 | 640 | 0.0009 | - | CAN | [$298.90](https://www.cubemars.com/product/ak60-6-v3-0-kv80-robotic-actuator.html) | 7.9 | 23.7 | 1.0 | 3.0 |
| CubeMars AK70-9 V3 | 540 | 9 | 8.5 / 29.2 | 320 | 0.0070 | 18' | CAN | [$398.90](https://www.cubemars.com/product/ak70-9-v3-0-kv60-robotic-actuator.html) | 15.7 | 54.1 | 2.1 | 7.3 |
| CubeMars AK70-10 | 621 | 10 | 8.3 / 24.8 | 480 | 0.0075 | 0.20° | CAN | [$498.90](https://www.cubemars.com/product/ak70-10-kv100-robotic-actuator.html) | 13.4 | 39.9 | 1.7 | 5.0 |
| CubeMars AK80-6 | 485 | 6 | 6 / 12 | 800 | 0.0022 | 0.22° | CAN | [$569.90](https://www.cubemars.com/product/ak80-6-kv100-robotic-actuator.html), out of stock | 12.4 | 24.7 | 1.1 | 2.1 |
| CubeMars AK80-8 | 575 | 8 | 10 / 25 | 243 (rated) | 0.0079 | 0.38° | CAN | [$469.90](https://www.cubemars.com/product/ak80-8-kv60-robotic-actuator.html) | 17.4 | 43.5 | 2.1 | 5.3 |
| CubeMars AK80-9 V3 | 490 | 9 | 9 / 22 | 570 | 0.0091 | 15' | CAN | [$579.90](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) with driver | 18.4 | 44.9 | 1.6 | 3.8 |
| CubeMars AK10-9 V3 | 940 | 9 | 18 / 53 | 320 | 0.0081 | - | CAN | [$798.90](https://www.cubemars.com/product/ak10-9-v3-0-kv60-robotic-actuator.html) with driver | 19.1 | 56.4 | 2.3 | 6.6 |
| CubeMars AKE60-8, no driver | 260 | 8 | 5 / 12.5 | 240 | 0.0041 | 9' | none | [$218.90](https://www.cubemars.com/product/ake60-8-kv80-quasi-direct-drive-actuator.html) | 19.2 | 48.1 | 2.3 | 5.7 |
| CubeMars AKE80-8, no driver | 570 | 8 | 12 / 30 | 195 | 0.0094 | 9' | none | [$339.90](https://www.cubemars.com/product/ake80-8-kv30-quasi-direct-drive-actuator.html) | 21.1 | 52.6 | 3.5 | 8.8 |
| CubeMars AKE90-8, no driver | 1400 | 8 | 55 / 170 | 200 | 0.0216 | 9' | none | [$483.90](https://www.cubemars.com/product/ake90-8-kv35-quasi-direct-drive-actuator.html) | 39.3 | 121 | 11.4 | 35.1 |
| SteadyWin GIM6010-8 | 388 | 8 | 5 / 11 | 420 | - | 15' | CAN | [$90](https://aifitlab.com/products/steadywin-gim6010-8-planetary-reducer-servo-motor) with GDS68 driver | 12.9 | 28.4 | 5.6 | 12.2 |
| SteadyWin GIM8108-8 | 396 | 8 | 7.5 / 22 | 320 | - | 15' | CAN | [$125](https://aifitlab.com/products/steadywin-gim8108-8-planetary-reducer-servo-motor) with driver | 18.9 | 55.6 | 6.0 | 17.6 |
| MyActuator RMD-X6-8 | 490 | 8 | 4.5 / 8 | 310 | see note | 10' | CAN, RS-485 | [$355](https://aifitlab.com/products/myactuator-rmd-x6-8-motor) | 9.2 | 16.3 | 1.3 | 2.3 |
| Unitree GO-M8010-6 | 530 | 6.33 | not given / 23.7 | 286 | - | - | RS-485 | [$369](https://shop.unitree.com/products/go1-motor) or [$280](https://aifitlab.com/collections/servo-motor/products/unitree-go-m8010-6-motor) | - | 44.7 | - | 6.4 to 8.5 |
| mjbots qdd100 beta 3 | 507 | 6 | 3.3 / 16 | 600 | - | 0.25° | CAN-FD | [$879](https://mjbots.com/products/qdd100-beta-3) | 6.5 | 31.6 | 0.4 | 1.8 |
| Xiaomi CyberGear | 317 | 7.75 | 4 / 12 | 296 | - | - | CAN | [$179](https://aifitlab.com/products/xiaomi-cybergear-micromotor) | 12.6 | 37.9 | 2.2 | 6.7 |

**Above 10:1, for comparison (not QDD)**

| Actuator | Mass g | Ratio | Rated / peak Nm | Reflected inertia kg·m² | Price | Rated Nm/kg | Peak Nm/kg | Rated Nm per $100 | Peak Nm per $100 |
|---|---|---|---|---|---|---|---|---|---|
| Damiao DM-J6216P | 740 | 16 | 10 / 45 | - | [$125](https://aifitlab.com/products/damiao-dm-j6216p-2ec-motor) | 13.5 | 60.8 | 8.0 | 36.0 |
| CubeMars AKH70-16, hollow shaft | 879 | 16 | 26 / 78 | 0.030 | [$598.90](https://www.cubemars.com/product/akh70-16-v-1-0-kv41-hollow-shaft-planetary-actuator.html) | 29.6 | 88.7 | 4.3 | 13.0 |
| MyActuator RMD-X8-120 | 1400 | 20 | 43 / 120 | - | [$645](https://aifitlab.com/products/myactuator-rmd-x8-120-motor) | 30.7 | 85.7 | 6.7 | 18.6 |
| RobStride 10P | 460 | 25 | 14 / 42 | - | [$199](https://www.seeedstudio.com/ROBSTRIDE-DYNAMICS-10P-p-7062.html) | 30.4 | 91.3 | 7.0 | 21.1 |
| Encos EC-A6416-P2-25 | 805 | 25 | 40 / 120 | - | [$925](https://aifitlab.com/products/encos-ec-a6416-p2-25-motor) | 49.7 | 149 | 4.3 | 13.0 |
| CubeMars AK45-36 V3 | 349 | 36 | 8 / 24 | 0.024 | [$185.90](https://www.cubemars.com/product/ak45-36-v3-0-kv80-robotic-actuator.html) | 22.9 | 68.8 | 4.3 | 12.9 |
| SteadyWin GIM8115-36 | 960 | 36 | about 46 / 132 | - | [$255](https://aifitlab.com/products/steadywin-gim8115-36-planetary-reducer-servo-motor) | 47.5 | 138 | 17.9 | 51.8 |
| Damiao DM-J4340P V1.1 | 381 | 40 | 12 / 40 | - | [$175](https://aifitlab.com/products/damiao-dm-j4340p-2ec-servo-motor) | 31.5 | 105 | 6.9 | 22.9 |
| Damiao DM-J6248P | 660 | 48 | 30 / 97 | - | [$265](https://aifitlab.com/products/damiao-dm-j6248p-2ec-motor) | 45.5 | 147 | 11.3 | 36.6 |
| CubeMars AK80-64 | 850 | 64 | 48 / 120 | 0.231 | [$889.90](https://www.cubemars.com/product/ak80-64-kv80-robotic-actuator.html) | 56.5 | 141 | 5.4 | 13.5 |
| ZeroErr eRob 90, harmonic | - | - | 33 to 52 rated | - | [$1,390 and up](https://aifitlab.com/products/zeroerr-erob-90-i-motor) | - | - | about 2 to 4 | - |

**Sources and cautions for the tables**

- RobStride specifications: [product repository](https://github.com/RobStride/Product_Information). It lists factory prices of ¥499 (RS05) to ¥1,199 (RS04) as of July 2026 and says rated torque depends on the specified heat sinks. Its RS02 rating is 7 Nm, but the RS02 manual says 6 Nm. The table uses 6. [M]
- Damiao specifications: [wiki quoting the manuals](https://www.roboticscenter.ai/wiki/damiao-motors). J4310 now has a V1.2 rated 3.5 / 12.5 Nm. The $125 shop listing is for the V1.1. [M]
- Prices for the same Damiao unit vary a lot. Another shop asks [$525 for the J10010L](https://www.roboticscenter.ai/store/product/damiao-dm-j10010l-2ec) and [$805 for the J8009P](https://www.roboticscenter.ai/store/product/damiao-dm-j8009p-2ec), about twice the price in the table.
- CubeMars product pages often show the price without the driver board. For the AK80-9 V3 that is $479.90 against $579.90 with it. [Source](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html)
- The X6-8 page lists inertia of 6.8 kg·cm² without saying whether it means the rotor or the output, so no reflected figure is given. [M] [Source](https://aifitlab.com/products/myactuator-rmd-x6-8-motor)
- CyberGear appears to be ending: a European shop marks it end-of-life and out of stock at €188.90. [Source](https://openelab.io/products/xiaomi-cybergear-micromotor-intelligent-motor)
- High Torque's HTPW-7507 (7:1, 390 g, 3.5 Nm rated) is priced on request, and most of that maker's modules are 20:1 to 36:1. [M] [Source](https://www.hightorquerobotics.com/product)
- The only brand here with an openly published driver design is mjbots. [M] [Source](https://mjbots.com/products/qdd100-beta-3)

### Inferences

- **Best value among real QDD units:** RS04 and DM-J10010L tie at 15.7 rated Nm per $100. In the medium size, RS03 leads (8.9). In the small size, GIM6010-8 and GIM8108-8 (5.6 and 6.0) beat Damiao and CubeMars.
- **Bigger is cheaper per Nm.** Within RobStride, rated torque per dollar rises about tenfold from RS05 to RS04. Fewer, larger motors are the cheap way to buy torque.
- **Gearing up buys torque per kg.** From one maker, going from 9:1 (AK80-9) to 64:1 (AK80-64) triples rated Nm/kg and multiplies reflected inertia by about 25.
- **Cheap QDD isn't automatically light to move.** The RS03 measured 0.074 to 0.119 kg·m², about 12 to 19 times ATHENA ZERO's 0.00625 for a unit with a higher peak. Rotor inertia deserves a question to the seller before buying.
- Peak per dollar flatters every unit, because peak lasts about one second at standstill (section 2). Rank by rated torque, and by hold-still torque for arms.

### Gaps

- RobStride and Damiao publish no backlash or rotor inertia that could be found. Encos and High Torque prices and data are thin.
- Unitree gives no continuous torque for the GO-M8010-6.
- Prices came from a handful of shops on two days. Volume prices, import duty and shipping weren't checked. Euro prices were found for only a few models.

## 4. What goes wrong in practice?

### Takeaway

Overheating while standing or holding is the best-documented complaint. After that come arms that drop when power is lost, joints that forget their position, and missing technical data. Broken gears are often mentioned but hardly ever documented.

### Cited Findings

**Overheating**

- Unitree G1 owners report ankle motors reaching 90 °C after 5 to 10 minutes of standing under one learned controller, against 30 to 45 °C under the stock one. [User report] [Source](https://github.com/NVlabs/GR00T-WholeBodyControl/issues/174)
- Others report a hip shutting down after about 30 minutes of remote control ([issue 71](https://github.com/NVlabs/GR00T-WholeBodyControl/issues/71)) and a G1 falling while idle after a winding-overheat fault, which the owner eased by cutting control gains to 75% ([issue 85](https://github.com/NVlabs/GR00T-WholeBodyControl/issues/85)). [User reports]
- A 2026 study of heavy lifting on a real G1 found that policies failed at much lighter loads than in simulation because waist and finger motors overheated. [A] [Source](https://arxiv.org/abs/2612.10181)
- The OpenArm gripper motor (J4310) overheated squeezing a vial at a stiffness setting of 25 and was fine at 12. [User report] [Source](https://github.com/openvinotoolkit/physicalai/pull/539)
- ATHENA ZERO's authors name overheating under steady load as their main limitation. Software stops the arm at 80 °C, and it can't hold more than 2 kg outstretched for long. [A] [Source](https://arxiv.org/pdf/2609.19194)
- Makers are responding. Unitree says the G1 update of September 2026 cuts heat by 72% at equal torque in the shoulder and waist and adds air cooling. [M, via press] [Source](https://robots-daily.com/unitree-g1-launched-six-upgrades-make-the-humanoid-robot-more-deployable/)

**Falling when power is lost**

- Easy back-driving means nothing holds the arm once power stops. Owners raise this for [OpenArm 2.0](https://github.com/VenetoStato/giorgio/issues/9) and the [reBot B601](https://github.com/Seeed-Projects/reBot-DevArm/issues/91), neither of which has brakes. [User reports]
- RobStride has an "anti-backdrive protection" after power-off. The manual describes it as a damping force felt when the unpowered motor is spun quickly, meant to prevent voltage surges, so it isn't a brake. [M] [Source](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS04/RS04User%20Manual261223.pdf)

**Losing position**

- With one encoder on the motor side, the output angle is ambiguous after a restart. Owners of Unitree motors report a different zero at each power-up. [User report] [Source](https://github.com/unitreerobotics/unitree_actuator_sdk/issues/11)
- PiPER arm owners report joint readings silently drifting, by as much as about 85°, after a joint is forced beyond its holding torque. Only a reset cured it. [User report] [Source](https://github.com/agilexrobotics/piper_sdk/issues/120)
- Units with a second encoder on the output avoid the restart problem. Damiao's "2EC" models have one. [M] [Source](https://www.roboticscenter.ai/wiki/damiao-motors)

**Documentation and honesty of data sheets**

- RobStride has an open request since December 2025 for the inertia, damping and friction that simulation needs. [User report] [Source](https://github.com/RobStride/Product_Information/issues/2)
- A student humanoid team lists the same unknowns, and notes that rated torque assumes a large heat sink. [User report] [Source](https://github.com/triton-droids/robocup-simulations/issues/4)
- A comparison of the GIM6010-8 and CyberGear found both reaching about 10.7 Nm, called CyberGear's documentation minimal and the motor noisy, and noted that another builder got only 3 Nm from a GIM6010-8, perhaps because of a driver current limit. [I, hobby test] [Source](https://hackaday.io/project/202366-the-unnamed-spider-bot/log/239239-steadywin-gim6010-8-vs-xiaomi-cybergear-micromotor)
- On misleading torque and backlash figures, see the measured shortfalls in section 2, for example 33% less torque per amp and four times the backlash on one [RMD-X8 V2](https://arxiv.org/abs/2605.24127).

**Evidence that they can also be tough**

- Berkeley Humanoid fell 38 times on concrete and rough ground. The only two failures came from loose screws and glue, not gears. [A] [Source](https://arxiv.org/pdf/2407.21781)

### Inferences

- Much of the overheating is a control and posture problem: the same G1 hardware runs cool or hot depending on the controller. A QDD robot needs a temperature model and rest postures designed in.
- For an arm that works over people or property, no brakes means a planned answer to power loss: counterweights or springs, a brake on the shoulder, or a battery-backed soft landing.
- Prefer dual-encoder models for any joint that can't be homed safely.

### Gaps

- User reports are single cases without failure rates. They show what can happen, not how often.
- No solid public evidence was found on gear breakage. One secondary article mentions G1 wrist gear failures without data, so it isn't used as a finding.
- A teardown page and some repositories' issue lists could not be read because of access checks or rate limits.

## 5. How does QDD compare directly with high-ratio drives in the same task?

### Takeaway

QDD clearly wins on impact and on fast contact compared with stiff arms that lack torque sensing. Against an arm with good joint torque sensors, one careful test found equal success and only a speed advantage. For steady loads and payload per kg, higher ratios win.

### Cited Findings

**Impact**

- A swinging pendulum was hit against ATHENA ZERO (5:1) and a Franka FR3 (high-ratio, torque-sensed). Effective mass measured 0.83 kg against 3.3 kg, and peak force 124 N against 208 N. [A] [Source](https://arxiv.org/pdf/2609.19194)
- The same paper reports that rotor inertia more than doubles the effective mass of high-ratio arms. It cites earlier work that joint torque feedback can hide only a factor of about 4 to 6 of that motor inertia. [A] [Source](https://arxiv.org/pdf/2609.19194)

**Contact-rich manipulation: the DexWrist study**

A wrist its authors call quasi-direct drive, though its ratio is 13:1, replaced the stock wrist on three arms. [A] [Source](https://arxiv.org/abs/2507.01008)

| Arm | Its original drives | Result with the QDD wrist |
|---|---|---|
| UR3e | Harmonic, stiff | 76% higher success overall. Wiping went from 21.2 to 4.3 s |
| AgileX PiPER | Already back-drivable | 50% higher success. The gain is probably from wrist shape rather than drive type |
| Franka FR3 | High-ratio, with joint torque sensors | Success unchanged (19 of 20 against 20 of 20). Wiping went from 6.1 to 4.3 s |

**Energy in walking**

Cost of transport is energy used per unit of weight and distance. Lower is better. The table was compiled from the literature by the Stanford Doggo authors, across different robots, sizes and speeds. [Source](https://arxiv.org/pdf/1905.04254)

| Robot | Ratio | Cost of transport |
|---|---|---|
| MIT Cheetah 3 | 7.67:1 | 0.45 |
| MIT Cheetah 2 | 5.8:1 | 0.51 |
| ANYmal | High, with springs | 1.23 |
| Minitaur | 1:1 | 2.3 |
| StarlETH | 100:1, with springs | 2.57 |
| Stanford Doggo | 3:1 | 3.2 |
| Cheetah Cub | 300:1 | 9.8 |

- Duke Humanoid cut its cost of transport by 31%, from 1.13 to 0.77, by teaching the controller to let its back-drivable joints swing freely. [A] [Source](https://arxiv.org/pdf/2409.19795)

**Holding and payload**

- ATHENA ZERO's authors state that it can hold less static load than ordinary collaborative arms, that its lower stiffness makes path-following hard, and that it was designed for holds of minutes. [A] [Source](https://arxiv.org/pdf/2609.19194)
- Berkeley Blue's authors call lower torque density the main drawback of the approach. [A] [Source](https://arxiv.org/pdf/1904.03815)

### Inferences

- Ratio alone doesn't decide walking energy. The table has a 1:1 robot at 2.3 and a 7.67:1 robot at 0.45. Size, speed, leg design and control matter more.
- The Franka row is the most useful evidence for a buyer: good torque sensing on a high-ratio arm closes most of the gap in gentle contact. It doesn't close the gap in hard impacts.
- QDD's strongest practical argument in arms is cost: comparable compliant behaviour without a torque sensor in every joint. A single harmonic joint in section 3 costs more than five RS04 units.

### Gaps

- No study was found that builds the same arm twice, once QDD and once harmonic, and compares energy, precision and holding time.
- DexWrist changed wrist geometry as well as drive type, so the two effects aren't separated on the UR3e.
- The cost-of-transport table mixes robots and test conditions. It can't isolate the effect of the drive.
- All of the comparisons above come from teams that built the QDD device.

## 6. Which robots use QDD in which joints, and when do teams move away from it?

### Takeaway

QDD dominates the legs of research robots and the wrists of low-cost arms. At arm shoulders and elbows, many supposedly QDD designs switch to 40:1 or 48:1, and Unitree's G1 uses about 14:1 to 25:1 throughout. The usual reason is holding torque within a small, light package.

### Cited Findings

| Robot | Joints and drives | Is it QDD? | Source |
|---|---|---|---|
| MIT Humanoid | Mostly 6:1, ankle and elbow 9.33:1, knee 12:1 | Yes, knee borderline | [paper](https://arxiv.org/pdf/2104.09025) |
| Berkeley Humanoid | 9:1 in every joint | Yes | [paper](https://arxiv.org/pdf/2407.21781) |
| ATHENA ZERO arm | 5:1 shoulder and elbow, 7.5:1 to 10.6:1 wrist and torso | Yes | [paper](https://arxiv.org/pdf/2609.19194) |
| Robstride-based open humanoid | Legs RS02 and RS03 (7.75:1, 9:1), elbow RS00 (10:1), wrist RS05 (7.75:1), shoulder roll 25:1 | Mostly | [repository](https://github.com/Humanoid-Project/robstride-motor-test) |
| OpenArm | Joints 1 and 2 at 9:1, 3 and 4 at 40:1, 5 to 7 and gripper at 10:1 | Mixed | [docs](https://docs.openarm.dev/1.0/hardware/specifications/motor/) |
| I2RT YAM arm | Joints 1 to 3 at 40:1, 4 to 6 at 10:1 | Wrist only | [config](https://raw.githubusercontent.com/i2rt-robotics/i2rt/main/i2rt/robots/config/yam_v1.yml) |
| I2RT YAM, 7-joint | Two at 48:1, three at 40:1, two at 10:1 | Wrist only | [repository](https://github.com/i2rt-robotics/i2rt) |
| reBot B601 arm | Shoulder to elbow at 40:1, wrist at 10:1 | Wrist only | [shop page](https://www.mybotshop.de/Seeed-Damiao-Actuator-Motor_1) |
| Unitree G1 | Hip pitch, hip yaw and waist yaw 14.3:1; shoulder, elbow, wrist roll and ankle 16:1; hip roll and knee 22.5:1; small wrist joints 25:1 | No, by the 10:1 rule | [simulation constants](https://raw.githubusercontent.com/mujocolab/mjlab/main/src/mjlab/asset_zoo/robots/unitree_g1/g1_constants.py) |

**G1 in more detail**

- A summary of an independent teardown describes the G1's main joints as two-stage planetary at about 15:1, with a heat pipe on the knee motor and fans at the hips. [I, secondary] [Source](https://mechafeed.com/blog/unitree-g1-actuator-teardown/)
- Reflected inertia from the published constants comes to 0.0036 kg·m² (16:1), 0.0102 (14.3:1), 0.0251 (22.5:1) and 0.0043 (25:1). [C: rotor x total ratio² + middle stage x second ratio² + output stage] [Source](https://raw.githubusercontent.com/mujocolab/mjlab/main/src/mjlab/asset_zoo/robots/unitree_g1/g1_constants.py)

**Why teams leave QDD**

- **Payload in a small package.** OpenArm chose 40:1 at joints 3 and 4 for payload while keeping the arm slim. [Source](https://docs.openarm.dev/1.0/hardware/specifications/motor/)
- **Size and weight at the shoulder.** The authors of a wearable data-collection device chose a 40:1 Damiao J4340 over the 6:1 J8006, and note that the version with a stronger bearing adds friction. [A] [Source](https://arxiv.org/pdf/2606.14218)
- **Gravity alone can use up the budget.** A YAM user calculates up to 14.8 Nm on joint 2 just from the arm's own weight, against 9 Nm rated for the 40:1 motor there. A 9:1 motor of similar size would be further short. [User calculation] [Source](https://github.com/i2rt-robotics/i2rt/issues/122)
- **Even the mixed OpenArm is time-limited.** Version 2.0 quotes 4.1 kg held for one minute in the worst posture, and 6 kg for a few seconds. [M] [Source](https://www.cnx-software.com/2026/09/30/openarm-2-0-an-open-source-7-dof-robot-arm-with-qdd-joints-bilateral-force-feedback-in-hand-camera/)
- **Industry is choosing per joint.** A drive maker describes the emerging humanoid layout as harmonic drives in the upper body and low-ratio planetary drives in the legs. [M, vendor view] [Source](https://www.ti5robotics.com/news/xinwen/Direct-Drive-or-Reducer-The-Humanoid-Joint-Debate-Ends-in-a-Hybrid.html)

### Inferences

**Direct answer to "are quasi-direct-drive motors the best?"** They are the best choice for some joints and the wrong one for others.

| Job | Is QDD a good choice? | Why |
|---|---|---|
| Legs that run, jump or fall | Yes, first choice | Survives impact, feels the ground, wastes little energy when swinging |
| Fast, contact-rich arm work and learning from demonstration | Yes | Low effective mass, easy hand-guiding, simple to simulate |
| Wrists and grippers on low-cost arms | Usually | Loads are small, compliance matters; watch gripper heating |
| Shoulder and elbow holding a load | Usually not alone | Holding heat; use 16:1 to 50:1, counterbalance, or an oversized QDD |
| Precise or stiff work such as machining and accurate placement | No | Backlash, low stiffness, millimetre-level repeatability in the QDD arm measured |
| Vertical loads that must not fall | Only with a brake | Nothing holds when power is lost |
| Lightest arm for a given payload | No | High-ratio planetary units give about 1.5 to 3 times the rated Nm/kg |

- The 14:1 to 25:1 range looks like the practical compromise. With a small rotor, the G1's 16:1 joint has less reflected inertia (0.0036) than the 9:1 AK80-9 (0.0091). A well-made mid-ratio drive can beat a clumsy QDD on QDD's own measure.
- A sensible low-cost starting point [E]: RS03 or RS04 class units in the legs and at a counterbalanced shoulder, 25:1 to 48:1 at the elbow or an unbalanced shoulder, and 10:1 units in the wrist. Size gravity-loaded joints by the hold-still figure.

### Gaps

- Joint-by-joint drive details for the Unitree Z1, ARX X5 and TWIX were not found or not reachable.
- The G1 ratios come from simulation constants credited to Unitree, not from an official data sheet.
- No team was found that published a full before-and-after comparison when replacing QDD joints with higher ratios. The reasons above are stated design choices, not measured outcomes.
- The web-search allowance ran out during this work. Later facts came from opening known addresses directly, so newer independent tests may exist that these notes miss.
