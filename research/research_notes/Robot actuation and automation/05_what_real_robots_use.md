# What real robots use: actuators joint by joint, and why

Compiled 31 December 2026.

Evidence tags used on every fact:

- **[Measured]** measured by someone other than the maker (teardown, third-party lab, benchmark operator).
- **[Own test]** measured by the authors on their own hardware, with a published method.
- **[Claim]** maker's statement (datasheet, product page, manual, patent, earnings call).
- **[Estimate]** analyst, broker or market-report figure.
- **[Report]** press or trade site repeating someone else; not traced to a primary source here.
- **[Inference]** mine.

Method limits. The web-search quota was used up partway through, so later sources were reached only by opening known or linked pages directly. Several maker sites refused access or timed out (ABB, Nabtesco, ANYbotics datasheets, Sharpa, AgileX, Flexiv, MIT DSpace). Gaps caused by this are listed in each section. These sources were read only as search excerpts, not in full: FourWeekMBA, Fast Company, The Robot Report on Apollo, the Agility post on X, the ANYmal paper on SciSpace, and the YAM reseller page.

## 1. Industrial arms, SCARA and delta: what sits at each joint?

### Takeaway
Six-axis arms have settled on two-stage cycloidal (RV) reducers in the big proximal joints and strain-wave (harmonic) reducers in the wrist; this is the most settled choice in the field. The stated reasons are torque, stiffness and shock at the base, against size, weight and near-zero backlash at the wrist.

### Cited Findings

**Joint pattern**
- A 50–200 kg six-axis arm typically has RV on J1–J3 and harmonic on J4–J6; a 10–30 kg arm may have RV only on J1–J2 and harmonic on J3–J6. The article says FANUC, Yaskawa, KUKA and ABB designed product lines around Nabtesco parts and that ABB also uses in-house cycloidal designs in some models, but names no models. [Report] — [EVST reducer comparison](https://www.evsint.com/industrial-robot-reducers-harmonic-cycloidal-rv-comparison-2026/)
- Each six-axis robot uses roughly 3–4 RV and 2–4 harmonic reducers. Chinese industrial-robot demand in 2024 was about 1,366,000 reducers: about 796,000 harmonic and 570,500 RV. Precision reducers are about 35% of robot body cost. [Estimate] — [China reducer deep dive 2026](https://faxiangongchang.com/en/reports/china-reducer-deep-dive-2026)
- RV is described as fitting the first three joints because it takes heavy radial load and impact; harmonic is used in end joints with moderate load. [Report] — [Zane Robotics](https://zanerobotics.substack.com/p/the-technical-gap-in-chinese-robot)

**Reducer properties**

| Property | RV (cycloidal) | Harmonic | Source and tag |
|---|---|---|---|
| Ratio | 30–200:1 | 30–320:1 | [EVST](https://www.evsint.com/industrial-robot-reducers-harmonic-cycloidal-rv-comparison-2026/) [Report] |
| Backlash | 1–3 arcmin | under 1 arcmin | EVST [Report] |
| Rated life | 6,000–15,000 h | 10,000–20,000 h | EVST [Report] |
| Life, best makers | at least 10,000 h (Nabtesco) | at least 20,000 h (Harmonic Drive Systems) | [Deep dive](https://faxiangongchang.com/en/reports/china-reducer-deep-dive-2026) [Report] |
| Efficiency | about 90–96% | about 80–85% | Deep dive [Report] |
| Torsional stiffness | high | lower (the flexspline is a spring) | Deep dive [Report] |
| Price, mid torque, 2025 | $1,200–6,000 Japanese; $500–2,800 Chinese | $800–2,500 Japanese; $350–1,100 Chinese | EVST [Report] |

- Disagreement on harmonic life: the Harmonic Drive CSD/SHD catalogue gives L10 of 7,000 h and L50 of 35,000 h at rated torque and 2,000 rpm input. Life scales with the cube of rated torque over average torque, so half load gives about eight times the life. [Claim, as quoted] — [humanoid.guide on joint life](https://humanoid.guide/humanoid-joint-actuator-lifetime-reliability/)
- Nabtesco's RV share is quoted as over 53% worldwide and about 60% in China by one source ([Zane Robotics](https://zanerobotics.substack.com/p/the-technical-gap-in-chinese-robot)), while another has its China share falling from 54.8% (2020) to 40.2% (2023) and into the 30s by about 2024 ([Deep dive](https://faxiangongchang.com/en/reports/china-reducer-deep-dive-2026)). [Estimate; the two conflict]

**Repeatability, payload to weight, reliability**
- FANUC M-20iD/25: 25 kg payload, 250 kg mass, 1,831 mm reach, ±0.02 mm. [Claim] — [FANUC America](https://www.fanucamerica.com/products/robots/series/m-20/m-20id-25). Payload to mass is 0.10. [Inference]
- Makers advertise MTBF of 40,000 to 100,000 h. A field review of more than 400 factories instead found whole robot cells averaging 88% reliability and 87 minutes between failures. About 80% of stoppages came from equipment around the robot, and only about 2.5% of downtime from gears, reducers and bearings. [Report of field research] — [humanoid.guide, citing The Robot Report](https://humanoid.guide/humanoid-joint-actuator-lifetime-reliability/)
- KUKA claims class-leading MTBF for KR QUANTEC but gives no number on the page. [Claim] — [KUKA](https://www.kuka.com/en-us/products/robotics-systems/industrial-robots/kr-quantec)
- Installed-system prices: small cobots start near $25,000 and full systems can pass $500,000. [Report from a competing vendor] — [Standard Bots](https://standardbots.com/blog/how-much-do-robots-cost)

**SCARA and delta**
- Yamaha sells its YK-XG SCARA as fully beltless, saying this cuts lost motion, raises stiffness, and removes belts that wear or stretch. [Claim] — [Yamaha](https://global.yamaha-motor.com/business/robot/lineup/ykxg/)
- In a delta, all motors stay on the fixed base, so the moving arms can be light composite; that is what gives high speed and acceleration. Direct-drive deltas have reached 30–100 g in research. [Report] — [Wikipedia: Delta robot](https://en.wikipedia.org/wiki/Delta_robot)
- KUKA's KR DELTA is geared (it lists a gearbox lubricated for life) and claims a 0.32 s cycle. [Claim] — [KUKA](https://www.kuka.com/en-us/products/robotics-systems/industrial-robots/kr-delta)
- FANUC DR-3iB: 6–8 kg payload, ±0.03 mm. [Claim] — [FANUC America](https://www.fanucamerica.com/products/robots/series/dr-3ib)

### Inferences
- The split follows load and lever arm rather than brand taste: the base carries the whole arm plus payload and needs stiffness, while the wrist adds mass at full reach and needs smallness. [Inference]
- Transmission wear is rarely what stops an industrial cell, so derated harmonic and RV joints are a solved reliability problem for fixed arms. That does not carry over to joints that take impacts. [Inference]

### Gaps
- No primary parts list (service manual) was opened for a named FANUC, ABB, KUKA or Yaskawa model, so the joint pattern rests on trade sources that agree with each other.
- No verified list prices for the big four. No independent ISO 9283 test results.
- No primary source for the harmonic plus ball-screw-spline layout usually described for SCARA robots.

## 2. Cobots and research arms: what do they use?

### Takeaway
Nearly every commercial cobot and research arm examined uses strain-wave gearing on all joints. The real difference is torque sensing: Franka, KUKA iiwa and Kinova sense torque at the joints, while UR and UFACTORY arms cost less and rely on position control or a wrist sensor.

### Cited Findings

| Arm | Drive | Sensing | Performance | Price | Sources |
|---|---|---|---|---|---|
| UR5 / UR5e | HFUS-2SH harmonic on all six axes, single stage 100:1 (stated for the UR5) [Claim by gear supplier] | UR5e adds a tool-flange force sensor: ±50 N range, ±4 N accuracy [Claim] | 5 kg payload, 20.7 kg, ±0.03 mm [Claim] | not verified | [Engineer Live](https://www.engineerlive.com/node/9690), [UR5e datasheet](https://www.universal-robots.com/manuals/latest/en/datasheets/ur5e/) |
| Franka Research 3 | harmonic drives (stated for the Franka Emika arm in a 2019 paper) [Report] | link-side torque sensor on all 7 axes [Claim] | 3 kg, 18.3 kg, ±0.1 mm in a limited workspace; ±87 N·m on A1–A4, ±12 N·m on A5–A7 [Claim] | $29,900 in 2019 | [FR3 datasheet, July 2026](https://franka.de/hubfs/Datasheet%20Franka%20Research%203_R02212_2.6_EN_July%202026.pdf?hsLang=en), [Blue paper](https://arxiv.org/pdf/1904.03815) |
| KUKA LBR iiwa | harmonic drives [Report] | joint torque sensors on all 7 axes [Claim] | 7 or 14 kg payload [Claim] | above $67,000 in 2019 | [KUKA](https://www.kuka.com/en-us/products/robotics-systems/industrial-robots/lbr-iiwa), [Blue paper](https://arxiv.org/pdf/1904.03815) |
| Kinova Gen3 | gear type not stated on the page | torque sensors in the actuators [Claim] | 2 kg over the full range, 8.2 kg mass, 0.1 mm (6-DoF) or 1.0 mm (7-DoF) [Claim] | not found | [Kinova](https://www.kinovarobotics.com/product/gen3-robots) |
| UFACTORY xArm | harmonic [Claim] | not stated on the page | xArm 5: 3 kg, 11.3 kg, ±0.1 mm. xArm 6: 5 kg payload [Claim] | from $5,299 | [UFACTORY](https://www.ufactory.cc/xarm-collaborative-robot/) |
| Unitree Z1 | harmonic, ratio "60+", about 6 arcmin, 33 N·m max [Claim] | motor-side torque feedback [Claim] | 2 kg (Air) or at least 3 kg (Pro), 4.3–4.5 kg, about 0.1 mm [Claim] | not found | [Unitree Z1](https://www.unitree.com/z1/) |
| Barrett WAM | cable drive, motors in the base, no gearboxes [Claim] | motor current; force control works without force sensors [Claim] | 3 kg (7-DoF), 27 kg, 2 mm standard or 0.2 mm high-precision version [Claim] | $135,000 in 2019 | [Barrett](https://barrett.com/wam-arm), [Blue paper](https://arxiv.org/pdf/1904.03815) |
| Rethink Baxter | series elastic, the one arm in that survey without harmonic drives [Report] | elastic element | not checked | $25,000 for two arms | [Blue paper](https://arxiv.org/pdf/1904.03815) |

- Harmonic Drive's reason for the UR5: the single-stage 100:1 ratio gives enough torque without heavy motors, with zero backlash, letting an 18 kg arm carry 5 kg. [Claim] — [Engineer Live](https://www.engineerlive.com/node/9690)
- Unitree says the Z1's comparatively low ratio leaves the arm soft in position control, with large errors and shaking if the control mode is not tuned. [Claim against its own interest] — [Unitree Z1](https://www.unitree.com/z1/)

### Inferences
- Adding a torque sensor at every joint is how the field makes a high-ratio, high-friction gearbox behave gently. It costs money: the arms with seven sensors were the $30,000–67,000 ones. [Inference]
- Rated payload to mass from the figures above: UR5e 0.24, FR3 0.16, Gen3 (7-DoF, full range) 0.24, Z1 0.47, WAM 0.11, against 0.10 for the FANUC M-20iD/25. [Inference]

### Gaps
- Flexiv (page returned 404) and Dobot were not verified. Kinova's gear type is commonly given as harmonic but no source was opened.
- Current prices for UR5e, FR3 and iiwa were not found.
- No independent repeatability or torque-accuracy measurement was found.

## 3. Low-cost arms for robot learning, 2024–2026: which drives, and which have published success rates?

### Takeaway
Two families dominate. Hobby bus servos at 150–350:1 cost $120 to a few thousand dollars, and planetary "robot joint" motors at 9–40:1 cost $3,000–8,500. Newer arms with real payload have moved to the second family, with the low ratio at the shoulder and wrist and about 40:1 in the middle joints. The strongest published success rates still come mostly from ViperX-based ALOHA, Franka, UR5e and ARX/AgileX arms.

### Cited Findings

| Arm | Actuators by joint | Performance | Price | Sources |
|---|---|---|---|---|
| SO-101 (and SO-100) | follower: six Feetech STS3215 brushed servos, all 1/345. Leader: 1/345 shoulder lift, 1/191 base and elbow, 1/147 wrist and gripper [Claim] | about 35 kg·cm max per servo; significant backlash [Report, by another team] | about $122 follower parts, $230 for the pair [Claim] | [LeRobot docs](https://huggingface.co/docs/lerobot/so101), [SO-ARM100 repo](https://github.com/TheRobotStudio/SO-ARM100), [AhaRobot](https://arxiv.org/pdf/2503.10070) |
| Koch v1 | two XL430 on the first joints, four XL330 further out [Claim] | not stated | about $250 follower [Claim] | [Repo](https://github.com/AlexanderKoch-Koch/low_cost_robot) |
| ViperX 300 (ALOHA) | XM540-W270 (272.5:1) on most joints, two servos each at shoulder and elbow; XM430-W350 (353.5:1) at wrist rotate; 15 arcmin backlash per servo [Claim] | 750 g payload, 1 mm repeatability, 5–8 mm accuracy [Claim] | about $5,600 in 2023; now discontinued | [ViperX spec](https://docs.trossenrobotics.com/interbotix_xsarms_docs/specifications/vx300s.html), [XM540](https://emanual.robotis.com/docs/en/dxl/x/xm540-w270/), [XM430](https://emanual.robotis.com/docs/en/dxl/x/xm430-w350/), [ALOHA](https://arxiv.org/pdf/2304.13705), [Trossen](https://www.trossenrobotics.com/viperx-300) |
| WidowX AI (successor) | drive not stated on the page | 1.5 kg, 700 mm, 1 mm, 4 kg [Claim] | from $4,546 | [Trossen](https://www.trossenrobotics.com/widowx-ai) |
| I2RT YAM Ultra 2 | J1–J4 Damiao DM4340 (40:1), J5–J6 DM4310 (10:1) [Claim, from source code] | 4.6 kg arm [Claim]; 4 kg payload [reseller] | YAM base about $2,999, Ultra 2 about $4,399 [reseller] | [Config](https://raw.githubusercontent.com/i2rt-robotics/i2rt/main/i2rt/robots/config/yam_ultra_v2.yml), [README](https://github.com/i2rt-robotics/i2rt), [Reseller](https://www.roboticscenter.ai/store/product/i2rt-yam-ultra-2-6dof) |
| OpenArm 2.0 | J1–J2 DM-J8009P (9:1, 20/40 N·m), J3–J4 DM4340 (40:1, 9/27 N·m), J5–J7 and gripper DM-J4310 (10:1, 3/7 N·m); two encoders per motor [Claim] | 4.1 kg nominal, 6 kg peak, tool included [Claim] | from $6,500 | [Motor doc](https://abetomo.github.io/openarm/hardware/openarm-2.0/motor), [Joint table](https://roboticscenter.ai/wiki/openarm/hardware), [CNX Software](https://www.cnx-software.com/2026/09/30/openarm-2-0-an-open-source-7-dof-robot-arm-with-qdd-joints-bilateral-force-feedback-in-hand-camera/) |
| ARX X5 | "quasi-direct-drive motors" [Claim via reseller] | about 500 g payload, about ±1 mm, 3.4 kg | about $8,300 [reseller] | [Reseller](https://www.roboticscenter.ai/store/product/arx-arm-x5) |
| AgileX PiPER | not verified | PiPER-X: 1.5 kg, 669 mm, ±0.1 mm, 4.5 kg [Claim via reseller] | PiPER $3,500, PiPER-X $4,250 | [Reseller](https://www.roboticscenter.ai/store/product/agilex-piper) |
| Berkeley Blue (2019) | gimbal motors, 7.125:1 timing belts into 2-DoF bevel differentials, motors shifted toward the shoulder [Own test] | 2 kg, repeatability within 4 mm, 7.5 Hz [Own test] | $3,328 parts at 7 units | [Blue paper](https://arxiv.org/pdf/1904.03815) |
| AhaRobot | STS3215 servos, two per joint working against each other to remove backlash; horizontal SCARA-like arms so motors do not fight gravity [Own test] | 0.7 mm repeatability [Own test] | $1,000 whole robot | [Paper](https://arxiv.org/pdf/2503.10070) |
| HopeJR arm | Feetech servos; a bulkier STS8215 was added to take load after a passive tendon was removed; fingers pulled by line [Claim] | not stated | not found | [Repo](https://github.com/TheRobotStudio/HOPEJr/tree/main/Arm) |
| Reachy 2 | "Orbita" 2D and 3D parallel actuators [Claim]; maxon motors [Report] | about 3 kg per arm [Claim] | about $75,000 [Report] | [Pollen](https://www.pollen-robotics.com/reachy/), [Suppliers](https://humanoid.guide/humanoid-actuator-supplier-landscape/), [AhaRobot table](https://arxiv.org/pdf/2503.10070) |

**Reasons given**
- OpenArm says the 40:1 DM4340 is not a quasi-direct-drive motor and was chosen to balance payload with a compact look; crossed-roller versions go where a joint is supported on one side only. [Claim] — [OpenArm motor doc](https://abetomo.github.io/openarm/hardware/openarm-2.0/motor)
- I2RT changed joint 4 of the YAM Ultra from the 10:1 DM4310 to the 40:1 DM4340 in its second revision. [Claim] — [YAM Ultra v2 README](https://github.com/i2rt-robotics/i2rt/blob/main/i2rt/robot_models/arm/yam_ultra/v2/README.md)
- Blue chose belts over cables for easy assembly and tensioning, durability, over 95% efficiency, low backlash and backdrivability, and to move motors toward the shoulder (about 30% less gravity torque and moving inertia). It accepts lower torque density and heat limits. [Own test] — [Blue paper](https://arxiv.org/pdf/1904.03815)
- ALOHA chose ViperX partly because a failed Dynamixel is cheap and easy to swap. [Claim] — [ALOHA](https://arxiv.org/pdf/2304.13705). ALOHA 2 redesigned the leader gripper with a low-friction rail and a lower-ratio servo with metal gears; it needs about ten times less force, which cuts operator fatigue. [Own test] — [ALOHA 2](https://arxiv.org/pdf/2405.02292)
- Retail module prices: DM-J4310 $115–125, DM-J4340 $155–240, DM-J8009P $395–400, RobStride 01–04 $130–255. [Report] — [Servo guide](https://dreamingofrobots.com/servo-guide/bldc)
- A ZeroErr strain-wave module (50–120:1) lists at $1,440, against $385 for a 9:1 Damiao module: 3.6 times the price for about 0.8 times the peak torque per kilogram. [Estimate] — [CoreMatter](https://corematter.substack.com/p/humanoid-robot-actuator-cost-bom-analysis)

**Published learning results, by arm**

| Hardware | Result (all from the authors' own trials) | Source |
|---|---|---|
| ViperX (ALOHA, ACT) | 80–90% on several fine tasks from about 10 minutes of data; 20% on threading velcro | [ALOHA](https://arxiv.org/pdf/2304.13705) |
| ViperX (Mobile ALOHA) | over 80% on household tasks | [Mobile ALOHA](https://arxiv.org/pdf/2401.02117) |
| ALOHA 2 | shirt hanging 70–75%, shoelaces 40–70%, one gear 95%, all three gears 40% | [ALOHA Unleashed](https://arxiv.org/pdf/2410.13126) |
| ALOHA 2 (Gemini Robotics) | 100% on the full lunch-box packing task | [Gemini Robotics](https://arxiv.org/pdf/2503.20020) |
| Franka (HIL-SERL) | 100% on its tasks after 1–2.5 h of real-world training | [HIL-SERL](https://arxiv.org/pdf/2410.21845) |
| Two Franka FR3 (TRI) | large multitask study | [TRI LBM](https://arxiv.org/pdf/2507.05331) |
| SO-100 | 78.3% average over three tasks (SmolVLA); 61.7% for π0 on the same tasks | [SmolVLA](https://arxiv.org/pdf/2506.01844) |
| AgileX Cobot Mobile ALOHA (RDT) | 50–75% on whole cup-washing tasks | [RDT](https://arxiv.org/pdf/2410.07864) |
| UR5e, Franka, ViperX, ARX, AgileX (π0) | multi-robot training and tests | [π0](https://arxiv.org/pdf/2410.24164) |
| Unnamed two-arm 6-DoF setup (π*0.6) | above 90% on several long tasks | [π*0.6](https://arxiv.org/pdf/2511.14759) |
| WidowX 250 | dataset on a setup of about $4,000 | [BridgeData V2](https://arxiv.org/pdf/2308.12952) |
| Fourier GR-1 humanoid | 76.8% average with full data, 42.6% with 10% | [GR00T N1](https://arxiv.org/pdf/2503.14734) |
| STS3215 arms (AhaRobot) | 6/10 to 10/10 by subtask | [AhaRobot](https://arxiv.org/pdf/2503.10070) |

- Independent durability signal: RoboChallenge runs UR5, Franka Panda, an AgileX ALOHA and ARX-5 for online evaluation. Its operators call the UR5 extremely durable and say the ALOHA and ARX-5 systems fail significantly more often but are much cheaper. No failure counts are given. [Measured, qualitative] — [RoboChallenge](https://arxiv.org/pdf/2510.17950)

### Inferences
- YAM and OpenArm, designed separately, use the same recipe: 40:1 where the arm must hold itself up at mid reach, 10:1 at the wrist. OpenArm also uses a bigger 9:1 motor at the shoulder. Both came from the same motor catalogue, so this is partly shared supply rather than independent agreement. [Inference]
- Learning tolerates poor hardware. ALOHA succeeded with 5–8 mm accuracy because cameras close the loop and the same servo errors are present in training and use. Repeatability and repair time matter more here than accuracy. [Inference]
- Success rates across these papers cannot rank actuators: tasks, data and models all differ. No controlled comparison of the same policy on different transmissions was found. [Inference]

### Gaps
- No published success rate was found in this session for YAM, OpenArm, HopeJR, Blue (teleoperation demos only), Z1 or Reachy 2. LeRobot lists YAM, OpenArm and Hope Jr as supported robots, which is not a result. The search quota ran out first, so treat this as "not found", not "does not exist".
- Reducer types inside PiPER, ARX R5 and WidowX AI were not confirmed.
- No measured backlash was found for the SO-101 servos.

## 4. Humanoids 2023–2026: what is in each joint?

### Takeaway
Humanoids have not settled on one drive. Low-ratio planetary (Unitree and most research machines), cycloidal (Agility, IHMC Nadia), and harmonic plus roller screw (Tesla) all have serious backers. The choice tracks duty: agility and price favour planetary, repeated heavy lifting favours cycloidal or screws, and arms and wrists lean harmonic.

### Cited Findings

**Unitree (best documented)**
- G1 joints share one two-stage planetary design in different sizes. Three teardown readings disagree on ratio: about 15:1 (Munro Live), 20.58:1 for a small lower-leg joint (China Post Securities), and 22.5:1 for the knee (China-Amass). They may be different joints. [Measured] — [humanoid.guide on Munro](https://humanoid.guide/unitree-g1-teardown-reveals-actuator-and-cooling-tradeoffs/), [Longbridge on China Post](https://longbridge.com/en/news/281283080), [humanoid.guide on China-Amass](https://humanoid.guide/planetary-gearbox-humanoid-joints/)
- Munro's panel found the joints easy to backdrive, so motor current can stand in for output torque; the cost is backlash over two stages, offset by sensing output position. Knees have a copper heat pipe on the stator and hips have fans. Ankle motors sit higher on the leg and drive the foot through two rods; the panel criticised the exposed greased joint. [Measured] — [humanoid.guide](https://humanoid.guide/unitree-g1-teardown-reveals-actuator-and-cooling-tradeoffs/), [Mechafeed](https://mechafeed.com/blog/unitree-g1-actuator-teardown/)
- G1 knee torque: 90 N·m (base) or 120 N·m (EDU), dual encoders, crossed-roller output bearings, from $13,500. [Claim] — [Unitree G1](https://www.unitree.com/g1/). H1 and H2 legs: 360 N·m; H2 is $29,900. [Claim] — [H1](https://www.unitree.com/h1/), [H2](https://www.unitree.com/H2). R1 from $4,900. [Claim] — [R1](https://www.unitree.com/R1)
- H1's 189 N·m/kg is best read as a motor figure, not a whole-module one. [Estimate] — [humanoid.guide](https://humanoid.guide/torque-density-humanoid-actuators/)
- G1 joints weigh about 525 g (small) and 1,100 g (large), 49% of the robot's mass. Parts cost is put at about 1,000 and 1,500 yuan each, 27,500 of a 41,600 yuan total. [Estimate from teardown] — [Longbridge](https://longbridge.com/en/news/281283080). SemiAnalysis put a high-end G1 at $8,976. [Estimate] — [RoboStrategy](https://robostrategy.co/news/unitree-robotics-the-ipo-primer)
- Unitree also makes harmonic reducers, but most of its joints are low-ratio planetary. Reasons given: gears cut on ordinary machines, new designs in weeks rather than months, and joints that give way. Costs: heat (about 5 kg with bent arms for 10–15 minutes before cooling) and lower precision. [Estimate] — [RoboStrategy](https://robostrategy.co/news/unitree-robotics-the-ipo-primer)
- The China Post analysts argue that an industrial version will need linear joints for force, stiffness and holding. [Estimate] — [Longbridge](https://longbridge.com/en/news/281283080)

**Tesla Optimus**
- 28 body actuators: 14 rotary (frameless motor, harmonic reducer, torque sensor, two encoders) at 20, 110 and 180 N·m, and 14 linear (frameless motor, inverted planetary roller screw, force sensor) at 500, 3,900 and 8,000 N. Screws are placed as 2 in the elbows, 4 in the wrists and 8 in the legs. [Report of Tesla AI Day material and supply-chain analysis] — [Optimusk](https://optimusk.blog/blog/tesla-optimus-degrees-of-freedom-actuators/)
- Conflict: a summary of Morgan Stanley's Gen 2 breakdown lists 8 linear and 10 rotary actuators. — [FourWeekMBA](https://fourweekmba.com/where-the-money-goes-in-humanoid-robotics/)
- Roller screws were estimated at $1,350–2,700 each, and screws plus reducers at about a third of an average humanoid's parts cost. [Estimate, Morgan Stanley] — [Fast Company](https://www.fastcompany.com/91314612). Actuators for an Optimus-class robot: about $22,000 with Chinese suppliers, about $58,000 without. [Estimate, Morgan Stanley] — [21st Robotics](https://21strobotics.com/engineering-log/what-it-costs-to-build-a-humanoid-robot/)
- Screws are hard to backdrive and their torque varies with angle, so force sensors are needed; the benefit is high force from a small motor, with shock spread over many threads. [Report] — [humanoid.guide](https://humanoid.guide/linear-vs-rotary-actuators-humanoid-joints/)
- October 2026: a Tesla engineer said the body's electromechanical system had largely converged, while the hand had not. [Claim] — [Q3 2026 call transcript](https://evwire.com/p/tesla-tsla-q3-2026-earnings-call-full-transcript)

**Boston Dynamics Atlas (electric)**
- 56 DoF, 90 kg, lifts 50 kg briefly and 30 kg sustained. [Claim] — [Product page](https://bostondynamics.com/products/atlas/). Boston Dynamics cut the number of unique parts sharply and chose parts compatible with automotive supply chains. [Claim] — [Launch post](https://bostondynamics.com/blog/boston-dynamics-unveils-new-atlas-robot-to-revolutionize-industry/)
- The product lead said there are only two unique actuator designs and that a limb can be swapped in under five minutes. [Claim, reported] — [Humanoids Daily](https://www.humanoidsdaily.com/news/the-alien-in-the-factory-boston-dynamics-launches-production-ready-atlas-at-ces-2026)
- Hyundai Mobis is reported to supply all 31 actuators. [Report] — [Asia Business Daily](https://view.asiae.co.kr/en/article/2026030509170556889)
- Transmission unconfirmed: a German technology outlet says electric Atlas and Spot use harmonic drives ([heise](https://heise.de/-10005021)), while Wikipedia mentions planetary roller screws ([Wikipedia](https://en.wikipedia.org/wiki/Atlas_(robot))). [Report; conflicting]

**Agility Digit**
- Digit 5 (September 2026) has a new leg design "engineered to withstand repetitive lifting", with proprietary cycloidal actuators, and lifts 22.7 kg repeatedly, 40% more than before. Digit 4 had logged over 65,000 hours. Digit 5 weighs 129 kg ([Humanoid Mega Hub](https://www.humanoidmegahub.com/news/hello-digit-5-agility-robotics)). [Claim] — [PR Newswire](https://www.prnewswire.com/news-releases/agility-unveils-digit-5-humanoid-robot-built-for-cooperatively-safe-work-at-scale-302878540.html)
- Agility wrote on X that quasi-direct drive is not really feasible at Digit 5's size and that higher reductions are needed. [Claim; seen only as a search excerpt, the page did not open] — [Agility on X](https://x.com/agilityrobotics/status/2113372575695057253)
- Trade press presents cycloidal as new for Digit 5, but a 2024 paper already lists Cassie and Digit as cycloidal plus harmonic. — [Berkeley Humanoid, Table 1](https://arxiv.org/pdf/2407.21781)

**Others**

| Robot | Drive | Tag and source |
|---|---|---|
| Figure 03 | actuators designed in-house, twice the speed with better torque density than Figure 02; gear type not disclosed | [Claim] [Figure](https://www.figure.ai/news/introducing-figure-03) |
| Apptronik Apollo | custom linear and rotary actuators; the linear design was sold on lower cost, efficiency and field repair | [Claim] [Texas Instruments](https://www.ti.com/about-ti/company/case-study/apptronik.html), [The Robot Report](https://www.therobotreport.com/apptronik-unveils-apollo-humanoid-robot/) (read as a search excerpt) |
| 1X NEO | tendon drives throughout; 30 kg robot; 2% torque accuracy, "95%" backdrivability, 2,000,000 cycles at nominal load, 100,000 at three times nominal, one-day service swap | [Claim] [1X](https://www.1x.tech/neo) |
| Berkeley Humanoid | 9:1 planetary in all four sizes, 9.7–81.1 N·m peak, about $10,000 without arms | [Own test] [Paper](https://arxiv.org/pdf/2407.21781) |
| Berkeley Humanoid Lite | 3D-printed cycloidal, $94–188 per actuator, robot under $5,000 | [Own test] [Paper](https://arxiv.org/pdf/2504.17249) |
| IHMC Nadia | cycloidal actuators, up to 158 N·m, chosen because load spreads over many contacts | [Own test] [Paper](https://arxiv.org/pdf/2409.04639) |
| Fourier | 32 precision planetary reducers | [Report] [Deep dive](https://faxiangongchang.com/en/reports/china-reducer-deep-dive-2026) |
| AgiBot, UBTECH | buy harmonic reducers from Leaderdrive | [Report] [humanoid.guide](https://humanoid.guide/humanoid-actuator-supplier-landscape/) |
| LeJu Kuavo | bought about 36,000 joint modules in 2025 at $156, plus $46 of driver each; mostly from a related party | [Audited filing, via analyst] [CoreMatter](https://corematter.substack.com/p/humanoid-robot-actuator-cost-bom-analysis) |

**Reasons given in papers**
- Berkeley Humanoid removed springs and closed linkages and used 9:1 planetary gearing because friction then stays small and easy to simulate, which helps policies transfer. [Own test] — [Paper](https://arxiv.org/pdf/2407.21781)
- Berkeley Humanoid Lite chose cycloidal because it spreads load over more printed material than planetary teeth do. Measured: about 90% mechanical efficiency, up to 0.023 rad backlash when new, and rising backlash but stable efficiency over a 60-hour test. [Own test] — [Paper](https://arxiv.org/pdf/2504.17249)
- The Berkeley Humanoid paper's survey of electric humanoids lists harmonic on TORO, LOLA, WALK-MAN and iCub, and planetary on H1, G1, ARTEMIS, MIT Humanoid, HECTOR and BRUCE. [Report] — [Table 1](https://arxiv.org/pdf/2407.21781)

### Inferences
- In that survey the older research humanoids are mostly harmonic and the newer, learning-oriented ones mostly planetary. This looks like a trend over time, though prices fell alongside it. [Inference]
- Ratio choices rise with body mass and sustained load: 35 kg G1 at 15–22:1, and 129 kg Digit 5 with higher-ratio cycloidal. Published reasons agree that low ratios hit a heat limit. [Inference]
- Digit 5 looks like a deeper commitment to a cycloidal design Agility already used, not a reversal. [Inference]
- Nobody publishes joint life for a walking humanoid, so every durability argument above is reasoning from gears, not field data. [Inference]

### Gaps
- No teardown of Atlas, Digit, Figure, Apollo, NEO or IRON was found. K-Scale details were not retrieved.
- Unitree's M107 ratio, and which Unitree joints use harmonic, were not found.
- Original broker reports (Morgan Stanley, Goldman, Bank of America) were not read; their numbers are second-hand.

## 5. Quadrupeds: what do they use?

### Takeaway
Most quadrupeds follow the MIT Mini Cheetah recipe: a wide motor, a single planetary stage near 6:1, and torque read from motor current. The two best-known commercial exceptions, Spot and ANYmal, use higher ratios with a screw or a spring.

### Cited Findings

| Robot | Hip joints | Knee | Torque sensing | Sources |
|---|---|---|---|---|
| MIT Mini Cheetah | 6:1 single planetary; 480 g, about $300 in parts, about 0.005 rad backlash | adds a belt, 9.33:1 overall | motor current | [Report of Katz 2018] [Servo guide](https://dreamingofrobots.com/servo-guide/bldc), [humanoid.guide](https://humanoid.guide/planetary-gearbox-humanoid-joints/) |
| Unitree Go1 | 6.33:1 planetary, 23.7 N·m | adds a 1.5:1 belt, 35.55 N·m | not checked | [Report] [Servo guide](https://dreamingofrobots.com/servo-guide/bldc) |
| Unitree Go2 | 6.22:1, from counted teeth (9 sun, 47 ring) [Measured] | same motor at all 12 joints [Measured]; about 45 N·m at the strongest joint [Claim] | magnetic encoder on the rotor [Measured] | [Simplexity motor teardown](https://www.simplexitypd.com/blog/unitree-go2-motor-teardown/), [robot teardown](https://www.simplexitypd.com/blog/unitree-go2-quadruped-robot-dog-teardown/), [Unitree](https://www.unitree.com/go2/) |
| Unitree B2 | not disclosed | about 360 N·m max joint torque [Claim] | not stated | [Unitree](https://www.unitree.com/b2/) |
| Boston Dynamics Spot | 51:1 [Claim] | ball screw and push rod, variable ratio, strongest at mid range [Claim] | not stated | [Spot SDK docs](https://dev.bostondynamics.com/docs/concepts/joint_control/supplemental_data) |
| Spot arm | 101:1 on shoulder, elbow and wrist [Claim] | n/a | not stated | same page |
| ANYmal | series elastic ANYdrive: motor, harmonic gear and spring in series [Claim] | same unit | through the spring | [ANYmal paper](https://scispace.com/pdf/anymal-toward-legged-robots-for-harsh-environments-3pqefd4a0u.pdf), [ETH spring study](https://arxiv.org/pdf/2301.03509), [IEEE robots guide](https://robotsguide.com/robots/anymal) |
| Solo (open) | 9:1 two-stage timing belt, 2.7 N·m, 150 g [Own test] | same module | motor current | [Solo paper](https://arxiv.org/pdf/1910.00093) |

- Boston Dynamics' patent gives the reason for a screw knee: the motor sits near the hip so the lower leg stays light, and a slim screw reflects less inertia than a rotary gearbox. [Claim] — [US10253855B2](https://patents.google.com/patent/US10253855B2/en)
- Solo's reasons for belts: low weight, spread load, and tolerance of impact. Small spur gears are a poor fit for jumping robots. [Own test] — [Solo paper](https://arxiv.org/pdf/1910.00093)

### Inferences
- Ratios of exactly 51 and 101 match 50:1 and 100:1 strain-wave sets driven from the other ring, which fits press reports that Spot uses harmonic drives. [Inference]
- Spot is built for hours of inspection carrying payload, not for backflips, and it uses eight times the hip ratio of Go2. The ratio follows the duty here too. [Inference]

### Gaps
- Current ANYmal actuator data was not available; whether ANYmal D or X still uses a spring in every joint rests on one secondary listing.
- Spot's reducer type is not stated by Boston Dynamics in anything opened here.

## 6. Hands: where do the motors sit, and what lasts?

### Takeaway
This is the least settled area. Three layouts compete: motors in the fingers or palm, forearm motors pulling tendons, and small linkage hands with about six motors. Durability is the common complaint: Tesla and Figure say so themselves about the hand or forearm, and Xpeng is reported to have found the same.

### Cited Findings

| Hand | Motor position and drive | DoF | Price | Life or strength | Sources |
|---|---|---|---|---|---|
| Shadow | 20 DC motors in the forearm, tendons | 24 joints, 20 driven [Claim] | about $100,000 or more | needed much maintenance in research use [Report] | [Shadow](https://www.shadowrobot.com/dexterous-hand-series/), [LEAP](https://arxiv.org/pdf/2309.06440), [ORCA](https://arxiv.org/pdf/2504.04259) |
| Allegro | motors in the hand | 16 | about $16,000 (2023); v5 Plus about $11,000 | overheated and failed grasps after 15 minutes [Measured by a rival team] | [LEAP](https://arxiv.org/pdf/2309.06440), [MIDAS](https://arxiv.org/pdf/2607.14487) |
| LEAP | Dynamixel servos in the fingers; XC330-M288 is 288:1 | 16 | about $2,000 | held steady for a 1 h test [Own test] | [LEAP](https://arxiv.org/pdf/2309.06440), [XC330](https://emanual.robotis.com/docs/en/dxl/x/xc330-m288/) |
| ORCA | servos in the forearm, two tendons per joint | 17 with wrist | under 2,000 CHF | over 10,000 cycles, about 20 h [Own test] | [ORCA](https://arxiv.org/pdf/2504.04259) |
| MIDAS (2026) | 13 servos in the hand, rigid links | 16, 13 driven | under $3,000 | 5,143 cycles in 2 h, settling near 49 °C [Own test] | [MIDAS](https://arxiv.org/pdf/2607.14487) |
| Sharpa Wave | motors in the hand | 22 | about $50,000 | not found | [MIDAS](https://arxiv.org/pdf/2607.14487) |
| Wuji | motors in the hand, self-locking joints | 20 | about $16,000 | 300,000 no-load cycles, 15 N fingertip [Claim] | [Wuji](https://wuji.tech/en/hand), [MIDAS](https://arxiv.org/pdf/2607.14487) |
| Inspire RH56 | linkage hand, motors in the hand | 12 joints, 6 driven | about 14,200 yuan per unit at volume [Inference, from purchases below] | 10 N finger, 15 N thumb [Claim] | [Inspire](https://en.inspire-robots.com/product/rh56dfx/), [humanoid.guide](https://humanoid.guide/tendon-driven-humanoid-hands/) |
| 1X NEO (2026) | forearm motors, tendons, 5–15:1 | 25 with wrist | not sold alone | wrist past 2 million cycles; 45 N fingertip [Claim] | [Humanoid Mega Hub](https://www.humanoidmegahub.com/news/humanoid-hands-neo-1x) |
| Tesla Optimus | forearm motors, tendons | 22 claimed; a broker reads 17 driven plus 5 passive | target under $3,000, from about $12,000 [Report] | about 500 h between failures [Report, unverified] | [Optimusk](https://optimusk.blog/blog/tesla-optimus-degrees-of-freedom-actuators/), [WO2026080687](https://patents.google.com/patent/WO2026080687A1/en) |
| Xpeng IRON | very small harmonic joints in the hand | 22 | not found | wore out within a month in factory trials [Report] | [Botinfo](https://botinfo.ai/articles/xpeng-iron-humanoid-robot) |

- Backdrive torque, same force gauge on three hands: MIDAS about 0.02 N·m, Sharpa 0.03–0.62 N·m, Wuji could not be backdriven. [Measured for Sharpa and Wuji, though by a competing design's authors] — [MIDAS](https://arxiv.org/pdf/2607.14487)
- Case for motors in the hand: simpler, easier to maintain, easier to simulate, and no forearm module to add to a standard arm. [Claim] — [MIDAS](https://arxiv.org/pdf/2607.14487)
- Case for forearm motors: a light hand, better cooling, less impact load. Costs: guides wear, cords stretch and calibration drifts. [Report] — [Droids](https://droids.substack.com/p/the-forearm-is-the-new-hand-inside), [humanoid.guide](https://humanoid.guide/tendon-driven-humanoid-hands/)
- OpenAI called hardware breakage one of its main obstacles with the Shadow Hand ([Dactyl](https://arxiv.org/pdf/1808.00177)). It later got more than three times the wrist-tendon life from a larger pulley, and five to ten times the finger-tendon life from better tensioners ([Rubik's cube paper](https://arxiv.org/pdf/1910.07113)). [Measured by a user]
- Prices paid at volume: Unitree bought 1,210 Inspire hands for 17.2 million yuan in the first three quarters of 2025, 96% of its spending on outside hands; whether a unit is one hand or a pair is not stated ([Longbridge](https://longbridge.com/en/news/281283080)); LeJu paid about $3,370 per pair ([CoreMatter](https://corematter.substack.com/p/humanoid-robot-actuator-cost-bom-analysis)). [Audited filings, reported by others]

### Inferences
- What humanoid makers actually buy in volume is simple: 96% of Unitree's outsourced hand spending went to a six-motor linkage hand. High-DoF hands dominate announcements, not purchases. [Inference]
- Larger pulleys and proper tensioners are the best-evidenced fix for tendon life, since a user measured the gain. [Inference]
- Hand life figures cannot be compared: no-load cycles, light grasps and factory work are different tests. [Inference]

### Gaps
- No independent life test under load was found for any commercial hand.
- Sharpa's own specifications, Ability Hand drive details and price, and Tesollo were not retrieved.

## 7. Which choices were later reversed, and why?

### Takeaway
Clear reversals moved toward fewer fluids, fewer springs and fewer motors in the hand. The best documented is Atlas leaving hydraulics. The Tesla hand has changed repeatedly and was still unsettled in October 2026.

### Cited Findings
- **Atlas, hydraulic to electric (2024).** The then CEO said Spot had already shown that light electric motors could be responsive and strong enough, and that electric Atlas is stronger than the hydraulic one. [Claim] — [IEEE Spectrum interview](https://spectrum.ieee.org/atlas-humanoid-robot-ceo-interview). Boston Dynamics' own patent lists leaks, complex plumbing and poor fit to small robots as hydraulic drawbacks. [Claim] — [US10253855B2](https://patents.google.com/patent/US10253855B2/en)
- **Tesla hand, motors from hand to forearm.** Gen 2 had 11 DoF with motors in the hand; the later design moved them to the forearm with about three tendons per finger. — [Optimusk](https://optimusk.blog/blog/tesla-optimus-degrees-of-freedom-actuators/) [Report]. In mid-2025 suppliers were reportedly told of overheating joint motors, weak hands and short transmission life, with at least three hand approaches under test. [Report] — [Electrek, citing LatePost](https://electrek.co/2025/07/03/tesla-optimus-shambles-head-of-program-exits-production-delayed/)
- One site says Musk stated in April 2026 that the patented tendon design "didn't actually work" and had been replaced. [Report; not found in the Q1 2026 call transcript or in two Electrek articles checked] — [Robozaps](https://blog.robozaps.com/b/tesla-optimus-gen-3)
- October 2026: Tesla said custom gears in the hand carry much of the efficiency and reliability burden and are still being developed. Musk named wear and tear on fingers and sensors as the hard part. [Claim] — [Q3 2026 call](https://evwire.com/p/tesla-tsla-q3-2026-earnings-call-full-transcript)
- **Figure 02 forearm.** It was the top hardware failure point over 1,250+ hours at BMW, blamed on tight packaging, three DoF and heat. Figure 03 removed the wrist distribution board and moving cables. [Claim] — [Figure](https://www.figure.ai/news/production-at-bmw)
- **Springs.** ANYmal's researchers wrote that series elastic actuators are hard to control and lack accurate analytical models, and needed a learned actuator model. [Own test] — [Hwangbo et al.](https://arxiv.org/pdf/1901.08652). Berkeley Humanoid left springs out so the robot could be simulated quickly. [Own test] — [Paper](https://arxiv.org/pdf/2407.21781).
- **Rethink** replaced Baxter with Sawyer, which moved to harmonic drives. Whether Sawyer kept series elasticity was not checked. [Report] — [Blue paper](https://arxiv.org/pdf/1904.03815)
- **Trossen** discontinued the ViperX 300 and now sells WidowX AI, with twice the payload (1.5 kg against 750 g) at a similar price. [Claim] — [ViperX](https://www.trossenrobotics.com/viperx-300), [WidowX AI](https://www.trossenrobotics.com/widowx-ai)
- **I2RT** raised the YAM Ultra's fourth joint from 10:1 to 40:1. [Claim] — [README](https://github.com/i2rt-robotics/i2rt/blob/main/i2rt/robot_models/arm/yam_ultra/v2/README.md)

### Inferences
- Electric drives replaced hydraulics once motor torque density was good enough; the older advantage was force, and it has gone at this scale. [Inference]
- Springs lost ground because learned controllers want joints that are easy to simulate, not because springs failed mechanically. ANYmal shows they still work commercially. [Inference]
- Unitree is not a reversal: it has kept low-ratio planetary from its quadrupeds to the G1 and added a second stage as robots grew. [Inference]

### Gaps
- No evidence was found that ANYbotics dropped series elasticity; the assumption in the brief is not supported.
- No maker statement was found on why Trossen or I2RT made their changes.

## 8. What has the field converged on, and where not?

### Takeaway
Convergence is strong where the task is old and fixed (industrial arms, cobots, small quadrupeds) and weak where impact, heat, price and dexterity compete (humanoid legs and hands).

### Cited Findings
The table condenses sections 1–7; sources are given there. Confidence is my judgement of how strongly the evidence shows agreement, not of whether the choice is best.

| Joint or task | What the field converged on | Why | Confidence |
|---|---|---|---|
| Industrial arm, base to elbow | RV cycloidal, 30–200:1 | stiffness, torque, shock | High on the pattern; medium on per-model detail |
| Industrial arm, wrist | harmonic | small, light, near-zero backlash | High |
| Cobot, all joints | harmonic, about 100:1 | compact, hollow, zero backlash | High |
| Force-controlled research arm | harmonic plus a torque sensor on each joint | sensing makes up for gear friction | High |
| High-speed picking (delta) | motors on the fixed base, light arms | low moving mass | High |
| Learning arm under about $500 | hobby bus servos, 150–350:1 | price, quick replacement | High |
| Learning arm, $3,000–8,500 | planetary modules: 9–10:1 at shoulder and wrist, about 40:1 in the middle | payload with some give, 3–4 times cheaper than harmonic modules | Medium: few designs, shared supplier |
| Small quadruped, all joints | one planetary stage, about 6–9:1, sometimes a belt at the knee | impact, torque from current, price | High |
| Large commercial quadruped | higher ratio, with a screw knee or spring | long duty, payload | Medium: two makers, two answers |
| Light or research humanoid legs | planetary, 9–22:1 | impact, simulation, price | High |
| Heavy-work humanoid legs | leaning to cycloidal or roller screw | sustained load, fatigue | Low to medium |
| Humanoid shoulder and waist | split between harmonic and planetary | precision against price and give | Low |
| Ankle | motors up the leg, driving through rods | light foot | Medium: G1 and Tesla-style designs |
| Volume humanoid hand | about six motors with linkages | price, sturdiness | Medium: based on purchases |
| Dexterous hand | none | see below | Low |

### Inferences
**Where the field has not converged**
1. **Humanoid knee and hip under heavy load.** Planetary (Unitree), cycloidal (Agility) and roller screw (Tesla) are all in production or near it. Goals differ, and nobody has published life data.
2. **Linear or rotary legs.** Tesla and Apptronik use linear units; Unitree, Agility and apparently Atlas use rotary. Screw cost and the need for force sensors argue one way, force density and holding the other.
3. **Humanoid arms.** Harmonic with torque sensors, or low-ratio planetary with current sensing.
4. **Hand motor position.** Tesla, 1X, Shadow and ORCA put motors in the forearm; Wuji, Sharpa, Allegro, LEAP and MIDAS put them in the hand.
5. **Hand gear ratio.** From 5–15:1 (1X) to 288:1 (LEAP) and non-backdrivable (Wuji).
6. **How to sense force.** Motor current, joint torque sensor, spring, or fingertip skin.
7. **How many actuator types.** Two in Atlas and one motor in Go2, against six in Optimus.
8. **What a good spec is.** Peak torque density is quoted per motor or per module, and life as no-load cycles, L10 hours or nothing.

**What the pattern suggests**
- Ratio choice follows three questions: does the joint hit things, does it hold a load for long, and how much does position error matter? Impact pushes the ratio down; holding and precision push it up. [Inference]
- Makers rarely reversed a gearbox family once it was working. Reversals were about power source, springs and hand layout. [Inference]
- Treat agreement with care: low-cost arms share one motor supplier, and many planetary legs copy the Mini Cheetah, so ten robots are not ten independent votes. [Inference]

### Gaps
- No controlled comparison was found of the same robot or policy with different transmissions; that would be the strongest evidence and appears to be missing.
- Joint life in the field for humanoids, legged robots and low-cost arms is unpublished.
- Broker reports, service manuals and most patents were not read in full.
