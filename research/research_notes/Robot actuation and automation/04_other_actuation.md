# Moving a robot joint without a rotary motor and rotary gearbox

Research date: 31 December 2026.

**How to read the labels.** Every number carries one of these:

- **[Ind]** measured by a party that does not sell the thing.
- **[Dev]** measured in a lab, but by the people who built it.
- **[Maker]** a maker's catalogue or marketing claim.
- **[Computed]** worked out here; the formula is shown.
- **[Estimate]** analyst, trade press or secondary source; not checked against an original.
- **[Sim]** simulation only.

**Limits of this research.** The web-search allowance shared by all the researchers ran out part-way through. After that I could only open documents already found or whose address I knew. Several publishers refused automated reading (DTIC, PNAS, PubMed, PMC, Festo, the University of Wollongong). So the classic reviews by Madden and by Hunter, Hollerbach and Ballantyne, the Vanderborght variable-impedance review and Zinn's work were **not** read directly. Where a later review quotes them, I say so. The "Gaps" part under each heading lists what is missing.

**A caution on one source.** Humanoid.guide is used for many price and count figures. It is a secondary site that mixes catalogue data, press reports and its own sums, and two of its pages disagree with each other. Treat it as a lead, not as proof.

## Which alternatives deserve attention, which are niche, which are lab-only?

### Takeaway
Four things deserve real engineering attention: **springs that carry the arm's own weight**, **screw-driven linear actuators for hinge joints of limited range (knee, ankle, elbow)**, **tendons that move motors off the hand and wrist**, and **brakes or clutches that hold a load for almost no power**. Hydraulics, pneumatics, direct-drive linear motors, shape-memory wire and piezo motors are each right for a narrow job. Every "artificial muscle" is still a laboratory device as a joint drive in 2026. HASEL is the closest to leaving the lab.

### Cited Findings
The evidence is in the sections below. The numbers that drive the ranking:

- **Springs.** A spring and shaped pulley cut the worst static motor torque on a real two-joint arm from 63.1 to 12.7 mN·m on joint 1 and from 26.3 to 12.4 mN·m on joint 2 [Dev] — [Endo et al., Tokyo Tech](https://t2r2.star.titech.ac.jp/rrws/file/CTT100605181/ATD100000413/)
- **Screws.** Small inverted roller screws carry 35.6 kN dynamic rating at 18 mm, but the maker's own practical efficiency is 69 % forward and 55 % backward at 2.4 mm lead, not the "above 80 %" in the marketing text [Maker] — [Ewellix roller screw catalogue, p. 8 and p. 88](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf)
- **Tendons.** A tendon hand ran more than 400,000 full open-close cycles without a cable failure [Dev] — [Aero Hand Open preprint](https://arxiv.org/pdf/2608.28578). 1X claims over 2 million cycles for its wrist [Maker, reported second-hand] — [Embodied](https://embodiedglobal.com/en/article/1x-neo-new-25dof-tendon-driven-hands-ip68-force-transparency-2026)
- **Holding.** An electrostatic-muscle leg used 9.4 mW to hold a posture where a direct-drive motor leg of similar mass used 17 W [Dev] — [Buchner et al., Nature Communications 2024](https://www.nature.com/articles/s41467-024-51568-3)

### Inferences
Ranking (my judgement, resting on the evidence below):

| Verdict | Technology | Why |
|---|---|---|
| **Use now** | Gravity balancing by spring | Largest gain per euro. Removes 50–90 % of static torque, so 75–99 % of the holding heat (heat goes with torque squared). |
| **Use now** | Holding brake or low-power clutch | Turns static holding from watts into milliwatts. Adds safety when power is lost. |
| **Use now** | Tendons for hands and wrists | Moves mass off the end of the arm. Life now shown in the 10^5–10^6 cycle range. Friction and creep need designing for. |
| **Use where the joint range is about 130° or less** | Ball screw or roller screw plus linkage | Very high force in a slim limb. Start with ball screws. Go to roller screws only if the load or life sum demands it. |
| **Niche, strong** | Pneumatic cylinders, vacuum, soft grippers | Best for on/off gripping. Poor for controlled joints. |
| **Niche, strong** | Hydraulics | Best force and power per kg at the joint. Wins above roughly the size of a person or in heavy machinery. Loses on idle losses, valves and leaks. |
| **Niche** | Series elastic actuators | Buy force sensing and shock survival. They do not save much energy. |
| **Niche** | Direct-drive linear motors | Gantries and fast short strokes, not limbs. |
| **Niche** | Shape-memory wire, piezo and ultrasonic motors | Latches, valves, tiny or MRI-safe joints. |
| **Lab-only as a joint drive** | HASEL, dielectric elastomer, coiled polymer, IPMC, shape-memory polymer, McKibben for precise arms | Kilovolts, or about 1 % efficiency, or poor life, or poor control. |

### Gaps
- No source gave one consistent, independent test of all these technologies on the same joint. The ranking compares numbers measured in different ways.

## Linear actuators: ball, roller and lead screws, linear motors, linkages

### Takeaway
A roller screw buys load and life, not efficiency. At the fine leads humanoids like, real efficiency is about 60–80 %, and a fine-lead inverted roller screw back-drives poorly or not at all. Published prices for this class of part span almost forty-fold, from about $70 to about $2,700. The price should be treated as unsettled.

### Cited Findings

**Load rating and mass**
- Standard planetary roller screw, 15 mm shaft, 5 mm lead: 26 kN dynamic (Ca), 43.6 kN static (C0a), 0.2 kg cylindrical nut, 1.4 kg per metre of shaft [Maker] — [Ewellix catalogue](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf)
- Inverted roller screw, 18 mm, 2.4 mm lead: 35.6 kN dynamic, 69.9 kN static [Maker] — [same catalogue, p. 88](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf)
- Roller screws have about three times the dynamic load rating of a typical ball screw [Maker: the author worked for SKF, 1997] — [Machine Design](https://www.machinedesign.com/archive/mechanical-drives-combine-efficiency-and-reliability)
- Tesla Optimus linear actuators: 500 N, 3,900 N and 8,000 N classes, 14 per robot, from Tesla's AI Day 2022 as reported second-hand [Estimate] — [Humanoid.guide](https://humanoid.guide/linear-vs-rotary-actuators-humanoid-joints/)
- Specific force of 3,500–5,000 N/kg for roller-screw actuators against 5,000–10,000 N/kg for hydraulics [Maker: an actuator vendor's article, no source given] — [Firgelli](https://www.firgelli.com/pages/humanoid-robot-actuators)

**Efficiency and back-driving**
- Catalogue headline: "usually greater than 80 %" [Maker] — [Ewellix catalogue, p. 8](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf)
- The same catalogue's *practical* efficiency for inverted screws [Maker], forward / backward — [p. 88](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf):

| Inverted screw | 2.4 mm lead | 5 mm lead | 6 mm lead |
|---|---|---|---|
| 18 mm | 69 % / 55 % | 80 % / 75 % | 82 % / 78 % |
| 30 mm | 58 % / 28 % | 73 % / 63 % | 76 % / 68 % |
| 48 mm | 47 % / 0 % (self-locking) | 64 % / 44 % | 68 % / 53 % |

- The maker's *theoretical* figures for standard (not inverted) planetary screws are higher: 89 % / 88 % at 15×5 mm and 84 % / 80 % at 15×2 mm. Ewellix says practice is about 5 points lower, and that starting friction can be up to twice running friction [Maker] — [same catalogue, p. 24–25](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf)
- Misalignment "significantly" raises friction and the force needed to back-drive [Maker] — [same catalogue, p. 25](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf)
- University test of a planetary roller screw (19.5 mm, 0.4 mm pitch, 5 starts) under 30 kN needed about 15.5 N·m of drive torque when healthy, 20.2 N·m when worn, and 35.4 N·m at failure [Ind] — [Sensors 2024, 24(14) 4460](https://www.mdpi.com/1424-8220/24/14/4460). That works out at about **62 % efficiency new, 47 % worn** [Computed: η = F·L/(2πT), with lead L = 5 × 0.4 = 2 mm. The paper states neither the lead nor this efficiency, and the torque was read at the servo motor, so bearings and guides may be included.]
- Ball screws: about 90 % forward and about 80 % backward in maker catalogues; sliding lead screws 30–80 % [Maker, collected by a secondary source] — [Humanoid.guide on ball screws](https://humanoid.guide/ball-screws-humanoid-robots/)
- PAL's Kangaroo biped used η = 0.95 for its leg ball screws, a figure from the screw's supplier [Maker] — [arXiv 2312.04161](https://arxiv.org/pdf/2312.04161)
- **Disagreement:** one site gives roller-screw efficiency as 80–85 % on one page and 75–80 % on another, both citing Tolomatic — [page 1](https://humanoid.guide/ball-screws-humanoid-robots/), [page 2](https://humanoid.guide/linear-vs-rotary-actuators-humanoid-joints/). Wikipedia says 75–90 % — [Wikipedia](https://en.wikipedia.org/wiki/Roller_screw). The Ewellix practical table reaches below all of these.

**Life**
- Life follows an inverse-cube law: half the load gives eight times the life [standard rating method] — [Humanoid.guide, after ISO 3408-5](https://humanoid.guide/planetary-roller-screws-humanoid-robots/)
- An SKF author claims 25–30 times the fatigue life of a comparable ball screw [Maker] — [Machine Design](https://www.machinedesign.com/archive/mechanical-drives-combine-efficiency-and-reliability). Tolomatic claims up to 10 times [Maker] — [Humanoid.guide](https://humanoid.guide/ball-screws-humanoid-robots/). **These disagree by a factor of about three.**
- Rated life of an 18×2.4 mm inverted screw at a constant 8 kN: about 88 million turns, or 211 km of travel [Computed: (35.6/8)³ × 10⁶ turns × 2.4 mm]. Real life is shorter if the screw is misaligned, dirty or dry.

**Shock**
- The catalogue says roller screws take heavy shock without damage to the raceways [Maker] — [Ewellix catalogue](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf). An SKF engineer wrote that a shock load can destroy a screw system instantly, and advised adding damping [Maker] — [Machine Design](https://www.machinedesign.com/archive/mechanical-drives-combine-efficiency-and-reliability). **These disagree.** I found no independent drop test on a humanoid-size roller screw.

**Price**

| Part | Price | Type | Source |
|---|---|---|---|
| Roller screw, "Optimus class" | $1,350–2,700 each | [Estimate] attributed to Morgan Stanley | [GrabaRobot, 2026](https://www.grabarobot.com/blog/humanoid-robot-bill-of-materials-cost-2026/) |
| Chinese inverted, 20 mm, volume | ¥800–1,500 (about $110–210) | [Estimate] one trade site | [Humanoid.guide](https://humanoid.guide/planetary-roller-screws-humanoid-robots/) |
| Wuzhou Xinchun, 2025 average | about ¥1,360 (about $190), down 39 % in a year, about 87,000 shipped | [Estimate] one trade site | [Humanoid.guide](https://humanoid.guide/planetary-roller-screws-humanoid-robots/) |
| Shuanglin humanoid screw | ¥499 (about $70) | [Maker] via China Daily, 27 Jan 2026; volume not proven | [Humanoid.guide](https://humanoid.guide/planetary-roller-screws-humanoid-robots/) |
| European 25 mm, top precision | ¥8,000–15,000 (about $1,100–2,100) | [Estimate] one trade site | [Humanoid.guide](https://humanoid.guide/planetary-roller-screws-humanoid-robots/) |
| Ball screw for a humanoid | ¥200–600 (about $30–85) | [Estimate] 36Kr | [Humanoid.guide](https://humanoid.guide/linear-vs-rotary-actuators-humanoid-joints/) |
| Sliding lead screw | about ¥100 (about $14) | [Estimate] | [Humanoid.guide](https://humanoid.guide/ball-screws-humanoid-robots/) |

  Dollar figures use ¥7.1 per dollar. Sizes and precision grades differ between rows, so they are not like for like.
- The screw is about 64 % of the cost of a linear actuator, the force sensor 16 % and the motor 7 % [Estimate] — [Humanoid.guide, citing HONPINE](https://humanoid.guide/linear-vs-rotary-actuators-humanoid-joints/)

**Who makes them**
- GSA, Rollvis and Ewellix (now Schaeffler) in Europe; Wuzhou Xinchun, Shuanglin and Xinjian in China — [Humanoid.guide](https://humanoid.guide/planetary-roller-screws-humanoid-robots/). Beite announced a ¥1.85 billion roller-screw factory — [Humanoid.guide](https://humanoid.guide/linear-vs-rotary-actuators-humanoid-joints/)
- Chinese makers' yield is about 60 % against more than 85 % for the Swiss and European leaders [Estimate] — [X.PIN, 2026](https://www.thexpin.com/p/china-humanoid-robot-supply-chain)

**How they are made and why they cost so much**
- One machine builder's chain for the shaft: turn, deep-drill, harden to 60 HRC, grind the outside in two steps, then grind the thread. Tolerances are single-digit micrometres and finish is Ra 0.4 [Maker] — [EMAG](https://www.emag.com/industries-solutions/workpieces/planetary-roller-screws/)
- The inverted nut is harder: a thread inside a bore of about 20 mm, about 150 mm long, at 60 HRC, with pitch error under 2 µm between turns [Maker: EMAG sells the machines] — [Humanoid.guide](https://humanoid.guide/planetary-roller-screws-humanoid-robots/)
- Low yield is blamed on steel purity, thread grinding, heat-treatment consistency and inspection equipment [Estimate] — [X.PIN](https://www.thexpin.com/p/china-humanoid-robot-supply-chain)
- Threads can also be rolled, which is cheaper but gives lower capacity — [Wikipedia](https://en.wikipedia.org/wiki/Roller_screw)

**Direct-drive linear motors**
- LinMot tubular motors: P01-48, 1,020 N peak and 340 N continuous; P10-70, 2,720 N peak and 890 N continuous [Maker] — [LinMot](https://linmot.com/products/linear-motors/)

**Linkages driven by screws**
- Kangaroo drives its legs with ball screws through closed linkages, so the motors sit high. Total leg mass is about 12.5 kg, against about 18 kg for the same company's rotary-geared TALOS [Dev] — [arXiv 2312.04161](https://arxiv.org/pdf/2312.04161)
- HyQReal's knee uses a cylinder and four-bar linkage to reach 133° of travel and 240 N·m peak [Dev] — [Semini et al. 2019](https://iit-dlslab.github.io/papers/semini19irim.pdf). With a plain cylinder and lever, HyQ's joints covered 2.1 rad (120°) [Dev] — [Semini thesis 2010, Table 6.2](https://iit-dlslab.github.io/papers/Semini2010PhD_HyQ_Robot.pdf)

### Inferences
- **Fine lead is a trap for force control.** At 2.4 mm lead only about half of an outside push reaches the motor (55 % back-efficiency), and starting friction can be twice as high. A robot that must feel contact through motor current should use 5 mm lead or more, or add a force sensor. The force sensor is already the second-largest cost in the linear actuator.
- **Roller screws are often over-specified.** At 8,000 N the static load is only about 18 % of the rating of a 15×5 mm roller screw [Computed: 8/43.6]. The case for a roller screw is life at high load, not strength.
- 8,000 N acting on a 50 mm lever gives 400 N·m at the joint [Computed]. With a 5 mm lead and 80 % efficiency the motor needs about 8 N·m; with a 2.4 mm lead and 69 % it needs about 4.4 N·m [Computed: T = F·L/(2πη)].
- **Screw cost per humanoid** [Computed: 14 × price]: $18,900–37,800 at the bank estimate; about $980 at ¥499. The business case for screw-driven humanoids depends almost entirely on which price is true.
- Direct-drive linear motors do not suit limbs. Matching one 8,000 N peak would take three P10-70 motors, each continuous force is only a third of peak, and they heat up whenever they hold still. They remain right for gantries and fast short strokes, where nothing wears and there is no backlash.

### Gaps
- No independent back-driving test of an inverted roller screw at humanoid size.
- I could not verify "hard turning" or "whirling" as a cheaper route to grinding, or any grinding time per part. EMAG's page gives no cycle times.
- The mass of Tesla's 8,000 N actuator (often quoted as 2.2 kg) could not be confirmed.
- LinMot motor mass, and so force per kg, was not on the page I could open.
- Roller-screw prices mostly reach us through one secondary site. The original Chinese reports were not opened.

## Hydraulics

### Takeaway
Hydraulics still wins on force and power at the joint: about 580 W/kg against 53 W/kg in one like-for-like comparison from 2010. It loses on everything around the joint: constant leakage through valves, expensive valves, pumps, hoses and mess. Boston Dynamics never published a single official reason for going electric. The evidence points to selling a product, plus electric motors having caught up.

### Cited Findings

**Force and power**
- Typical working stress is 20–70 MPa for hydraulics against 0.5–0.9 MPa for pneumatics — [Semini thesis, after Huber et al. 1997](https://iit-dlslab.github.io/papers/Semini2010PhD_HyQ_Robot.pdf)
- Hydraulic joint against motor plus harmonic drive, both chosen for the HyQ robot — [Semini thesis, Table 6.2](https://iit-dlslab.github.io/papers/Semini2010PhD_HyQ_Robot.pdf):

| | Electric | Hydraulic |
|---|---|---|
| Mass | 1.53 kg | 2.28 kg (with valve, hoses, oil) |
| Peak torque | 152 N·m | 145 N·m |
| Continuous / mean torque | 41 N·m | 123 N·m |
| Top speed | 4.3 rad/s | 24.4 rad/s |
| Power | 81 W | 1,320 W |
| Power per kg | 53 W/kg | 580 W/kg |
| Price, 2009, five units | €2,680 | €940 |

  Caveats: the electric figures come from data sheets [Maker]; the hydraulic power is estimated from measured speed and pressure [Dev]. The pump, power source and drive electronics are left out, which flatters hydraulics. Electric joints have improved a great deal since 2010.
- Moog integrated actuators, fully dressed with valve, sensors and electronics: ISA v2, 920 g and 4,000 N; ISA v5, 1,600 g and 7,500 N, at 20.7 MPa [Maker, joint paper with IIT] — [Frontiers in Robotics and AI 2018](https://www.frontiersin.org/articles/10.3389/frobt.2018.00051/full). That is 4,350 and 4,690 N/kg [Computed: force/mass].
- Torque control bandwidth of 50–100 Hz for small signals, compared with 30–60 Hz for the state of the art they cite [Dev] — [same paper](https://www.frontiersin.org/articles/10.3389/frobt.2018.00051/full)
- HyQReal: 130 kg with pumps and battery on board, 12 joints, up to 270 N·m [Dev] — [Semini et al. 2019](https://iit-dlslab.github.io/papers/semini19irim.pdf)

**Losses**
- Valve leakage at the null position is 0.5 L/min on the fast valve and 0.17 L/min on the low-leak valve. The paper puts the saving at up to 112 W per actuator standing still [Dev] — [Frontiers 2018](https://www.frontiersin.org/articles/10.3389/frobt.2018.00051/full). That means about 173 W and 59 W lost per joint while holding still [Computed: flow × pressure].
- BigDog's 16 valves could leak up to 5.6 L/min out of roughly 25.5–28.7 L/min of pump flow — [Semini thesis](https://iit-dlslab.github.io/papers/Semini2010PhD_HyQ_Robot.pdf). That is about 20 % of the pump's output lost before any motion [Computed].
- Whole-system efficiency: "seldom over 60 %" — [Semini thesis, Table 2.2](https://iit-dlslab.github.io/papers/Semini2010PhD_HyQ_Robot.pdf). Schaeffler, which sells the electric rival, says 44 % of input power reaches the load, against more than 80 % for electromechanical [Maker] — [Schaeffler](https://schaeffler-tomorrow.com/en/article/goodbye-hydraulics)

**Cost**
- One Moog series 30 servo valve cost more than €2,000 around 2010, and the lighter E024 about 1.2 times as much — [Semini thesis](https://iit-dlslab.github.io/papers/Semini2010PhD_HyQ_Robot.pdf)

**Why Boston Dynamics switched in 2024**
- No official reason was given at the retirement [read in a search summary only] — [The Register](https://www.theregister.com/2024/04/17/boston_dynamics_atlas_is_dead/)
- CEO Robert Playter said the company learned with Spot that it could build light electric motors with the same responsiveness and strength, and that the electric Atlas is *stronger* than the hydraulic one [Maker]. He did not mention leaks — [IEEE Spectrum interview](https://spectrum.ieee.org/atlas-humanoid-robot-ceo-interview)
- IEEE Spectrum's own view was that hydraulic robots are not product friendly, partly because they leave fluid on the floor [opinion] — [IEEE Spectrum](https://spectrum.ieee.org/boston-dynamics-atlas-retires)
- Freedom from hoses also allowed a larger range of motion [read in a search summary only] — [IEEE Spectrum](https://spectrum.ieee.org/amp/atlas-humanoid-robot-2667787639)
- The product Atlas: 90 kg, 56 joints, 50 kg instant and 30 kg sustained payload, about 4 hours on a battery, early adopters only [Maker] — [Boston Dynamics](https://bostondynamics.com/products/atlas/)
- Wikipedia says the electric Atlas uses planetary roller screws. I could not confirm this from the company — [Wikipedia](https://en.wikipedia.org/wiki/Atlas_(robot))

**Who still uses fluid**
- Sanctuary AI: miniature valves for its hands, "over 2 billion cycles" without leaking [Maker] — [Mike Kalil](https://mikekalil.com/blog/sanctuary-clone-hydraulics/)
- Clone Robotics: 910 muscle fibres on 164 joint axes in its torso. The demo shown was pneumatic, with bought-in valves [secondary] — [Mike Kalil](https://mikekalil.com/blog/sanctuary-clone-hydraulics/). Clone's own site lists an "Alpha edition" android and a hand to pre-order, with no force, pressure or life figures — [Clone](https://clonerobotics.com/)

### Inferences
- **The idle loss kills hydraulics for walking robots.** Twelve joints at 59 W each lose about 700 W with the best Moog valve near null, before doing any work [Computed: 12 × 59 W]. A battery robot cannot afford that; an excavator can.
- The Moog integrated actuators reach about 4,700 N/kg. The vendor figure for roller-screw actuators is 3,500–5,000 N/kg. If both hold, the old force advantage has gone at humanoid size. What is left is speed at high force, and tolerance of shock.
- "Leaks forced the switch" is a popular story, not a documented one.

### Gaps
- No measured battery-to-joint efficiency for the hydraulic Atlas or HyQReal.
- No independent data for Clone or Sanctuary.
- The Moog actuators' price was not published.

## Pneumatics

### Takeaway
Compressed air wastes 85–90 % of the electricity, yet a small cylinder costs under $10 of electricity per million strokes. That is why factories keep it for clamps, pushers and grippers. As a controlled robot joint it is poor: soft, delayed and tied to a compressor.

### Cited Findings
- Compressed-air systems: typical overall efficiency "around 10 %" — [Compressed Air Challenge / US DOE fact sheets, hosted by the Swiss energy office](https://pubdb.bfe.admin.ch/en/publication/download/5180). DOE's tip sheet says it can be as low as 10–15 % [read in a search summary only] — [DOE tip sheet](https://www.energy.gov/sites/prod/files/2014/05/f16/compressed_air1.pdf)
- Leaks: poorly maintained systems lose 20–30 % of capacity — [same fact sheets](https://pubdb.bfe.admin.ch/en/publication/download/5180)
- A typical screw compressor needs about 22 brake horsepower per 100 cubic feet per minute at 100 psig — [same fact sheets](https://pubdb.bfe.admin.ch/en/publication/download/5180). That is about 0.107 kWh per cubic metre of free air [Computed: 22 × 0.7457 / 0.9 motor efficiency / 2.83 m³/min / 60]
- McKibben muscles: about 6 kN, stroke typically 25 %, power density near 10 kW/kg and up to 22 kW/kg in the best report. Fluid-to-mechanical efficiency is close to 30 % [review of others' tests] — [Zhang et al., "Robotic Artificial Muscles"](https://par.nsf.gov/servlets/purl/10105813). The compressor is not counted.
- A Festo muscle lifts 6,000 N and weighs about 800 g [Maker figure quoted second-hand] — [Ashwin and Ghosal review](https://mecheng.iisc.ac.in/~asitava/Ashwin_AG_AMR.pdf). That is about 7,500 N/kg [Computed].
- PAMY2, a four-joint arm driven by air muscles through Dyneema tendons, ran 25 days without a stop. Its material cost was about €14,185, of which €6,032 was pneumatics and €1,448 the arm itself [Dev] — [arXiv 2307.02654](https://arxiv.org/pdf/2307.02654)
- Hysteresis and softness make air muscles hard to model and control — [Zhang et al.](https://par.nsf.gov/servlets/purl/10105813)

### Inferences
- **Worked example** [Computed]: a 25 mm bore, 100 mm stroke cylinder at 6 bar gives 295 N. One double stroke uses 0.69 L of free air (2 × area × stroke × 7) and so about 265 J of electricity. The most work it can do is 59 J, about 22 %, and only if it pushes at full force both ways. A million double strokes use about 74 kWh, or roughly $9 at $0.12/kWh.
- So factories are not foolish. The energy per actuator is trivial, the device is simple, it stalls against a load for ever with no heat, and one compressor feeds hundreds of them. The waste is mostly in leaks and in blowing.
- **Holding cost:** close to zero for a sealed cylinder. A venturi vacuum cup is the opposite. An ejector using 40 L/min draws about 260 W at the compressor for as long as it runs [Computed; the 40 L/min is my assumption]. Use check valves, or an electric vacuum pump, on a mobile robot.
- For a robot arm, air fits the **gripper**, not the joints.

### Gaps
- Festo refused automated access, so there is no first-hand figure for fluidic-muscle life, mass or price, or for cylinder price.
- I found no measured per-cycle comparison of a pneumatic cylinder against an electric one, only general claims.
- Current sales status of soft-gripper makers was not checked.

## Springs, elastic actuators, clutches and brakes

### Takeaway
Springs in **parallel** with the joint save energy; springs in **series** mainly add safety and force sensing. Balancing the arm's own weight cuts static torque by 50–90 % in measured prototypes. Because motor heat goes with torque squared, that removes roughly 75–99 % of the holding heat. A spring cannot follow an unknown payload, so the payload is what the motor is left with.

### Cited Findings

**Gravity balancing, measured**

| Machine | Without springs | With springs | Cut | Label | Source |
|---|---|---|---|---|---|
| Two-joint arm, joint 1 (max static motor torque) | 63.1 mN·m | 12.7 mN·m | 80 % | [Dev] | [Endo et al.](https://t2r2.star.titech.ac.jp/rrws/file/CTT100605181/ATD100000413/) |
| Same arm, joint 2 | 26.3 mN·m | 12.4 mN·m | about 50 % | [Dev] | [same](https://t2r2.star.titech.ac.jp/rrws/file/CTT100605181/ATD100000413/) |
| Single link, spring balance | 100 % of theory | under 10 % | over 90 % | [Dev] | [same](https://t2r2.star.titech.ac.jp/rrws/file/CTT100605181/ATD100000413/) |
| Scissor lift, 3 kg table | about 12 N·m peak | under 1 N·m | over 90 % | [Dev] | [Takesue et al. 2016](https://tokyo-metro-u.repo.nii.ac.jp/record/6728/files/10947-001.pdf) |
| One-joint arm, gear-spring module | – | – | 86.5 % motor power | [Dev], abstract seen in search only | [Univ. Wollongong](https://ro.uow.edu.au/eispapers1/4010) |

- In the Endo arm, the 20 W motor could not hold the arm in more than half of its workspace without the springs, because its continuous limit was 28.4 mN·m. With the springs it could hold every posture — [Endo et al.](https://t2r2.star.titech.ac.jp/rrws/file/CTT100605181/ATD100000413/)
- A Delft arm with a full spring balance moved a 1.2 kg payload 0.8 m in 1.5 s using motors of only 4.5 W. Holding 2 kg at 0.8 m without springs would need about 16 N·m, more than its largest actuator could give (8.9 N·m by design, 7.8–7.9 N·m measured) [Dev] — [Vermeulen and Wisse 2010](https://link.springer.com/article/10.1007/s12369-010-0048-9)
- Gains are largest at low speed, because springs do nothing for acceleration — [Jc-IFToMM symposium paper](https://www.jstage.jst.go.jp/article/jciftomm/5/0/5_36/_article/-char/en)
- Balancing lets motors be sized for short peaks rather than continuous load, which may halve motor mass or better [patent claim, not a test] — [Whitney / Disney, US 9,314,934](https://patents.google.com/patent/US9314934B2/en). A counterweight does the same job but can multiply the arm assembly's mass sixfold — [same patent](https://patents.google.com/patent/US9314934B2/en)
- A 2026 humanoid ankle with a shared gas spring and cams cut average ankle torque by 45–96 % for a 4 kg payload case [Sim only; no prototype built] — [arXiv 2608.30832](https://arxiv.org/pdf/2608.30832)

**Clutched springs**
- A two-way clutched parallel spring on a one-joint arm saved up to 65 % on the best motion and 53 % on a realistic pick-and-place task; simulation had promised 73 %. The energy used by the brakes was **not** counted [Dev] — [Plooij, Wisse, Vallery 2016](https://filelist.tudelft.nl/me/Organisatie/Afdelingen/BmechE/DBL/BIC-PEA_TRO_accepted_CR.pdf)
- An array of springs and clutches: 57 % less energy on average and 80 % at best [Sim] — [Krimsky and Collins](https://par.nsf.gov/servlets/purl/10184217)
- Electro-adhesive clutches lose about 1 mW per spring while engaged and switch in under 30 ms, but need high voltage [Dev, cited] — [Krimsky and Collins](https://par.nsf.gov/servlets/purl/10184217)

**Series elastic**
- A review of clutched elastic actuators states that series springs do not lower peak torque, because the same torque still passes through the motor. The energy saving is therefore limited. Their benefits are lower peak power in some tasks, robustness and shock survival — [Plooij, Wolfslag, Wisse 2017](https://pure.tudelft.nl/ws/portalfiles/portal/26525887/CEA_CR.pdf)

### Inferences
- **Heat left after balancing** [Computed: (torque ratio)²]: Endo joint 1, 4 % left; joint 2, 22 % left. A 50 % cut leaves 25 % of the heat, 80 % leaves 4 %, 90 % leaves 1 %.
- **Payload example** [Computed]. Take an arm whose own weight makes 14.7 N·m at the shoulder (3 kg at 0.3 m plus 1 kg at 0.6 m), carrying 3 kg at 0.65 m, which adds 19.1 N·m. All cases have the arm held out level:

| Case | Motor torque | Holding heat |
|---|---|---|
| No spring, loaded | 33.8 N·m | 100 % |
| No spring, empty | 14.7 N·m | 19 % |
| Spring balances the arm, loaded | 19.1 N·m | 32 % |
| Spring balances the arm, empty | 0 | 0 % |
| Spring balances arm plus half the payload, loaded | 9.6 N·m | 8 % |
| Same spring, empty | 9.6 N·m, the other way | 8 % |

  The last pair is the useful trick for pick-and-place: setting the spring for half the payload holds the worst-case heat to about a twelfth.
- The arm's energy change between level and upright here is about 15 J, so a steel spring of a few hundred grams is enough [Estimate: assumes 100–150 J/kg for spring steel].
- **Costs of balancing:** springs add friction, take space, limit range, and pull the wrong way if the base tilts. That makes them easy on a fixed arm's shoulder and elbow and awkward on a wrist or a walking robot. A spring under load is also a hazard during repair.
- **Effect on control:** a parallel spring is a known, repeatable torque, so it is easy to add to the model. A series spring lowers the bandwidth the motor can reach at the joint, and needs its deflection measured.
- **Brakes:** a spring-applied brake gives near-zero holding power and safe behaviour when power fails. It cannot hold *and* yield, so it suits pauses, not contact work.

### Gaps
- I found no published measurement on a commercial six-axis arm with and without its counterbalance.
- No measured numbers obtained for variable-stiffness actuators. The Vanderborght review could not be opened.
- No measured bandwidth figures for series elastic actuators from a source I could read.

## Tendons and cables, with motors moved off the limb

### Takeaway
Tendons are the best way to make a light hand or wrist. The real limits are friction that grows exponentially with wrap angle, creep in Dyneema, and life. Lab evidence for life has reached about 400,000 cycles, and one maker claims over 2 million.

### Cited Findings

**Whole arms**
- Barrett WAM: motors in the base, cables instead of gears, no backlash; 25 kg (4 joints) or 27 kg (7 joints); payload 4 kg or 3 kg; 50 W active power [Maker] — [Barrett](https://www.barrett.com/wam), [data sheet](https://web.barrett.com/support/WAM_Documentation/WAM_Datasheet.pdf). Barrett says "near-zero friction" but gives no number.

**Hands**

| Hand | Drive | Life shown | Other | Source |
|---|---|---|---|---|
| Aero Hand Open (2026) | 7 servos, Kevlar/Vectran cable over pulleys | over 400,000 full cycles (90 h) [Dev] | cable about ten times stronger than the servo can pull | [arXiv 2608.28578](https://arxiv.org/pdf/2608.28578) |
| ORCA (2025) | tendon, braided nylon line | over 10,000 cycles (20 h) without hardware failure [Dev] | under CHF 2,000 in parts | [arXiv 2504.04259](https://arxiv.org/pdf/2504.04259) |
| 1X NEO hand (July 2026) | tendon, motors in forearm, 5:1–15:1 gears | wrist over 2 million cycles; fingers "millions" [Maker] | 25 joint axes, 45 N pinch; no independent test | [Embodied](https://embodiedglobal.com/en/article/1x-neo-new-25dof-tendon-driven-hands-ip68-force-transparency-2026) |
| Shadow Dexterous Hand | tendon, motors in forearm | not published | 4.3 kg with forearm, holds up to 5 kg [Maker] | [Shadow specification](https://www.shadowrobot.com/wp-content/uploads/2022/03/shadow_dexterous_hand_e_technical_specification.pdf) |
| Tesla Optimus Gen 3 | tendon, actuators in forearm, 22 axes | not published | hand and forearm assembly reported as the main production bottleneck, late summer 2026 [secondary] | [optimusk.blog](https://optimusk.blog/blog/tesla-optimus-hardware-specs/) |

- Research hands of the Shadow class are described as costing over CHF 100,000 and needing substantial maintenance — [ORCA paper](https://arxiv.org/pdf/2504.04259)

**Friction**
- In a sheath, tension falls exponentially: T_out = T_in·e^(−μφ). Efficiency can be as low as 25 % on large bends [patent text, read in a search summary only] — [US 10,443,646](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10443646)
- A 2014 study found that a coated 7×19 steel cable in a double sheath transmits force best, and that shorter, slower and stiffer is better [read in a search summary only] — [ICRA 2014](https://unpaywall.org/10.1109%2FICRA.2014.6907732)
- The friction coefficients of most synthetic ropes are a third to a fifth of steel's — [Horigome and Endo 2018](https://t2r2.star.titech.ac.jp/rrws/file/CTT100790556/ATD100000413/)

**Bending life of the cord itself** [Ind] — all from [Horigome and Endo, IEEE RA-L 2018](https://t2r2.star.titech.ac.jp/rrws/file/CTT100790556/ATD100000413/)
- After 70,000 bends round a 24 mm pulley at 31 N, Dyneema SK-71 kept over 90 % of its strength. Coarse-strand steel rope fell to about 35 % and broke at 73,000 bends.
- Fine-strand steel rope lost nothing at 31 N, but was worse than Dyneema at 147 N.
- On a tight 10 mm pulley both steel ropes broke and nearly all the synthetic ropes survived. On a 6 mm pulley Dyneema still kept over 40 %.
- Caveat from the authors: 31 N was under 1 % of breaking strength, so this is a mild test.

**Stretch and creep**
- Dyneema creeps and dislikes heat; Vectran barely creeps; Technora has the best flex life [Maker ratings, no test data] — [Maeden](https://www.maeden.com/robotic-tendon-materials)

**Twisted string**
- 72–80 % overall efficiency with a motor, about 0.5 kW/kg, stroke about 30 %, but life of only 20,000–30,000 cycles [review] — [Zhang et al.](https://par.nsf.gov/servlets/purl/10105813)

### Inferences
- **Force getting through a sheath** [Computed: e^(−μφ)]:

| Friction μ | 90° of bend | 180° | 360° |
|---|---|---|---|
| 0.05 (Dyneema in PTFE, my assumption) | 92 % | 85 % | 73 % |
| 0.10 | 85 % | 73 % | 53 % |
| 0.20 (steel, dry, my assumption) | 73 % | 53 % | 28 % |

  The rule that follows: use pulleys at joints, and sheaths only where the path must flex. Bend gently.
- 400,000 cycles sounds large but is about two weeks at one grasp every three seconds, round the clock [Computed: 400,000 × 3 s = 13.9 days]. A factory hand needs millions, or tendons that are quick to change. Treat the tendon as a service part, like a brake pad.
- Creep is a calibration problem more than a strength one. Put a position sensor at the joint, not only at the motor, and include an easy re-tensioner, as ORCA does.

### Gaps
- No published friction figure for the WAM, and no cable life for the WAM or the Shadow hand.
- No creep rate for Dyneema at tendon loads from a source I could open.
- Allegro was not compared: no first-hand data were opened for it.

## Artificial muscles

### Takeaway
Each type wins one number and fails on another that a robot needs. Heat-driven muscles (shape-memory wire, coiled polymer) have huge power per kg but about 1 % efficiency and slow cooling. Electrostatic ones (HASEL, dielectric elastomer) are fast and hold for almost no power, but need kilovolts and are weak. Piezo is precise and tiny in stroke. None is a drop-in joint drive in 2026.

### Cited Findings

Main source: [Zhang et al., "Robotic Artificial Muscles: Current Progress and Future Perspectives"](https://par.nsf.gov/servlets/purl/10105813), a review of other groups' tests. These are best-case values from different devices, never all from one device.

| Type | Stress | Strain | Power per kg | Efficiency | Speed | Voltage |
|---|---|---|---|---|---|---|
| Shape-memory alloy | up to 200 MPa | up to 5 % | up to 50 kW/kg | under 1.3 % | under 3 Hz | low |
| Coiled polymer | about 1 N per strand | up to 21 % (49 % with a mandrel) | up to 27 kW/kg | 0.71–1.32 % | 0.3 Hz in still air, 7.5 Hz in helium | low, or heat |
| Dielectric elastomer | – | up to 200 % | 0.2 kW/kg or lower | up to 80–90 % | tens to hundreds of Hz | up to 10 kV |
| Piezo | up to 110 MPa | about 0.1 % | about 0.17 kW/kg | up to 90 % (single crystal) | hundreds of Hz | about 100 V |
| IPMC | up to 0.3 MPa | up to 40 % | 0.02 kW/kg | not found | over 10 Hz | 1–5 V |
| Shape-memory polymer | 1–3 MPa | 100–400 % | not found | not found | 1 s to minutes | – |

**Shape-memory wire**
- Flexinol is rated at 172 MPa pull, 2–6 % stroke, and tens of millions of cycles if kept inside the guidelines, but only hundreds to a few thousand if overloaded [Maker] — [Dynalloy](https://www.dynalloy.com/tech_data_wire.php)
- Cooling time in still air: 1.1 s for 0.10 mm wire, 16.8 s for 0.51 mm wire [Maker] — [Dynalloy](https://www.dynalloy.com/tech_data_wire.php)

**HASEL (liquid-filled electrostatic)**
- Peak specific power 614 W/kg for a planar type and 160 W/kg for the original Peano type; working voltage usually 2–10 kV, with one design near 1.1 kV — [Biomimetics review 2025](https://www.mdpi.com/2313-7673/10/3/152)
- A lighter Peano type reached 580 W/kg and 7.4 J/kg [Dev] — [Buchner et al. 2024](https://www.nature.com/articles/s41467-024-51568-3)
- Best measured closed-cycle efficiency 63.6 %, more than three times the earlier HASEL figure, and very dependent on load, voltage and speed [Dev; abstract seen in search only] — [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12890970)
- Life: 10⁴–10⁵ cycles for Peano and 10⁶ for donut types [review] — [Actuators 2024](https://www.mdpi.com/2076-0825/13/12/524). Buchner et al. say thousands to over a million, depending on design — [Nature Communications](https://www.nature.com/articles/s41467-024-51568-3)
- A two-joint HASEL leg (225 g, tethered, on a boom) hopped at 3 Hz and jumped 128 mm. Doing squats it used 306 mW, against 25.3 W for a direct-drive motor leg. Holding a pose it used 9.4 mW against 17 W [Dev] — [Buchner et al.](https://www.nature.com/articles/s41467-024-51568-3). The authors say themselves that a geared motor leg would do much better than the one they compared against, and that the high-voltage converter (about 75 % efficient) was left out of the cost-of-transport figure.
- Artimus Robotics sells HASEL actuators and high-voltage drivers for research or OEM use; its page shows no prices, force data or life [Maker] — [Artimus](https://www.artimusrobotics.com/)

**Ultrasonic motors**
- Fukoku-Shinsei USR60: 0.314 N·m rated, 90 rpm, about 3 W, and at least 0.314 N·m holding torque [Maker] — [Micromechatronics](https://mmech.com/ultrasonic-motors/fukoku-shinsei-motors). It holds by friction, so holding needs no power.

### Inferences
- **Why 50 kW/kg means nothing for shape-memory wire:** at 1.3 % efficiency, 1 W of motion makes about 76 W of heat [Computed: 1/0.013]. A 0.51 mm wire can cycle about once every 18 s [Computed: 1 s heat + 16.8 s cool], or 0.06 Hz. Thin 0.10 mm wire manages about 0.5 Hz but pulls only 1.4 N.
- **HASEL is the one to watch.** Holding a load for milliwatts is a genuine advantage over any motor without a brake. My judgement is that it needs three things before it is a joint drive: roughly ten times the force, small multi-channel kilovolt electronics, and proof of more than 10⁷ cycles.
- **The 1,800-fold holding advantage is over a direct-drive motor with no brake** [Computed: 17 W / 9.4 mW]. A geared motor with a brake would erase most of it.
- **Conflict on dielectric elastomer:** Zhang gives a power density of 0.2 kW/kg "or lower". I recall higher values for newer multilayer devices but could not open the source, so they are not used here.

### Gaps
- Cycle life for dielectric elastomer and coiled polymer: no readable source.
- Efficiency, life and price for ultrasonic motors: not on the page I could open.
- No commercial robot was found, as of December 2026, whose main joints use any of these. That is absence of evidence from a limited search, not proof.
- The Madden and Hunter/Hollerbach/Ballantyne reviews were not accessible. Zhang et al. cite them for some of the values above.

## Biological muscle as the reference

### Takeaway
Muscle is ordinary on every single number: about 0.3 MPa, 20 % strain, 250–400 W/kg, about 20 % efficient. It wins on having them all at once, with self-repair. Its weak point is the same as a motor's: it burns energy to hold still.

### Cited Findings
- Stress: 250–400 kN/m² (0.25–0.40 MPa) in the contracting fibres, close to constant across vertebrates — [Askew 2023, J. Muscle Res. Cell Motil.](https://eprints.whiterose.ac.uk/id/eprint/195421/6/s10974-022-09640-2.pdf)
- Power: vertebrate muscle peaks at 250–400 W/kg over a repeated cycle — [Neptune et al. 2009, Annual Review](https://sites.usc.edu/mcgowanlab/files/2023/02/AnRevBiomedEng-Neptune-et-al.-2009-1.pdf). The highest measured is about 400 W/kg averaged over a cycle and 1,200 W/kg for an instant, in bird flight muscle — [Askew 2023](https://eprints.whiterose.ac.uk/id/eprint/195421/6/s10974-022-09640-2.pdf)
- Typical reference point: about 20 % strain, 0.3 MPa, near 20 % efficiency — [IEEE topic overview](https://technav.ieee.org/topic/artificial-muscles/)
- **Efficiency disagreement:** one small human hand muscle reached 68 % in the contraction step alone, which excludes the energy cost of making ATP. This is described as exceptional; most animal muscle is under 50 % on that measure [read in a search summary only] — [review, PMC3144848](https://pmc.ncbi.nlm.nih.gov/articles/PMC3144848)
- Efficiency peaks at about 20 % of top speed and power at about 30 %. **Both are zero when muscle holds still** — [Neptune et al. 2009](https://sites.usc.edu/mcgowanlab/files/2023/02/AnRevBiomedEng-Neptune-et-al.-2009-1.pdf)
- Life: about 10⁹ cycles, against 10⁴–10⁶ for HASEL [review] — [Actuators 2024](https://www.mdpi.com/2076-0825/13/12/524)

### Inferences
- A roller-screw actuator, a hydraulic cylinder and a good air muscle all beat muscle on force per kg. The body's advantage is packaging, tendons that store energy, and repair.
- Nature's answers to holding cost are the ones engineers have too: balance the load, lock the joint (a straight knee), or use a spring (tendon).

### Gaps
- No readable source gave the metabolic cost of a static hold in W/kg of human muscle.
- Whole-muscle bandwidth in humans was not sourced. The commonly quoted few hertz is left out of the findings for that reason.

## One table for everything

### Takeaway
At the joint, hydraulics and air muscles lead on force; springs and brakes lead on holding cost; ball screws lead on efficiency; and only screws, cylinders, tendons and springs are mature enough to buy today for a robot meant to work for years.

### Cited Findings
Labels: **M** maker, **D** developer's test, **I** independent test, **R** review of others' tests, **C** computed here, **E** estimate or judgement. Sources are in the sections above; the key link is repeated in the last column. "–" means not found.

| Technology | Stress or force density | Power density | Efficiency | Bandwidth | Cost of holding | Life | Price | Maturity 2026 | Key source |
|---|---|---|---|---|---|---|---|---|---|
| **Ball screw + motor** | 5 kN-class legs (secondary) | – | 90 % fwd, 80 % back, screw only (M) | – | Motor current, reduced by the ratio (E) | Falls with load cubed | Screw ¥200–600 (E) | Mature | [link](https://humanoid.guide/ball-screws-humanoid-robots/) |
| **Roller screw + motor** | 3,500–5,000 N/kg (M) | – | 47–82 % practical, by lead and size (M); about 62 % in a test (I, C) | – | Low; zero if self-locking | (Ca/F)³ × 10⁶ turns; 10–30× a ball screw (M) | $70–2,700 each (E) | Mature in industry; scaling in humanoids | [link](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf) |
| **Sliding lead screw** | Lower (E) | – | 30–80 % (M) | – | Zero if self-locking | Wear-limited (E) | about ¥100 (E) | Mature | [link](https://humanoid.guide/ball-screws-humanoid-robots/) |
| **Direct linear motor** | 1,020 N peak / 340 N continuous (M) | – | Poor at stall (E) | High (E) | High: full copper loss | No contact wear (E) | – | Mature, for gantries | [link](https://linmot.com/products/linear-motors/) |
| **Hydraulic cylinder + valve** | 20–70 MPa (R); 4,350–4,690 N/kg (C) | 580 W/kg without pump (D) | 44–60 % system (M, R) | 50–100 Hz torque (D) | 59–173 W per joint in valve leakage (C) | – | Joint €940 in 2009; one servo valve over €2,000 | Mature in machinery; leaving humanoids | [link](https://www.frontiersin.org/articles/10.3389/frobt.2018.00051/full) |
| **Pneumatic cylinder** | 0.5–0.9 MPa (R) | – | about 10 % wall to work (R) | Low when controlled (E) | About zero if sealed | – | Low (E) | Mature, on/off | [link](https://pubdb.bfe.admin.ch/en/publication/download/5180) |
| **McKibben air muscle** | 7,500 N/kg (C) | 10–22 kW/kg without compressor (R) | about 30 % from fluid (R) | Low with air; over 100 Hz with liquid (R) | About zero if sealed | 25 days non-stop in one arm (D) | Arm €14,185 in parts (D) | Niche / lab | [link](https://par.nsf.gov/servlets/purl/10105813) |
| **Series elastic** | Same as its motor | Same as its motor | Little saving (R) | Lower than rigid (E) | Same as motor | – | Adds spring and sensor (E) | Mature in research, niche in products | [link](https://pure.tudelft.nl/ws/portalfiles/portal/26525887/CEA_CR.pdf) |
| **Gravity spring** | Removes 50–90 % of static torque (D) | n/a | Heat down 75–99 % (C) | No loss for the motor (E) | Zero | Long if kept below fatigue limit (E) | Low (E) | Mature | [link](https://t2r2.star.titech.ac.jp/rrws/file/CTT100605181/ATD100000413/) |
| **Clutched parallel spring** | – | – | 53–65 % less energy, brakes not counted (D) | Limited by clutch switching | About 1 mW per electro-adhesive clutch (D) | – | – | Lab | [link](https://filelist.tudelft.nl/me/Organisatie/Afdelingen/BmechE/DBL/BIC-PEA_TRO_accepted_CR.pdf) |
| **Tendon, remote motor** | Cord far stronger than needed | As its motor | 25–92 % by bend and friction (C, patent) | Limited by cord stretch (E) | As its motor | 10⁴–4×10⁵ (D); over 2×10⁶ (M) | Hand under CHF 2,000 in parts (D) | Entering products | [link](https://arxiv.org/pdf/2608.28578) |
| **Twisted string** | – | 0.5 kW/kg (R) | 72–80 % (R) | Limited (R) | Motor current | 2–3×10⁴ (R) | Low (E) | Lab | [link](https://par.nsf.gov/servlets/purl/10105813) |
| **HASEL** | up to 65 N blocked force per unit | 160–614 W/kg peak (R) | up to 63.6 % (D) | 3–10 Hz shown in a leg (D) | about 10 mW for a small leg (D) | 10⁴–10⁶ (R) | Not published | Lab; research kits sold | [link](https://www.nature.com/articles/s41467-024-51568-3) |
| **Dielectric elastomer** | – | 0.2 kW/kg or lower (R) | up to 80–90 % (R) | Tens to hundreds of Hz (R) | Very low (E) | – | – | Lab | [link](https://par.nsf.gov/servlets/purl/10105813) |
| **Shape-memory wire** | 172 MPa rated (M), 200 MPa max (R) | up to 50 kW/kg (R) | under 1.3 % (R) | 0.06–0.5 Hz in still air (C) | High: must stay hot | Tens of millions, lightly loaded (M) | – | Commercial for latches and valves | [link](https://www.dynalloy.com/tech_data_wire.php) |
| **Coiled polymer** | about 1 N per strand (R) | up to 27 kW/kg (R) | 0.7–1.3 % (R) | 0.3–1 Hz in air (R) | High: must stay hot | – | Very low material cost (E) | Lab | [link](https://par.nsf.gov/servlets/purl/10105813) |
| **Piezo stack** | up to 110 MPa, 0.1 % stroke (R) | about 0.17 kW/kg (R) | up to 90 % (R) | Hundreds of Hz (R) | Very low (E) | – | – | Mature for micro-positioning | [link](https://par.nsf.gov/servlets/purl/10105813) |
| **Ultrasonic motor** | 0.314 N·m in a 67 mm motor (M) | about 3 W (M) | – | – | Zero, holds by friction | – | – | Niche: cameras, MRI | [link](https://mmech.com/ultrasonic-motors/fukoku-shinsei-motors) |
| **Human / animal muscle** | 0.25–0.40 MPa, 20 % stroke (R) | 250–400 W/kg cycle; 1,200 instant (R) | about 20 % (R) | – | Real: burns energy with no work | about 10⁹ (R) | n/a | Reference | [link](https://sites.usc.edu/mcgowanlab/files/2023/02/AnRevBiomedEng-Neptune-et-al.-2009-1.pdf) |

### Inferences
- **Do not compare the power column across rows without care.** Air muscles and hydraulic cylinders leave out the compressor or pump. Heat muscles leave out cooling. HASEL leaves out its high-voltage supply.
- **For an arm that mostly holds and moves slowly, holding cost matters more than power density.** That favours springs, brakes and self-locking screws over any new kind of muscle.

### Gaps
- Empty cells are real gaps, not zeros. The weakest columns are price for anything not sold in volume, bandwidth for screw actuators, and life for hydraulics and new muscles.
