# What physical tasks demand from joints, and what the drive does to contact, control and learning

Status tags on every number:
**[measured]** = reported from an experiment in the cited source. **[claim]** = datasheet, vendor or author statement without test data I could check. **[computed]** = my arithmetic, formula shown. **[chart]** = I read it off a published figure, so treat it as about ±0.1 Nm/kg or ±0.3 W/kg. **[estimate]** = judgement.

Research note: the shared web-search budget ran out partway through. After that I only opened primary sources whose addresses I already had. Gaps caused by this are listed in each section. Current to 31 December 2026.

## 1. How much torque, speed and power do human joints use, and how often?

### Takeaway
Legs need about 1.5 to 2.4 Nm per kg of body mass and 4 to 6 W/kg at peak for daily life, and up to 3.1 Nm/kg and 14 W/kg for running. Average power is 5 to 9 times lower than peak. Arms in daily life are slow (about 3 rad/s at shoulder and elbow, up to 8.5 rad/s at the wrist) and mostly fight gravity, so arm torque is set by payload and reach, not by acceleration.

### Cited Findings

**Legs**
- Recommended peaks for daily life, from a review pooling walking, stairs, slopes, lifting, sit-to-stand and trip recovery: hip 2.4, knee 1.5, ankle 1.9 Nm/kg; 5.8, 4.1 and 4.3 W/kg; 500, 550 and 300 deg/s [measured inputs, authors' recommendation] — [Grimmer et al. 2020](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00013/pdf)
- Sport raises the need most at the ankle, to 3.1 Nm/kg and 13.8 W/kg. Trip recovery sets the hip torque, not walking [measured] — [Grimmer et al. 2020](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00013/pdf)
- For continuous walking on slopes the authors suggest covering a mean absolute power of 1 W/kg at hip and knee and 0.6 W/kg at the ankle [authors' recommendation] — [Grimmer et al. 2020](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00013/pdf)
- Sprinting is far beyond this: 53 W/kg at the hip and 66 W/kg absorbed at the ankle in one study; a second study gives lower values (26 W/kg hip, 40 W/kg ankle in stance), so sources disagree by about half [measured] — [Grimmer et al. 2020](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00013/pdf)
- Per-task peaks, moment in Nm/kg and power in W/kg [chart], from Figures 3 and 4 of [the same review](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00013/pdf):

| Task | Hip | Knee | Ankle |
|---|---|---|---|
| Fast walking | 1.2 / 1.2 | 0.85 / 1.6 | 1.5 / 3.0 |
| Stairs up | 0.55 / 1.1 | 1.1 / 2.5 | 1.3 / 2.3 |
| Stairs down | 0.6 / 0.4 | 1.35 / 4.1 | 1.1 / 2.4 |
| Walking up a slope | 1.85 / 4.0 | 0.75 / 1.6 | 1.95 / 4.4 |
| Walking down a slope | 0.9 / 0.4 | 1.25 / 2.9 | 0.9 / 1.7 |
| Squat lift, 15 kg load | 1.65 / 3.1 | 0.4 / 1.0 | 1.0 / 0.8 |
| Running | 1.2 / 4.0 | 2.6 / 10.2 | 3.1 / 13.8 |
| Trip recovery | 2.4 / 5.8 | 0.55 / 2.3 | 1.1 / 1.5 |

- Humans climb about 47 to 66 stairs a day [measured, cited in review] — [Grimmer et al. 2020](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00013/pdf)

**Arms and wrist**
- Mean peak speeds in daily activities: shoulder 172, elbow 173, wrist 486 deg/s (3.0, 3.0 and 8.5 rad/s). Mean maximum isometric strength: 53.9, 55.2 and 8.5 Nm; men 73.5, 70.9 and 10 Nm [measured, compiled from Rosen, Hogrel and Plewa] — [ANYexo 2.0 paper, Table III](https://www.research-collection.ethz.ch/server/api/core/bitstreams/13902de2-d07b-4b2a-8acc-a0d473b1ddd4/content)
- Velocity effects contribute about 1/100 of total arm joint torque in daily tasks; acceleration about 1/10 at shoulder and elbow and nearly half at the wrist (24 activities, six people) [measured motion, modelled torque; read from abstract only] — [Perry, Powell and Rosen 2009](https://doaj.org/article/9cac4c87461b4b4c8c9829d302d288f4)
- 3 Nm at the wrist covers 93% of daily activities; wrist speeds are 10 to 53.3 rpm (1.0 to 5.6 rad/s); reflexes take 50 to 100 ms, which the authors translate to 10 to 20 Hz [literature values compiled by the authors] — [DexWrist](https://arxiv.org/abs/2507.01008). This disagrees with the 8.5 rad/s wrist speed above.
- Maximum effective position bandwidth of the human biceps is 2.3 Hz. A human arm weighs about 4 kg and can lift about 4 kg, but not continuously [literature value and authors' statement] — [Blue, Gealy et al. 2019](https://arxiv.org/abs/1904.03815)
- Healthy adults' dominant arm is active 9.1 hours a day (SD 1.9; 74 adults, wrist accelerometers) [measured; search abstract only] — [Bailey and Lang 2013](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_1492704593)

**Hand**
- One flexed adult finger resisted 26.5 N in a pull-out test; robot hands in the same test ranged from 5.8 N to 37.4 N [measured; small informal test] — [LEAP Hand, Table III](https://arxiv.org/abs/2309.06440)
- Human-like slip control needs a total latency of 70 ms or less [literature value cited by authors] — [Matos et al. 2025](https://www.cambridge.org/core/product/B87750B14E5D66920D34193E81ABD23F/core-reader)

**Forces and weights of common tasks**

| Item | Value | Tag and source |
|---|---|---|
| Accessible interior door, limit | 5 lbf (22.2 N) | rule, [US Access Board](https://www.access-board.gov/ada/guides/chapter-4-entrances-doors-and-gates/) |
| Handles, switches, controls, limit | 5 lbf (22.2 N), one hand, no tight pinch or wrist twist | rule, [US Access Board](https://www.access-board.gov/ada/guides/chapter-3-operable-parts/) |
| Fridge door opened from inside, limit | 66.7 N at the latch edge | rule, not typical use, [16 CFR 1750.5](https://www.law.cornell.edu/cfr/text/16/1750.5) |
| USB-C insertion / extraction | 5 to 20 N / 8 to 20 N | specification, [GCT USB4085](https://gct.co/files/specs/usb4085-spec.pdf) |
| Bolts, class 8.8, maximum | M5 7.0, M6 11.8, M8 28.8, M10 57.3 Nm | handbook, [Engineering ToolBox](https://www.engineeringtoolbox.com/metric-bolts-maximum-torque-d_2054.html) |
| Plate 279 g, mug 118 g, skillet 950 g, power drill 895 g, full spray bottle 1,022 g | below about 1.1 kg | measured, [YCB object set](https://arxiv.org/abs/1502.03143) |
| Two-handed box, ideal posture | 23 kg load constant before reductions | guideline, [CCOHS on the NIOSH equation](https://www.ccohs.ca/oshanswers/ergonomics/niosh/calculating_rwl.html) |

### Inferences
- Leg requirements scaled by body mass [computed: Nm/kg or W/kg × mass]:

| Robot mass | Peak hip / knee / ankle torque, daily life | Peak power | Fast walking torque | Mean power, continuous slopes |
|---|---|---|---|---|
| 35 kg | 84 / 52 / 66 Nm | 203 / 144 / 150 W | 42 / 30 / 52 Nm | 35 / 35 / 21 W |
| 70 kg | 168 / 105 / 133 Nm | 406 / 287 / 301 W | 84 / 60 / 105 Nm | 70 / 70 / 42 W |

  This assumes human proportions and gait. Bent-knee robot walking needs more knee torque than the human figure.
- Peak-to-mean power is about 5 for the hip in fast walking (1.2/0.25), 9 for the ankle in fast walking (3.0/0.35), 5 for the running knee (10.2/2.15) and 7 for the running ankle (13.8/2.0) [computed from chart readings]. Drives for legs should be sized on short peaks and RMS heat, not continuous peak torque.
- Static arm torque with the arm horizontal [computed: τ = g·(m_arm·L/2 + m_load·L); link masses are my assumptions]:

| Case | Shoulder | Elbow |
|---|---|---|
| 0.75 kg at 0.5 m, 2 kg arm | 9 Nm | 3 Nm |
| 2 kg at 0.6 m, 3 kg arm | 21 Nm | 8 Nm |
| 5 kg per arm at 0.6 m, 4 kg arm | 41 Nm | 17 Nm |
| 11.5 kg per arm at 0.45 m (half of 23 kg) | 60 Nm | 27 Nm |

- Arm tasks are gravity-dominated, so holding torque and its heat matter more than for legs. Gravity balancing or remote motors cut the need directly.

### Gaps
- No verified numbers found for finger joint speed, finger tapping rate, pinch force in named tasks (zips, keys, jars), or human force-control bandwidth. The Smaby pinch study and Jain and Kemp's measured door and drawer forces exist, but I could not open them.
- One search summary gave about 60 N for a spring-loaded door and under 5 N for a kitchen cabinet. I could not trace it to a source, so do not use it.
- I found no measured joint-level duty cycle for a full day of household work.

## 2. What does the drive do to contact and collisions?

### Takeaway
High gearing makes the rotor feel heavier by the ratio squared, and gear friction hides small contact forces. In highly geared arms the reflected rotor inertia more than doubles the mass felt at the hand. Software can lower the felt mass only modestly, and it cannot act before the first impact is over.

### Cited Findings

**Reflected inertia**
- MIT Cheetah: rotor 3.03e-4 kg m² through 5.8:1 gives 0.0102 kg m². HUBO model: rotor 3.33e-6 kg m² through 160:1 gives 0.0852 kg m². A 90 times smaller rotor ends up 8 times heavier at the output [CAD and model values] — [Wensing et al. 2017](https://dspace.mit.edu/handle/1721.1/119863)
- Cheetah keeps 90% of the impact mitigation it would have with ideal springs in the joints; HUBO keeps 52% [computed by the authors] — [Wensing et al. 2017](https://dspace.mit.edu/handle/1721.1/119863)
- Mass felt at the wrist, worst direction in one pose: human 2.76 kg, AthenaZero 3.4, Barrett WAM 4.3, Franka FR3 30.0, UR5e 33.3, KUKA iiwa14 52.5 kg. Links alone: FR3 7.7, UR5e 5.2, iiwa14 12.6 kg [computed by the authors, read from their figure] — [AthenaZero, Sept 2026](https://arxiv.org/abs/2609.19194)
- Pendulum test on real arms: AthenaZero 0.83 kg and 124 N peak; FR3 3.3 kg and 208 N peak [measured, five trials each] — [AthenaZero](https://arxiv.org/abs/2609.19194)
- Fitted joint inertia on one low-gear leg was 0.106 kg m², about four times the 0.025 expected from rotor and firmware compensation. N²J alone is not a safe estimate of what the joint feels like [measured] — [PACE, 2025](https://arxiv.org/abs/2509.06342)

**Impact and collision limits**
- Hard robot-to-head impacts last only 4 to 10 ms, too short for a motor to react, so collision detection does not lower head impact force. For the chest, detection at about 14 ms kept force under about 75 N and cleared it in under 100 ms [measured, DLR arm up to 2.7 m/s] — [Haddadin et al. 2008](https://elib.dlr.de/55653/1/haddadin_et_al_iros2008.pdf)
- ISO/TS 15066 body model, quasi-static force limit / stiffness / effective mass: hand 140 N, 75 N/mm, 0.6 kg; chest 140 N, 25 N/mm, 40 kg; upper arm 150 N, 30 N/mm, 3 kg; face 65 N, 75 N/mm, 4.4 kg [reproduced in a paper; I did not read the standard] — [arXiv 2311.13814](https://arxiv.org/abs/2311.13814)
- The same source gives the standard's default robot mass as half the moving mass plus payload — [arXiv 2311.13814](https://arxiv.org/abs/2311.13814)
- ISO 10218-2:2025 takes in this method: power and force limiting is now a requirement (5.14.6), the limit tables moved to Annex M, which stays informative, and measurement methods are in Annex N. ISO 10218-1:2025 adds a Class I robot: up to 10 kg, 50 N and 250 mm/s [secondary review, not the standard text] — [arXiv 2602.17822](https://arxiv.org/abs/2602.17822)
- DLR's authors argued that a 150 N limit is too conservative for blunt impacts, since a 50% elbow fracture risk corresponds to about 1,780 N [opinion with cited data] — [Haddadin et al. 2008](https://elib.dlr.de/55653/1/haddadin_et_al_iros2008.pdf)

**Friction hides force**
- A geared motor with 0.13 Nm of stiction, controlled by current, delivered only about 30%, 40% and 65% of commanded 0.05, 0.1 and 0.2 Nm [measured] — [arXiv 2603.16040](https://arxiv.org/abs/2603.16040)
- Torque needed to push the joint backwards: 0.4 Nm for a low-ratio hip drive — [Yu et al.](https://arxiv.org/abs/2004.00467); 0.33 Nm for a low-ratio wrist — [DexWrist](https://arxiv.org/abs/2507.01008); 1.99 Nm static for a cycloidal low-ratio drive — [Zhu et al.](https://arxiv.org/abs/2410.16591) [all measured]
- Friction identified on a Franka FR3: 1.14 Nm on joints 1 to 4 and 0.25 to 0.76 Nm on joints 5 to 7. On ALOHA's ViperX: 2.0 Nm at the shoulder and 1.15 Nm at the elbow [measured by system identification] — [MuJoCo Menagerie models](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a)

**Force-control limits**
- Force feedback cannot freely reduce felt mass. In the Hogan and Buerger analysis a force gain above one makes the robot non-passive, so contact can go unstable. Joint torque feedback in the DLR approach lowers motor inertia by about 4 to 6 times [secondary summary] — [AthenaZero](https://arxiv.org/abs/2609.19194)
- Minimum stable virtual mass depends on position-loop bandwidth, loop delay and how stiffly the human holds on [analysis and test] — [Dills et al.](https://par.nsf.gov/servlets/purl/10353046)
- For a sampled controller rendering a stiff wall, physical damping must exceed about K·T/2 (stiffness times sample time over two) plus the virtual damping — [Roberts, Moore and Colgate 2024](https://par.nsf.gov/servlets/purl/10533850)
- When the sensor sits on the far side of a flexible gearbox from the motor (non-collocated), unmodelled flexibility limits bandwidth — [Wensing et al. 2017](https://dspace.mit.edu/handle/1721.1/119863)

**Measured bandwidth**

| System | Bandwidth | Source |
|---|---|---|
| Cheetah motor current / foot force | 400 / 104 Hz | [Wensing](https://dspace.mit.edu/handle/1721.1/119863) |
| Low-ratio hip drive, torque | 62 Hz | [Yu et al.](https://arxiv.org/abs/2004.00467) |
| Cycloidal low-ratio drive, torque | 34 Hz | [Zhu et al.](https://arxiv.org/abs/2410.16591) |
| DexWrist, torque | 10.2 Hz | [DexWrist](https://arxiv.org/abs/2507.01008) |
| Blue arm, position | 7.5 Hz | [Blue](https://arxiv.org/abs/1904.03815) |
| Direct-drive hand, 80 mm step | at least 12 Hz, against about 2 Hz estimated for a geared Schunk gripper | [Bhatia et al. 2019](https://www.ri.cmu.edu/app/uploads/2019/06/0166_FI.pdf) |

### Inferences
- I computed the mean mass felt at the hand for four arms, using the same public models. [computed: 1/(uᵀJM⁻¹Jᵀu), averaged over 200 directions; median of about 1,900 random poses]

| Arm | With rotors | Links only | Factor |
|---|---|---|---|
| SO-101 (geared hobby servos) | 0.9 kg | 0.11 kg | 7.9 |
| ALOHA ViperX (geared servos) | 1.4 kg | 0.49 kg | 2.8 |
| Franka FR3 (strain wave) | 4.9 kg | 2.5 kg | 1.9 |
| YAM (low-ratio planetary) | 0.77 kg | 0.61 kg | 1.3 |

  A small, light arm with high gearing can still have less felt mass than a heavy cobot. Total arm mass matters as much as ratio. Rotor values are identified for ViperX and FR3 and manufacturer-supplied for YAM. I could not confirm how SO-101's value was obtained.
- The AthenaZero claim of "an order of magnitude" lower mass holds for worst-case and average calculations, but the direct impact test showed 4 times lower mass and only 1.7 times lower peak force. Use the measured pair when judging benefit.
- Smallest hand force that moves an FR3 joint through its own friction: 3.0 N median [computed from identified friction]. This matches Franka's own "about 2.5 N" guiding force [claim] — [FR3 datasheet](https://franka.de/hubfs/Datasheet%20Franka%20Research%203_R02212_2.6_EN_July%202026.pdf?hsLang=en). Without torque sensors, 2 to 4 N at the hand would be invisible on such an arm. A 2.0 Nm ViperX shoulder hides about 4 N at 0.5 m [computed: τ/L].
- Speed at which contact stays under the quasi-static limit [computed: v = F/√(μk), 1/μ = 1/m_human + 1/m_robot]:

| Felt robot mass | Chest | Hand | Face |
|---|---|---|---|
| 0.8 kg | 1.0 m/s | 0.87 | 0.29 |
| 3.3 kg | 0.51 | 0.72 | 0.17 |
| 11 kg | 0.30 | 0.68 | 0.13 |
| 20 kg | 0.24 | 0.67 | 0.12 |

  Lower inertia quadruples safe speed near the torso but barely helps for hands, because the hand itself is light. The face limit forces low speed for any drive. I recall the standard doubling limits for brief contact on most body regions except the head, but could not confirm this in an open source. These rows are illustrative, not a safety case.
- The standard's default mass rule counts moving mass, not rotor inertia, so it neither penalises high gearing nor rewards low gearing. Measured force tests would.
- With a force gain limit of one, felt mass can drop at most by half [computed: m/(1+K), K ≤ 1]. This fits the well-known "half the physical inertia" rule, but I could not open the original Colgate or Hogan text to confirm the wording.
- A 4 to 10 ms impact needs 35 to 90 Hz just to respond within it [computed: 0.35/rise time]. Cameras and 10 to 50 Hz policies cannot. Only low inertia, soft skin or low speed help in that window.

### Gaps
- No measured torque-loop bandwidth found for strain-wave joints with torque sensors (Franka, iiwa), so I cannot give a like-for-like comparison with low-ratio drives.
- ISO/TS 15066 pressure limits, the transient multipliers and the actual ISO 10218-2:2025 values were not verified from the standards.
- Haddadin's 2017 survey and his head-injury series against heavy robots could not be opened.

## 3. How well can each force-sensing option measure, and what does it cost?

### Takeaway
A joint torque sensor is roughly 5 to 25 times more accurate than motor current at low load. Motor current is still enough to transform learned policies, because they need to know that contact changed more than its exact value.

### Cited Findings

| Option | Accuracy | Price | Blind spot |
|---|---|---|---|
| Motor current, low-ratio drive | 0.164 Nm RMSE against 0.032 Nm for a torque sensor, 0 to 2 Nm [measured] — [arXiv 2510.10843](https://arxiv.org/abs/2510.10843) | none extra | stiction and direction changes |
| Motor current, geared drive tracking a 10 Nm sine | 1.20 Nm RMS against 0.15 Nm with a sensor in the loop [measured] — [arXiv 2603.16040](https://arxiv.org/abs/2603.16040) | none extra | same |
| Motor current, belt drive arm | worst-case friction band 2.6 Nm on a two-motor joint [measured] — [Blue](https://arxiv.org/abs/1904.03815) | none extra | same |
| Motor current, running leg | mean foot-force error 14 to 18% vertical, 24 to 28% horizontal [measured, open loop] — [Wensing](https://dspace.mit.edu/handle/1721.1/119863) | none extra | leg dynamics |
| Joint torque sensor in a strain-wave gear | 0.42 Nm static, 0.65 Nm closed loop; worth 2.65 N mean and 4.59 N worst case at the hand of a 7-joint cobot [measured, then computed by authors] — [Frontiers 2024](https://www.frontiersin.org/articles/10.3389/frobt.2024.1416360/full) | not found | gear ripple |
| Observer: current, motion and friction model | 1.96 Nm RMSE during contact against 18.3 Nm for plain inverse dynamics, which misread a contact its force sensor could not see [measured, ergoCub leg] — [arXiv 2402.18380](https://arxiv.org/abs/2402.18380) | software | model errors |
| Wrist sensor, ATI Mini45 | 1/16 N resolution in the 145 N range [claim] — [ATI](https://www.ati-ia.com/products/ft/ft_models.aspx?id=Mini45) | about $3,000 — [RDP paper](https://arxiv.org/abs/2503.02881) | contact on the arm |
| Fingertip sensor, MinebeaMitsumi | ±5% of full scale [claim] | $1,200 or more — [CoinFT, Table I](https://arxiv.org/abs/2503.19225) | fragile |
| Open fingertip sensor, CoinFT | 0.16 N RMSE, 100 Hz mechanical [measured] | under $11 in materials — [CoinFT](https://arxiv.org/abs/2503.19225) | small range, 14 N |
| Optical tactile, GelSight Mini / lab-made MCTac | rich contact image at about 25 frames a second | $549 / about $50 — [RDP paper](https://arxiv.org/abs/2503.02881) | slow frame rate |
| Magnetic skin, ReSkin | force and location | under $30 — [ReSkin](https://arxiv.org/abs/2111.00071) | readings drift with use and differ between units |

### Inferences
- A 0.16 Nm current error is about 0.3 N at 0.5 m, and 1.2 Nm is about 2.4 N [computed: τ/L]. That is fine for doors, wiping and detecting contact. It is poor for eggs, thin cups or feeling a connector seat.
- A cheap fingertip sensor sits after all the gears, so it bypasses drive friction. For a budget robot, geared arm plus $11 to $50 fingertip sensing is a credible alternative to torque sensing in every joint. No paper I read tests that pair head to head.

### Gaps
- Joint torque sensor prices and Franka's external-force accuracy under motion were not found.
- The low-load comparisons come from single test rigs, not from fleets of worn joints.

## 4. Does the drive change learned-policy success (2023 to 2026)?

### Takeaway
Yes for contact-rich tasks, but mostly through whether the robot can feel force and yield, not through the gearbox type itself. No study I found swaps only the drive. Cheap geared servos succeed on pick-and-place and even millimetre insertion with vision, while stiff position control fails badly at sustained contact.

### Cited Findings

**Hardware changed**
- Replacing a UR3e's stiff strain-wave wrist with a low-ratio wrist raised whiteboard-wiping success from 50% to 88% and was 4.9 times faster (21.2 to 4.3 s). On a torque-controlled Franka FR3 the same swap changed nothing in success (19/20 to 20/20) and was 1.4 times faster [measured, at least 15 trials] — [DexWrist](https://arxiv.org/abs/2507.01008)
- The same wrist raised cluttered-fridge success from 40% to 60% on an AgileX arm, but that arm already had backdrivable drives, so the gain is from geometry [measured] — [DexWrist](https://arxiv.org/abs/2507.01008)
- One policy checkpoint scored 20/20 on a position-controlled UR5 and 18/20 on a Franka in cup placing. The UR5 relied on soft fingers for compliance [measured] — [UMI](https://arxiv.org/abs/2402.10329)

**Same hardware, stiffness changed**
- Item flipping: adaptive stiffness 96%, uniformly soft 23%, stiff 14%. Vase wiping: adaptive 94%, uniformly soft 44%; the stiff policy broke its tool on the fourth run [measured] — [Adaptive Compliance Policy](https://arxiv.org/abs/2410.09309)
- Two-robot grasping on a humanoid: compliant 80%, always stiff 5%, trained without force 40% [measured, five trials per setting] — [CHIP](https://arxiv.org/abs/2512.14689)
- Imitation learning on a real FR3 with only controller gains changed, corner settings: soft and well damped 71%, soft and underdamped 50%, stiff and damped 8%, stiff and underdamped 5%. Reinforcement learning worked at any gain if tuned [measured] — [Tune to Learn, RSS 2026](https://arxiv.org/abs/2604.02523)

**Force added as an input**

| Study | Without force | With force | Force source |
|---|---|---|---|
| [TA-VLA](https://arxiv.org/abs/2509.07962): button, charger, USB | 5/20, 0/20, 0/20 | 18/20, 17/20, 17/20 | motor current on an ALOHA-type arm |
| [FILIC](https://arxiv.org/abs/2509.17053): plug, stop button, clamp, cap | 47, 43, 30, 27% | 80, 83, 77, 80% | force estimated from joint torque |
| [ManipForce](https://arxiv.org/abs/2509.19047): six tasks | 22% | 83% | wrist sensor |
| [FACTR](https://arxiv.org/abs/2502.17432): unseen objects | 21% | 61%, or 88% with its training schedule | Franka joint torque |
| [UME](https://arxiv.org/abs/2606.14218): box push, flip, GPU pick, fridge | 50, 0, 75, 90% | 90, 85, 95, 95% | robot joint torque |
| [ImplicitRDP](https://arxiv.org/abs/2512.10946): flip, switch, hole | 0, 8, 0 of 20 | 18, 18, 8 of 20 | force sensor |
| [ForceVLA](https://arxiv.org/abs/2505.22159): five tasks | 37% | 60.5% | external force |

- Adding force naively often does nothing: tactile input to a slow, open-loop policy scored 0.39 against 0.44 without it, and 0.95 once force closed a fast loop at 24 updates a second [measured] — [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881). Simply joining torque to vision gave 30%, the same as vision alone; gated fusion gave 82% [measured] — [arXiv 2604.01414](https://arxiv.org/abs/2604.01414)

**Cheap drives succeeding**
- ALOHA (geared servos, no force sensing): 96% battery insertion and 84% cup opening, but 20% threading a velcro tie [measured] — [ALOHA](https://arxiv.org/abs/2304.13705)
- ALOHA Unleashed: gear insertion 95%, 75% and 40% for one, two and three gears, from 4,005 demonstrations and camera input [measured] — [arXiv 2410.13126](https://arxiv.org/abs/2410.13126)
- SO-101: 37/40 picking a ball with 100 demonstrations; data and policy choice moved results from 0% to 93% on identical hardware [measured] — [arXiv 2610.37170](https://arxiv.org/abs/2610.37170)
- Backdrivable planetary arms, chosen for low joint friction, reached above 80% at close to human speed from 50 demonstrations [measured; no geared baseline] — [Flash ALOHA](https://arxiv.org/abs/2611.21919)

**Which actuator effects break simulation-to-real transfer**
- ANYmal: policies trained with an ideal actuator or a hand-tuned analytical model could not take one step without falling. A learned actuator model worked. Torque error 0.97 Nm against 5.74 Nm for the ideal model. The authors blame delays and limited bandwidth [measured] — [Hwangbo et al. 2019](https://arxiv.org/abs/1901.08652)
- Minitaur: without either the actuator model or the latency model, policies failed on the robot [measured] — [Tan et al. 2018](https://arxiv.org/abs/1804.10332)
- PACE (2025): five plain parameters (inertia, damping, friction, position offset, delay) matched the learned model on ANYmal at about 0.85 m/s, while the unmodelled version fell in about 3 s. Global delay came out at 7.5 ms [measured] — [PACE](https://arxiv.org/abs/2509.06342)
- Strain-wave arm throwing: default and heavily randomised simulation gave unstable behaviour, and only a history-based learned correction transferred well [measured] — [UAN](https://arxiv.org/abs/2502.10894)
- Servo friction models with load dependence cut simulation error by 1.5 to 2.9 times over the standard friction model [measured] — [Duclusaud et al.](https://arxiv.org/abs/2410.08650)
- OpenAI's hand: median 13 consecutive successes with full randomisation, 2 without the unmodelled-effects group (which includes motor backlash and delay), 2 without physics randomisation, 0 with none [measured, ten trials each] — [OpenAI 2018](https://arxiv.org/abs/1808.00177)
- Stiff, damped joint control gave the largest transfer error. Jitter failures fell from 21.8% at 100 Hz to 5.0% at 10 Hz policy rate [measured] — [Tune to Learn](https://arxiv.org/abs/2604.02523)

### Inferences
- Ranking of what breaks transfer, from these papers: (1) delay and limited actuator bandwidth, (2) load-dependent friction and stiction, (3) wrong effective inertia, (4) backlash. The first is well supported. The rest is my reading, because no single study removes them one at a time.
- The DexWrist UR3e result is the best evidence that the drive matters, but it changed kinematics, weight and command type along with the drive. The unchanged Franka score is just as important: strain-wave gears plus good torque sensing were already enough.
- For a budget robot, soft and well-damped gains plus motor-current input are the cheapest improvements. Both are software.
- Adding force input usually gained 20 to 85 points on contact-rich tasks. The one drive swap that raised success (UR3e) gained 38. So sensing force is at least as strong a lever as changing the drive, and usually cheaper. Most baselines were run by the authors of the new method with 10 to 20 trials, so treat the size as uncertain and the direction as solid.

### Gaps
- No controlled study with one policy, one task and one arm geometry, changing only the gearbox.
- No measured comparison of SO-101 or ViperX against Franka on the same contact-rich tasks.

## 5. When does position accuracy matter, and can cameras replace it?

### Takeaway
Cameras in the loop replace arm accuracy down to roughly a few millimetres, and to well under that when combined with compliance or force feedback. They do not replace it for blind, fast or stiff work.

### Cited Findings
- Repeatability: Franka FR3 ±0.1 mm [claim] — [datasheet](https://franka.de/hubfs/Datasheet%20Franka%20Research%203_R02212_2.6_EN_July%202026.pdf?hsLang=en); ViperX 1 mm repeatability and 5 to 8 mm accuracy [claim] — [Trossen](https://docs.trossenrobotics.com/interbotix_xsarms_docs/specifications/vx300s.html); Blue within 3.7 mm [measured] — [Blue](https://arxiv.org/abs/1904.03815)
- ViperX's error is larger than some of the tasks it learned: ALOHA tasks involve clearances of about 2.5 to 5 mm, yet vision-driven policies reached 84 to 96% on several [measured] — [ALOHA](https://arxiv.org/abs/2304.13705)
- Vision plus force on a KUKA iiwa with impedance control: 99.8% over 13,096 connector insertions, including connectors moved or rotated from their trained position [measured] — [Luo et al. 2021](https://arxiv.org/abs/2103.11512)
- HIL-SERL reports 100% on its assembly tasks after 1 to 2.5 hours of real training, with cameras plus a 1,000 Hz impedance controller [measured] — [HIL-SERL](https://arxiv.org/abs/2410.21845)
- Opening unseen cabinets and drawers with a low-cost mobile robot: 61% success, and 59% of failures came from perception, not from controlling the hand [measured] — [Gupta et al.](https://arxiv.org/abs/2402.17767)
- Occlusion defeats cameras: pushing a box against hidden objects scored 90% with torque and 50% without [measured] — [UME](https://arxiv.org/abs/2606.14218)

### Inferences
- One degree of joint play is 10.5 mm at 0.6 m; 0.1 mm needs about 0.01 degree [computed: θ·L]. Cheap gearboxes cannot be made accurate by better encoders on the motor side.
- Accuracy and stiffness trade against each other in contact. A 5 mm error gives 2.5 N at 500 N/m, 15 N at 3,000 N/m and 50 N at 10,000 N/m [computed: k·x]. An inaccurate arm must be soft; an accurate arm may be stiff.
- Accuracy still matters when: the target is hidden, motion is replayed without feedback, the approach is faster than the camera loop, several robots share coordinates, or the tool must hold a path under load.

### Gaps
- I did not verify the ±0.02 mm figure often quoted for industrial arms; the vendor pages did not load. No study found gives a success curve against repeatability with vision held constant.

## 6. When are stiff, non-backdrivable, accurate drives better?

### Takeaway
Stiff drives win for long static holding, heavy loads, path accuracy under load, and blind repeat motion. Even manipulation needs stiffness at times, so the best target is adjustable stiffness, not maximum softness.

### Cited Findings
- AthenaZero's low-gear arm cannot hold more than 2 kg at full reach for long without overheating (safety cut-off 80 °C), and its authors say low stiffness makes conventional path tracking difficult [authors' statement] — [AthenaZero](https://arxiv.org/abs/2609.19194)
- A humanoid that was too compliant could not lift a heavy box. Opening a door and a marker pen worked best in stiff mode [demonstrated] — [CHIP](https://arxiv.org/abs/2512.14689)
- Uniform softness failed 56% of wiping runs because friction dragged the hand off target [measured] — [Adaptive Compliance Policy](https://arxiv.org/abs/2410.09309)
- Stiff gains gave the most predictable joints: identified simulation error was over ten times lower than at soft settings, even though policies on top transferred worse [measured] — [Tune to Learn](https://arxiv.org/abs/2604.02523)
- Low gearing needs larger, heavier motors for the same torque, and heat grows with holding torque — [Blue](https://arxiv.org/abs/1904.03815), [Wensing](https://dspace.mit.edu/handle/1721.1/119863)
- Stiff position-controlled arms can do contact work with soft fingers — [UMI](https://arxiv.org/abs/2402.10329)

### Inferences
- Holding is where low gearing costs most: motor heat scales with torque squared, so halving the ratio quadruples holding heat for the same motor [computed: P = (τ/(N·Kt))²·R]. A brake, spring balance or self-locking screw removes that cost.
- A gripper that must clamp for minutes favours a self-locking screw or worm. A gripper that must react favours low gearing. One drive cannot do both without a brake or clutch.
- Drilling, deburring, press-fitting and screwing at M6 or above (over 10 Nm) push back hard. A dedicated tool or stiff joint is better than a transparent arm.

### Gaps
- No measured machining comparison between compliant and stiff arms was found.

## 7. Requirements table by task class

### Takeaway
No single drive meets every row. Low-ratio planetary drives fit legs and contact, torque-sensed strain-wave gears fit accurate contact work, high-ratio gears or screws fit heavy holding, and cheap geared servos fit light vision-guided work.

### Cited Findings
Joint torques are static or human-derived figures from section 1. Where I add a margin it is marked [estimate]. The bandwidth column is the closed-loop need, not a motor specification. Source letters are listed below the table.

| Task class | Torque | Speed | Bandwidth | Accuracy at hand | Contact quality needed | Drives that can meet it | Sources |
|---|---|---|---|---|---|---|---|
| Light tabletop picking, up to 0.75 kg | shoulder 9, elbow 3 Nm static; about double for margin [estimate] | 3 rad/s arm | 2 to 5 Hz position [estimate, above 2.3 Hz biceps] | 5 to 10 mm with cameras | low: detect contact | geared hobby servos; low-ratio planetary | A, B, C |
| Household work at 2 kg: dishes, doors, drawers | shoulder 21 Nm static, 40 Nm peak [estimate]; elbow 8 to 15; wrist 3 Nm | 3 rad/s arm, 5.6 to 8.5 rad/s wrist | 10 to 20 Hz force | 2 to 5 mm with cameras [estimate] | medium: sense 2 to 3 N, yield at 22 to 67 N | low-ratio planetary; strain wave with torque sensors; geared servos with current input and soft gains for lighter items | A, D, E, F |
| Wiping, plugging, assembly | force 5 to 20 N for plugs; wrist 3 Nm | low, under 0.25 m/s [estimate] | at least 24 updates a second; 10 Hz or more force loop | 1 to 3 mm plus compliance; under 1 mm if blind [estimate] | high: 0.3 to 1 N, stiffness adjustable 500 to 3,000 N/m | strain wave with torque sensors (best proven); low-ratio drives; stiff arm with wrist sensor, but slower | D, F, G, H, I |
| Fragile or hidden contact | finger 1 to 10 N [estimate] | up to 8.5 rad/s wrist | under 70 ms total latency | set by touch, not by arm | very high: about 0.2 N at fingertip [estimate] | direct-drive or low-ratio fingers, or any arm with fingertip sensors | J, K, L |
| Power grasp and long clamping | 27 N per finger; 70 to 140 N parallel grip | low | 2 Hz is enough | 5 mm | low | screw, worm or high-ratio gears; low ratio only with a brake | L, M, N |
| Box lifting, 10 to 23 kg, two arms | shoulder 41 to 60, elbow 17 to 27 Nm static; hip 1.65 to 1.85 Nm/kg | 1 to 2 rad/s [estimate] | 5 Hz [estimate] | 10 mm | medium: must be stiff enough to lift | strain wave, cycloidal or roller screw; low ratio only for short lifts | A, O, P |
| Walking and stairs | hip 1.2, knee 1.35, ankle 1.5 Nm/kg; 2.4 / 1.5 / 1.9 to cover slopes, lifting and trip recovery | 8.7 / 9.6 / 5.2 rad/s | tens of Hz force; delay known to within ms | about 10 mm foot placement [estimate] | high at impact | low-ratio planetary; spring-coupled drives; higher ratios with a good actuator model | A, Q, R, S |
| Running, jumping | knee 2.6, ankle 3.1 Nm/kg; up to 13.8 W/kg | above walking | about 100 Hz foot force shown in an 85 ms stance | low | very high at impact | low-ratio drives; springs at the ankle | A, Q |
| Throwing, catching, striking | task-specific | highest; ball release speeds of 21 m/s (baseball) and 31 m/s (tennis ball) shown by a low-gear arm | high torque bandwidth | timing matters more than position | very high: 1 to 4 kg felt mass | direct or low-ratio drives with motors near the body | O |
| Blind precision, drilling, press-fit | M6 bolt 12 Nm, M8 29 Nm | low | 5 to 20 Hz position [estimate] | 0.02 to 0.1 mm [estimate] | low, or by separate tool | strain wave, cycloidal, ball screw; stiff and non-backdrivable is an advantage | T, U |

Sources: A [Grimmer 2020](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00013/pdf) and section 1 calculations; B [ALOHA](https://arxiv.org/abs/2304.13705); C [SO-101 study](https://arxiv.org/abs/2610.37170); D [DexWrist](https://arxiv.org/abs/2507.01008); E [US Access Board](https://www.access-board.gov/ada/guides/chapter-4-entrances-doors-and-gates/) and [ANYexo](https://www.research-collection.ethz.ch/server/api/core/bitstreams/13902de2-d07b-4b2a-8acc-a0d473b1ddd4/content); F [TA-VLA](https://arxiv.org/abs/2509.07962); G [Adaptive Compliance Policy](https://arxiv.org/abs/2410.09309); H [Luo 2021](https://arxiv.org/abs/2103.11512); I [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881); J [Matos 2025](https://www.cambridge.org/core/product/B87750B14E5D66920D34193E81ABD23F/core-reader); K [CoinFT](https://arxiv.org/abs/2503.19225); L [LEAP](https://arxiv.org/abs/2309.06440) and [direct-drive hand](https://www.ri.cmu.edu/app/uploads/2019/06/0166_FI.pdf); M [Franka hand datasheet, 70 N continuous and 140 N peak](https://www.generationrobots.com/media/panda-franka-emika-datasheet.pdf); N [Schunk comparison](https://www.ri.cmu.edu/app/uploads/2019/06/0166_FI.pdf); O [AthenaZero](https://arxiv.org/abs/2609.19194); P [CHIP](https://arxiv.org/abs/2512.14689); Q [Wensing 2017](https://dspace.mit.edu/handle/1721.1/119863); R [Hwangbo 2019](https://arxiv.org/abs/1901.08652); S [PACE](https://arxiv.org/abs/2509.06342); T [bolt torques](https://www.engineeringtoolbox.com/metric-bolts-maximum-torque-d_2054.html); U [FR3 datasheet](https://franka.de/hubfs/Datasheet%20Franka%20Research%203_R02212_2.6_EN_July%202026.pdf?hsLang=en)

### Inferences
- For a low-cost humanoid of about 35 kg, a sensible split is low-ratio drives in hips, knees and wrists; higher gearing or a brake at the shoulder and in the gripper; and cheap fingertip sensing. This is my synthesis, not a tested design.
- The "drives that can meet it" column is a match of demand to measured drive behaviour. It does not mean a specific product was tested on that row.

### Gaps
- Rows marked [estimate] need a source or a test before being used as firm requirements. The weakest are finger force, hand speed in ordinary tasks, and accuracy for blind work.
- Energy per task was not found for household manipulation, so the table has no energy column. For legs, use the mean power figures in section 1.
