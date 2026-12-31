# How robot actuators and structures are made, and how cost falls with volume

Pages were read on 31 December 2026 unless noted. Labels on numbers:

- **[quote]** an advertised price on a public page on that date. "From" prices are the cheapest case, not a price for a joint part.
- **[measured]** reported by a paper or a test.
- **[model]** output of a published cost model.
- **[claim]** said by a company, broker or seller, not checked by anyone else.
- **[computed]** worked out here, with the arithmetic shown.
- **[estimate]** a guess, ours or the source's.

Currency: RMB 6.90 = US$1, the rate used by [KrASIA in March 2026](https://kr-asia.com/what-is-the-secret-behind-unitrees-high-gross-margins). Euro prices are left in euros.

## 1. Which process is right for each part, at 1 to 1,000,000 pieces?

### Takeaway

Buy the motor, bearings, encoder and hardened gears, and have housings machined, until a stable design needs about 3,000 to 5,000 pieces a year. Then pay for dies. Below that number tooling dominates the price; above about 100,000 a year material, cycle time and testing do.

### Cited Findings

#### Stator laminations

- **Laser or wire EDM, no tooling.** Laser cutting needs no die ([Fraunhofer IFAM](https://www.ifam.fraunhofer.de/en/technologies/electric-drives-laser-cutting-lamination-stack.html)), but its heat stresses the steel edge and harms the magnetic properties; chemical etching has neither a hard tool nor a heated edge ([Precision Micro](https://www.precisionmicro.com/motor-lamination-manufacturing-processes-a-comparison-of-stamping-laser-cutting-and-chemical-etching), which sells etching).
- **Wire EDM** holds between ±0.005 and ±0.03 mm depending on the job [claim] ([RapidDirect](https://www.rapiddirect.com/blog/wire-edm/)).
- **Progressive stamping die:** $10,000–25,000 for 4–6 stations, $25,000–60,000 for 8–14 stations, up to about $200,000. The same part drew quotes from $12,000 to $67,000, and one $38,000 quote ended at $67,700 after tryouts [claim, January 2026] ([Abis Mould](https://www.abismould.com/info/how-much-does-a-progressive-stamping-die-cost-103374224.html)).
- The same vendor puts laser below 10,000 parts a year, single-station dies at 10,000–50,000, and progressive dies above 50,000, where unit cost falls 60–80% [claim] ([Abis Mould](https://www.abismould.com/info/how-much-does-a-progressive-stamping-die-cost-103374224.html)).
- **Large car stators** need far dearer dies: £100,000–500,000 is described as not uncommon. A model for 100,000 stacks used a £240,197 die ([Sheffield thesis](https://etheses.whiterose.ac.uk/id/eprint/29950/1/FINAL%20THESIS-%20DODD%2C%20NATHAN%2C%20160123300%20%28V.C22%29.pdf)).
- **Laser cutting many sheets at once** came out 37% cheaper but 79% slower than stamping. Ordinary one-sheet laser cutting was much slower and dearer than stamping [model, not production] ([PLOS ONE paper](https://eprints.whiterose.ac.uk/id/eprint/192576/1/journal.pone.0275966.pdf)).
- Raw steel dominates the cost of a stamped lamination. Electrical steel cost 2–3 times plain carbon steel, and thinning from 0.30 to 0.27 mm loses about 10% of press output [claim, 2018] ([Tempel, via Charged EVs](https://chargedevs.com/features/motor-manufacturing-tempel-builds-state-of-the-art-factories-to-meet-automakers-requirements/)).

#### Winding

- Machine and tooling prices used in a peer-reviewed cost model, in thousands of euros: needle winder 500 + 150; flyer winder 350 + 105; insertion winder 3,800 + 1,140; hairpin forming 2,100 + 210; hairpin twisting 2,500 + 250; impregnation 2,000 + 400 [model] ([Springer, 2023](https://link.springer.com/content/pdf/10.1007/s41104-023-00128-w.pdf)).
- Hairpin winding beats round wire only above about 150,000 motors a year. These are car-size motors [model] ([Springer, 2023](https://link.springer.com/content/pdf/10.1007/s41104-023-00128-w.pdf)).
- **PCB stators:** a 48-layer stator in a 19 mm motor reached 45% copper fill and 23.4 mN·m continuous stall torque with a 0.25 mm gap, 61.7% more stall torque density than its reference motor [measured] ([arXiv 2509.23561](https://arxiv.org/html/2509.23561v1)). That is a costly 48-layer board, not a hobby one. Two-layer boards start at $2 for five [quote] ([JLCPCB](https://jlcpcb.com/)).

#### Rotor and magnets

- N38 magnet material was modelled at €66.45/kg; a magnet assembly machine at €400,000 plus €40,000 tooling [model] ([Springer, 2023](https://link.springer.com/content/pdf/10.1007/s41104-023-00128-w.pdf)).
- Magnet grade sets the heat limit: N 80 °C, M 100, H 120, SH 150, UH 180, EH 200. One humanoid holds roughly 0.57–1.3 kg of neodymium-praseodymium [estimate] ([humanoid.guide](https://humanoid.guide/rare-earth-magnets-humanoid-robot-joints/)).

#### Housings and structural brackets

- **CNC machining:** aluminium part $30–50 for one, $15–35 each at 1,000; steel $35–55, then $20–40. A worked sample falls from $40 for one to $12.50 at 10 and $8.79 at 100 [claim, typical values] ([RapidDirect](https://www.rapiddirect.com/blog/cnc-machining-cost/)).
- **Die casting:** a die costs $15,000–80,000 and takes 3–8 weeks to the first shot. CNC becomes hard to justify above roughly 2,000–5,000 pieces of a stable part [claim] ([Fictiv](https://www.fictiv.com/articles/robotic-arm-components-manufacturing)). RapidDirect gives $5,000 for a simple mould to over $100,000, with H13 steel lasting 100,000 cycles or more [claim] ([RapidDirect](https://www.rapiddirect.com/blog/die-casting-cost/)).
- A die-casting cell was modelled at €900,000 plus €270,000 tooling, with a cycle near 120 s for car motor housings [model] ([Springer, 2023](https://link.springer.com/content/pdf/10.1007/s41104-023-00128-w.pdf)).
- **Investment casting** holds ±0.15 mm up to 25 mm and ±0.20–0.30 mm up to 100 mm, so bearing seats are then machined to ±0.02–0.05 mm [claim] ([RapidDirect](https://www.rapiddirect.com/blog/investment-casting/)).
- **Sheet metal** starts at $0.40, ±0.2 mm, in 2 days [quote] ([JLCCNC](https://jlccnc.com/)). Fictiv gives ±0.13–0.38 mm in 2–15 days ([Fictiv](https://www.fictiv.com/articles/robotic-arm-components-manufacturing)).

#### Spur and planetary gears

- **Prototype and quasi-direct-drive gears:** MIT's Mini Cheetah actuator used stock 0.5-module gears in one 6:1 stage, with about 0.005 rad backlash and 17 N·m peak on a bill of about $300 ([humanoid.guide, citing Katz 2018](https://humanoid.guide/planetary-gearbox-humanoid-joints/)).
- **Powder metal** suits volume, has a high starting cost, and is limited in load and size [claim] ([RapidDirect](https://www.rapiddirect.com/blog/gear-manufacturing/)). RobStride uses alloy steel gears in its main line, and powder metal and engineering plastics in its cheap EduLite line, for which it does not promise the same life under long, heavy use ([36Kr interview](https://eu.36kr.com/en/p/3460201869497735)).
- **Metal injection moulding** suits complex steel parts under about 100 g at roughly 98% density; CNC wins below a few thousand a year [claim] ([RapidDirect](https://www.rapiddirect.com/blog/metal-injection-molding/)).
- **Plastic gears:** injection moulds run $2,000–5,000 in aluminium (500–10,000 shots), $5,000–25,000 in P20 steel (100,000–500,000 shots), $50,000–100,000 in hardened steel (over 1,000,000 shots) [claim] ([RapidDirect](https://www.rapiddirect.com/blog/injection-molding-cost/)).
- Hardened steel gears would add about $100 to a printed OpenTorque actuator, by its author's 2018 estimate ([Hackaday.io](https://hackaday.io/project/159404-opentorque-actuator)).

#### Flexsplines and circular splines

- **Machined route:** soft turning, hardening, deep freezing, hard turning, honing, hobbing with carbide tools, deburring and shot blasting. Needs ISO 1328 class 4 or better, runout of 5 µm or less and a wall under 1 mm ([EMAG](https://www.emag.com/industries-solutions/workpieces/robotics/flexspline/), a machine builder).
- **Formed route:** Schaeffler claims steps in seconds instead of minutes, over 25% lower cost and over 75% less material, with series production planned for 2027 [claim] ([humanoid.guide](https://humanoid.guide/schaeffler-targets-2027-for-humanoid-gearbox-production/)).
- **Price of a finished reducer:** Leaderdrive's average fell from about ¥1,900 in 2017 to about ¥1,100 in 2024 ([humanoid.guide, citing 36Kr](https://humanoid.guide/strain-wave-gear-flexspline-humanoid-joints/)). High-end units are still put at $800–1,500 [estimate] ([humanoid.guide](https://humanoid.guide/humanoid-joint-actuator-cost/)). Average and premium parts are different things, so both can hold.

#### Cycloidal discs and RV gears

- A research cycloidal drive used 4140 steel discs wire-cut to ±2 µm: 1.40 kg, 37.5 N·m continuous, 89.9 N·m peak, yet 7.0 arcmin of lost motion. Nabtesco's industrial units stay under 1 arcmin [measured / claim] ([humanoid.guide](https://humanoid.guide/cycloidal-reducers-humanoid-joints/)).

#### Roller screws

- The nut is the hard part: a bore about 20 mm wide and 150 mm deep, 60 HRC, pitch error under 2 µm, made by turning, heat treatment, hard turning and internal thread grinding ([EMAG](https://www.emag.com/industries-solutions/workpieces/robotics/nuts-for-planetary-roller-screws/)).
- Shuanglin advertised a Chinese screw at ¥499, against more than ¥5,000 for imports, in January 2026 [claim] ([China Daily](https://ningbo.chinadaily.com.cn/2026-01/27/c_1157428.htm)). **Contradicted in level** by trade estimates of ¥800–1,500 for a 20 mm class C3 screw and an average near ¥1,360 for Wuzhou Xinchun ([humanoid.guide](https://humanoid.guide/planetary-roller-screws-humanoid-robots/)), and by about ¥2,000 for an Optimus screw ([36Kr](https://eu.36kr.com/en/p/3636380217885702)). Size and accuracy differ.
- Factory cost: Beite planned ¥1.85 billion for 2.6 million screw sets a year ([36Kr](https://eu.36kr.com/en/p/3636380217885702)). That is ¥1.85bn ÷ 2.6m = ¥712 of plant per yearly set [computed].

#### Shafts and bearings

- Crossed-roller bearings carry shoulder and hip outputs, usually at P4 precision; thin four-point bearings go in elbows and wrists. The flexible bearing inside a harmonic drive wears out first, with a target of 8–15 million cycles ([humanoid.guide](https://humanoid.guide/bearings-humanoid-robot-joints/)).
- One THK RA8008 crossed-roller bearing was reported at $150 in 2019, as much as the claimed cost of the whole OpenTorque actuator it goes in ([Hackaday.io comments](https://hackaday.io/project/159404-opentorque-actuator)).
- Berkeley's printed actuator spends $23 on bearings bought in the US and $4 bought in China ([arXiv 2504.17249](https://arxiv.org/html/2504.17249v1)).

#### Links

- Carbon tube, stock: 10 mm pultruded from £7.67/m and 12 mm from £8.75/m [quote] ([Easy Composites](https://www.easycomposites.co.uk/carbon-fibre-tube)).
- Dynacast describes merging housings, links and heatsinks into single castings [claim] ([Dynacast](https://www.dynacast.com/resources/article/solving-robotics-manufacturing-challenges)).

#### Drive boards, encoders and torque sensors

- JLCPCB assembly formula, updated 22 October 2026 [quote]: setup $8.18, stencil $1.53, $0.0016 per joint, and $3.07 for each non-stock part type on the cheap line. The standard line costs $25.56 per side for setup and at least $14.93 for handling ([JLCPCB](https://jlcpcb.com/help/article/pcb-assembly-price)).
- Encoder: $3 in the US, $1 in China. Drive board: $19 and $23 ([arXiv 2504.17249](https://arxiv.org/html/2504.17249v1)). A strain-gauge torque sensor can be about 30% of a rotary actuator's parts cost, which quasi-direct-drive joints avoid [estimate] ([humanoid.guide](https://humanoid.guide/joint-encoders-torque-sensing-humanoid-robots/)).

#### Assembly and end-of-line testing

- A production test takes 15–30 minutes per joint. Thermal runs (60–120 min) and holding tests (30–60 min) are done on samples. Validating a new design takes 3–10 days ([humanoid.guide, citing Econotests](https://humanoid.guide/humanoid-joint-actuator-testing/)).
- Quanzhibo's line in Wuxi, opened April 2026: 6,000 m², 100,000 joints a year, one every 90 s, over 96% pass first time [claim] ([East Money, 20 May 2026](https://finance.eastmoney.com/a/202605193742085682.html)).

### Inferences

**Process by part and volume.** The process choices are our judgement from the sources above. Numbers in brackets are tool cost per piece.

| Part | 1 | 10 | 100 | 1,000 | 10,000 | 1,000,000 |
|---|---|---|---|---|---|---|
| Whole motor | Buy | Buy | Buy frameless or drone motor | Buy, custom winding | Contract-built to our drawing | Own line |
| Laminations | Laser or wire EDM | Same | Laser or etch, bonded | Laser, or simple die | Progressive die ($40k ÷ 10,000 = $4) | Progressive dies ($0.04 per $40k die) |
| Winding | Hand | Hand | Hand or bench needle winder | Contract needle winding | Needle winding | Needle or segmented-tooth lines; hairpin only for large motors |
| Rotor and magnets | Bond by hand with a jig | Same | Jig | Jig, measured balance | Semi-automatic | Automatic |
| Housing | Print, or CNC | CNC | CNC | CNC with fixtures; die if the design is frozen ($40) | Die cast + finish machining ($4) | Die cast, several dies ($0.40 at 100,000 shots each) |
| Spur and planetary gears | Stock steel gears, printed, or wire EDM | Stock or wire EDM | Hobbed batch | Hobbed, hardened, honed if quiet running matters | Same, or powder metal for light duty | Powder metal, formed or hobbed on dedicated lines |
| Flexspline | Buy | Buy | Buy | Buy | Buy | Formed or hobbed on dedicated lines |
| Cycloidal disc | Print, or wire EDM | Wire EDM | Wire EDM or CNC, then grind | Grind | Grind; sinter for light duty | Dedicated grinding |
| Roller screw | Buy | Buy | Buy | Buy | Buy | Own grinding only with very large capital |
| Bearings, encoder chip | Buy | Buy | Buy | Buy, negotiate | Buy, custom ring | Buy; flange merged into the ring |
| Link | Carbon tube + printed ends | Tube + CNC ends | Same, or sheet metal | Sheet metal, extrusion, CNC | Die cast or moulded | Die cast or moulded, parts merged |
| Drive board | Cheap assembly line | Same | Same | Standard line | Contract maker | Own or contract, integrated in housing |
| Wiring | Bought crimped leads | Same | Bought harness | Bought harness | Designed out where possible | Designed out where possible |
| Testing | Bench, by hand | Same | One automated bench | 1–2 benches | Several benches | About 42 benches at 20 min each |

- **When a die pays** [computed]. Suppose casting saves $15 a part against CNC. A $15,000 die pays back at 15,000 ÷ 15 = 1,000 parts; $40,000 at 2,667; $80,000 at 5,333. This agrees with Fictiv's 2,000–5,000.
- **Die cost per part** for a $40,000 tool [computed]: $400 at 100, $40 at 1,000, $4 at 10,000, $0.40 at 100,000.
- **Moulded plastic part** with a $20,000 steel mould [computed]: $200 at 100, $20 at 1,000, $2 at 10,000, $0.20 at 100,000, plus about $1.50–3 of material and labour from [Formlabs' example](https://formlabs.com/blog/injection-molding-cost/).
- **Needle winder** [computed from the model]: (€500,000 + €150,000) ÷ 6 years + €50,000 upkeep = €158,000 a year. That is €15.80 a stator at 10,000 a year and €1.60 at 100,000. Below about 10,000 a year a contract winder should win.
- **Drive board assembly** for 300 joints and 10 non-stock part types [computed]: 10 boards cost 8.18 + 1.53 + 30.70 + 4.80 = $45.21, or $4.52 each; 100 cost $0.88 each; 1,000 cost $0.52 each. Boards and components are extra. Assembly is not the barrier at any volume.
- **Test capacity** [computed]. At 90 s per joint and 20 min per test, 1,200 ÷ 90 = 13 benches must run in parallel. A million joints a year needs 333,333 bench hours, or about 42 benches at 8,000 h a year. Shorter tests are worth as much as faster assembly.

### Gaps

- No unit prices by volume for hobbing, skiving, shaping, grinding, powder metal gears or metal injection moulding. Vendors give words, not prices.
- Nothing usable on RV crankshafts, wiring and connector cost, moulded or laid-up composite links, or extrusion die prices.
- Bearing prices by volume and a public price for hand winding were not found.
- Tool lead times are vendor statements only.

## 2. What tolerance does a joint need, and what does it cost?

### Takeaway

Only a few surfaces need to be tight: bearing seats, gear centres and teeth, and the surfaces that set the airgap. A gap of 0.5 mm gives up about 8% of the torque of a 0.3 mm gap and is far easier to build. Each tighter step costs more, and published multipliers disagree widely.

### Cited Findings

- **Size of a grade.** Standard tolerance for a 50–80 mm diameter: IT5 13 µm, IT6 19 µm, IT7 30 µm, IT8 46 µm, IT9 74 µm, IT11 190 µm. From IT6 up, five grades multiply the tolerance by ten ([ISO 286 table on Wikipedia](https://en.wikipedia.org/wiki/IT_Grade)).
- **Price multipliers** from a seller guide, relative to ±0.1 mm: ±0.05 mm 1.3–1.5×; ±0.025 mm 1.8–2.2×; ±0.01 mm 2.5–3.5×; ±0.005 mm 4–6× [claim] ([Alibaba seller guide](https://seller.alibaba.com/blogs/2026/southeast-asia/machinery/cnc-machining-tolerance-grades-guide-alibaba-b2b)). **Contradicted by** another seller guide: IT7 costs 3–5× the IT8–IT9 price and IT5–IT6 8–15× ([Alibaba seller guide 2](https://seller.alibaba.com/blogs/2026/southeast-asia/precision-machining/it-tolerance-grades-guide-alibaba-b2b)). Both are weak sources.
- **Finish.** Going from Ra 3.2 to 1.6 µm raised the cost of a turned 4140 steel part by about 20% [model] ([Lund University](https://lup.lub.lu.se/record/7907728)). A University of Florida handout says careless over-specification can raise cost by up to ten times ([UF](https://web.mae.ufl.edu/designlab/Lab%20Assignments/EML2322L-Tolerances.pdf)).
- **Inspection** adds $50–200 a part on a measuring machine against $2–5 with callipers [claim] ([Alibaba seller guide](https://seller.alibaba.com/blogs/2026/southeast-asia/machinery/cnc-machining-tolerance-grades-guide-alibaba-b2b)).
- **Airgap in practice.** Frameless motors commonly use 0.5–1.3 mm; a wider gap eases assembly and weakens the magnetic circuit ([Novanta](https://novanta.com/robotics-automation/?p=3458)). Car motors went from about 1 mm to 0.4 mm ([Charged EVs, 2018](https://chargedevs.com/features/motor-manufacturing-tempel-builds-state-of-the-art-factories-to-meet-automakers-requirements/)).
- **How a gap is lost.** In one worked example a 0.30 mm radial gap loses 0.08 mm to offset and 0.05 mm to bending, leaving 0.17 mm ([Robotics & Automation News, December 2026](https://roboticsandautomationnews.com/2026/12/21/will-a-frameless-torque-motor-fit-your-robot-joint/109198/)).

### Inferences

- **Airgap against torque** [computed]. Formula: B = Br × lm ÷ (lm + 1.05 g), with Br = 1.3 T and a 2 mm surface magnet. It ignores saturation, slots and fringing.

| Radial gap | Flux density | Torque at equal current | Copper heat for equal torque |
|---|---|---|---|
| 0.3 mm | 1.12 T | 100% | 1.00× |
| 0.5 mm | 1.03 T | 92% | 1.19× |
| 0.7 mm | 0.95 T | 85% | 1.40× |
| 1.0 mm | 0.85 T | 76% | 1.74× |

- With a 3 mm magnet the losses shrink to 94%, 89% and 82%. Thicker magnets buy looser tolerances, at a magnet cost.
- **What to specify** [computed]. If bore and rotor are both IT7 at 65 mm, the radial error is (30 + 30) ÷ 2 = 30 µm, or 6% of a 0.5 mm gap. A printed part at ±0.3 mm would use 60% of it. So do not let printed plastic set an airgap; press the stator and bearings into one machined metal ring, or buy the motor as a cartridge.
- **Backlash in microns** [computed]. At a 30 mm radius, 1 arcmin is 30 mm × 0.000291 = 8.7 µm. Mini Cheetah's 0.005 rad is 17 arcmin, or 0.15 mm. Berkeley's worst printed joint, 0.0229 rad, is 79 arcmin, or 0.69 mm. This is why industrial reducers are ground and legged robots can use hobbed gears.
- Suggested default: ISO 2768-m (general) everywhere, IT7 on bearing seats and airgap registers, IT6 only on tight bearing or gear-centre fits, Ra 1.6 µm on seats and 3.2 µm elsewhere [estimate].

### Gaps

- No independent measured curve of price against IT grade from a current quoting service. That needs real quotes, which this task did not allow.
- No measured torque-against-gap test for a robot-size motor was found; the table is a simple formula.

## 3. How fast do costs fall?

### Takeaway

Battery packs show the only well-measured learning rate, and even that ranges from 7.5% to 18% per doubling depending on method. For robot joints the evidence is Chinese company data: reducers fell about 7–15% a year, joint modules about 10% a year. Published forecasts of 50% per doubling for industrial robots are not backed by a price series we could find.

### Cited Findings

#### Rules

- Wright's law (cost falls with total units made) predicted best over 62 technologies, only slightly better than cost falling with time, because production usually grows steadily ([Nagy et al., PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0052669)).

#### Motors

- Going from 5,000 to 150,000 car motors a year cuts unit cost by 67% on average and up to 77% [model] ([Springer, 2023](https://link.springer.com/content/pdf/10.1007/s41104-023-00128-w.pdf)). At high volume 58% of the cost is material; at low volume 39% is machine cost ([same paper](https://link.springer.com/content/pdf/10.1007/s41104-023-00128-w.pdf)).
- A 1996 forecast put a permanent-magnet car drivetrain at $13,000 after 2,000 units and about $1,200 at full scale [estimate] ([UC Davis](https://itspubs.ucdavis.edu/publication_detail.php?id=635)).
- US DRIVE put a 100 kW system on the road at $1,600–1,800 in 2017, or $18/kW, with a 2025 target of $6/kW [estimate, target] ([US DOE roadmap](https://www.energy.gov/sites/prod/files/2017/11/f39/EETT%20Roadmap%2010-27-17.pdf)).

#### Batteries

- BloombergNEF, 1 December 2026: average pack $117/kWh, up 5%, only the second rise in the survey; car packs $104; iron-phosphate packs $88; China $88, Europe $130, North America $145 ([BNEF 2026](https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/)). The 2025 figure was $108 ([BNEF 2025](https://about.bnef.com/insights/clean-transport/lithium-ion-battery-pack-prices-fall-to-108-per-kilowatt-hour-despite-rising-metal-prices-bloombergnef/)).
- BNEF's older learning rate is about 18% per doubling ([BNEF](https://about.bnef.com/insights/clean-energy/behind-scenes-take-lithium-ion-battery-prices/)). **Contradicted by** a 2025 study that finds 7.5% once industry-wide progress is separated out ([Barwick et al.](https://bfi.uchicago.edu/wp-content/uploads/2025/01/BFI_WP_2025-15.pdf)).

#### Industrial robots

- ARK forecast a halving of robot cost by 2025 from about $28,000 (its figure) or $24,000 (BCG) [forecast] ([Robotics & Automation News, 2022](https://roboticsandautomationnews.com/2022/05/12/industrial-robot-costs-to-drop-by-half-in-the-next-three-years/50878)). ARK's own page was blocked, and no check of the 2025 result was found.
- The IFR counts units, not prices: 603,307 robots installed in 2025 (+11%), 5.08 million in use ([IFR World Robotics 2026 summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf)). The summary gives no average price.

#### Reducers, screws and joints in China

- Leaderdrive reducers: about ¥1,900 (2017) to about ¥1,100 (2024) ([humanoid.guide](https://humanoid.guide/strain-wave-gear-flexspline-humanoid-joints/)). It sold 425,158 in 2025, up 72% ([humanoid.guide](https://humanoid.guide/humanoid-actuator-supplier-landscape/)).
- Laifual reducers: about ¥795 (2023) to ¥571 (2025) while yearly units went from 143,000 to 292,000. Read only as a search extract; the page blocks readers ([Gasgoo](https://autonews.gasgoo.com/articles/market-industry/2069799357594185729)).
- 36Kr reports roller screws down 80% in 2025 (¥10,000 to ¥2,000) and harmonic units down 42% [claim] ([36Kr](https://eu.36kr.com/en/p/3721088135492104)).
- Quanzhibo says its joint cost falls about 10% a year, that modules now sell for around ¥1,000 or a few thousand, and some consumer ones for less than ¥1,000 [claim] ([East Money](https://finance.eastmoney.com/a/202605193742085682.html)).
- Unitree's cost per humanoid fell from about ¥80,000 (2024) to ¥61,300 (2025), 23%, as sales went from 412 to 5,215 units. The mix moved to cheaper models ([36Kr on the prospectus](https://eu.36kr.com/en/p/3945679641902464)).
- Goldman Sachs reported humanoid cost down about 40% in a year, against 15–20% expected [estimate, 2024] ([Goldman Sachs](https://www.goldmansachs.com/intelligence/pages/the-global-market-for-robots-could-reach-38-billion-by-2035.html)).

#### Actuator prices now

| Actuator | Peak torque | Price [quote, late December 2026] | Dollars per peak N·m [computed] |
|---|---|---|---|
| [RobStride RS-02, US](https://www.roboticscenter.ai/store/product/robstride-02) | 17 N·m | $228 | 13.4 |
| [RobStride RS-03, US](https://www.roboticscenter.ai/store/product/robstride-03/) | 60 N·m | $306 | 5.1 |
| [RobStride RS-04, US](https://www.roboticscenter.ai/store/product/robstride-04) | 120 N·m | $330 | 2.8 |
| [RobStride RS03, EU](https://openelab.io/collections/robstride) | 60 N·m | €239.95 | not converted |
| [RobStride EduLite05, EU](https://openelab.io/collections/robstride) | 6 N·m | €79.95 | not converted |
| [RobStride03, China list price, November 2024](https://36kr.jp/311153/) | 60 N·m | ¥999 = $145 | 2.4 |
| [Damiao DM-J4310, US](https://roboticscenter.ai/learn/robot-joint-motor-comparison) | see page | from $235 | – |
| [Damiao DM-J8009, US](https://roboticscenter.ai/learn/robot-joint-motor-comparison) | see page | $780 | – |
| [Xiaomi CyberGear, China](https://www.mi.com/cyber-gear) | see page | ¥499 = $72 | – |
| [Unitree GO-M8010-6, US](https://shop.unitree.com/products/go1-motor) | see page | $369 | – |
| [Feetech-type ST3215 servo](https://www.waveshare.com/st3215-servo.htm) | 2.9 N·m | $16.99–21.99 | 5.8 |
| [T-Motor MN5008 bare drone motor](https://store.tmotor.com/product/mn5008-kv170-motor-antigravity-type.html) | – | $89.99 | – |

### Inferences

- **Learning and scale rates** [computed]:

| Item | Rate | Arithmetic and weakness |
|---|---|---|
| Car motors, 3,000 to 20,000 a year | −25% per doubling of yearly volume | €1,395 to €634 at 340 N·m; a model of scale, not learning |
| Car motors, 20,000 to 125,000 a year | −11% per doubling | €634 to €462; material dominates |
| Leaderdrive reducers | −7.5% a year | (1,100 ÷ 1,900)^(1/7) − 1 |
| Laifual reducers | −15% a year | (571 ÷ 795)^(1/2) − 1 |
| Unitree humanoids | about −7% per doubling of total units | 417 to 5,632 units is 3.76 doublings; mix changed |
| CNC sample part | −30% per doubling, 1 to 10; −10%, 10 to 100 | $40, $12.50, $8.79; setup spread over the batch |

- **Fall since 2018** [computed]. Mini Cheetah cost about $300 in parts for 17 N·m, or $17.6 per N·m. RobStride03's Chinese list price is $2.4 per N·m, 86% lower. This compares a parts bill with a selling price, so the true fall is larger; rated torque and life differ too.
- The US price of the RS-03 is 306 ÷ 145 = 2.1 times the 2024 Chinese list price. Location and channel matter more than any process choice a small team can make.
- For planning, use 10% per doubling for a joint and not more. Use 5% once material passes half the cost [estimate].

### Gaps

- No measured learning rate for robot motors, gearboxes, drones or complete EV drive units was found.
- **Hobby drones:** no price history for small brushless motors was found. The indirect evidence is that Mini Cheetah, OpenTorque, Solo and Berkeley Humanoid Lite could all be built on or around drone-type motors. In Berkeley's joint the motor is still the largest cost: $129 of $188.
- No verified average industrial robot price for 2025.
- 36Kr and humanoid.guide often repeat broker or company numbers.

## 4. What do low volumes cost in 2026, and what can desktop machines make?

### Takeaway

One-off metal parts now start at a few dollars and arrive within days, so a small team should own printers and buy metal. About $5,000 of desktop machines covers prototypes; precision steel is better ordered.

### Cited Findings

#### Online services

| Service | Advertised start [quote] | Tolerance | Time | Source |
|---|---|---|---|---|
| JLCCNC milling, turning, EDM | $5 | ±0.05 mm; ±0.02 mm at best; Ra 0.8 µm | from 3 days | [JLCCNC](https://jlccnc.com/), [limits](https://jlccnc.com/capabilities/cnc-machining-service) |
| JLCCNC prototype subsidy, since 9 November 2026 | $2–7 each, up to 10 parts a month, size limits | ISO 2768-m | – | [JLCCNC](https://jlccnc.com/news/monthly-cnc-prototyping-subsidy) |
| JLCCNC sheet metal | $0.40 | ±0.2 mm | 2 days | [JLCCNC](https://jlccnc.com/) |
| JLC3DP resin (SLA) | $0.30 | ±0.2 mm | – | [JLC3DP](https://jlc3dp.com/) |
| JLC3DP nylon MJF and SLS; filament including PA12-CF | $1 | ±0.3 mm | – | [JLC3DP](https://jlc3dp.com/) |
| JLC3DP binder-jet 316L steel | $5 | ±0.3 mm | 5 days | [JLC3DP](https://jlc3dp.com/) |
| JLC3DP laser-melted 316L or titanium | $8 | ±0.3 mm | – | [JLC3DP](https://jlc3dp.com/) |
| Protolabs injection mould | $1,495 | ±0.08 mm plus resin | from 1 day | [Protolabs](https://www.protolabs.com/services/injection-molding/) |
| Protolabs CNC | no public price | ±0.02 mm | from 4 days | [Protolabs](https://www.protolabs.com/services/cnc-machining/) |
| Protolabs metal printing | no public price | ±0.08 mm on the first inch, then +0.1% | – | [Protolabs](https://www.protolabs.com/services/3d-printing/direct-metal-laser-sintering/) |
| PCBWay CNC | no public price | to ±0.01 mm on request | from 1 day | [PCBWay](https://www.pcbway.com/rapid-prototyping/CNC-Machining/) |

- Prices are moving up: JLCCNC announced a rise on 8 May 2026, citing aluminium up 20% ([JLCCNC](https://jlccnc.com/news/price-adjustment-in-may-2026)).

#### Desktop machines

| Machine | Price [quote] | What the maker claims | Source |
|---|---|---|---|
| Bambu Lab P1S printer | from €349 | – | [Bambu Lab](https://us.store.bambulab.com/products/p1s) |
| Bambu Lab H2D printer | from €1,499 | 350 °C nozzle, 65 °C chamber, 50 µm motion accuracy with an add-on | [Bambu Lab](https://us.store.bambulab.com/products/h2d) |
| Makera Carvera Air mill | $2,299 | – | [Makera](https://www.makera.com/products/carvera) |
| Makera Carvera mill | $5,299 | spindle runout under 0.01 mm | [Makera](https://www.makera.com/products/carvera) |
| xTool MetalFab laser cutter and welder | from $4,699 | 1,200 W cuts 5 mm stainless, 4 mm aluminium; to 0.1 mm | [xTool](https://www.xtool.com/products/xtool-metalfab-laser-welder-and-cnc-cutter) |
| Formlabs Fuse 1+ nylon SLS | from $24,649 | powder $99/kg, down to $45 in bulk | [Formlabs](https://formlabs.com/3d-printers/fuse-1/) |

- Independent accuracy: one gear study found its filament printer stayed within ±0.05 mm [measured] ([PMC9147857](https://pmc.ncbi.nlm.nih.gov/articles/PMC9147857/)).

### Inferences

- **What a small team can make itself today:** housings and brackets in PA-CF; printed cycloidal or planetary reducers for light duty; carbon-tube links; soft aluminium parts on a small mill; hand-wound stators as an experiment; drive boards by order; bonded magnet rotors with a printed jig.
- **What it should order:** bearing seats and airgap parts (CNC), ring gears and cycloidal discs (wire EDM), sheet brackets.
- **What it should not attempt:** flexsplines, ground gears, roller screws, crossed-roller bearings and thin-steel laminations in quantity.
- **Starter shop** [computed]: €1,499 printer + $2,299 mill + about $1,000 of tools and bench supply is roughly $5,000. The $1,000 is an estimate.
- **Own SLS or order?** By Formlabs' own examples a part costs $0.87–10.70 on its machine and $30–47 from a service. At a saving of about $30 a part, $24,649 ÷ 30 = 822 parts pay for the printer [computed from vendor claims]. JLC3DP's $1 starting price moves that number much higher.

### Gaps

- "From" prices are not joint-part prices. A real quote needs an uploaded model, which this task did not allow. No per-gram or per-hour price formula was found on JLC3DP or JLCCNC.
- Xometry's pages refused automated reading, so it is not covered.
- No source reached for desktop wire EDM. No desktop mill accuracy was measured independently.

## 5. How well do 3D-printed gears and actuators last?

### Takeaway

Printed plastic gearboxes work at light load: tens of thousands to about two million cycles when gears stay under about 70 °C. Heat and bearing seats fail before teeth do. No published test shows a printed joint surviving a year of real robot work.

### Cited Findings

#### Whole actuators

- **Berkeley Humanoid Lite** (PLA, cycloidal) costs $188 per large joint with US parts or $157 from China; the robot costs $4,312 or $3,236. Gearbox efficiency is about 90%, worst backlash 0.0229 rad over six units, and stiffness 319 N·m/rad. It ran 60 hours lifting 0.5 kg on a 0.5 m arm; backlash rose slightly and efficiency recovered after an early dip [measured] ([arXiv 2504.17249](https://arxiv.org/html/2504.17249v1)). Its five-joint arm repeated targets with a 3.4 mm standard deviation [measured] ([same paper](https://arxiv.org/html/2504.17249v1)). Peak torque is given as about 20 N·m ([humanoid.guide](https://humanoid.guide/humanoid-actuator-commonality/)).
- **OpenTorque** (2019, nylon planetary, 8:1): 1,150 g and about $150 claimed. Its 80 N·m is marked theoretical. A commenter works out about 40 N·m from the motor maker's rating. The author ran 60 A for three minutes with under 20 °C of rise with a fan [author's test] ([Hackaday.io](https://hackaday.io/project/159404-opentorque-actuator)). No life test is given.
- **PA12-CF cycloidal disc**, printed: failed after 48 min at 32 N·m and 2,000 rpm input. The failure was at the bearing hole, not the teeth. The housing reached 70 °C after 40 min. In samples, 0.2 mm of creep took 30,000 cycles at 70 °C, 5,000 at 90 °C and almost none at 140 °C; at 27 °C it was not reached after 100,000 [measured] ([Applied Sciences, 2026](https://www.mdpi.com/2076-3417/16/6/2866)).
- **ODRI Solo** uses hobby motors, printed shells and a 9:1 belt instead of gears; the quadruped cost about €4,000 in material ([arXiv 1910.00093](https://arxiv.org/abs/1910.00093)).

#### Gears alone

| Material | Test | Life [measured] | Source |
|---|---|---|---|
| PA6/66, printed | module 3, 6 N·m against steel | 0.74–1.96 million cycles; advice: keep under 70 °C | [Machines, 2025](https://mdpi.com/2075-1702/13/1/5) |
| Polycarbonate, printed | same | 75,000–233,000 | [Machines, 2025](https://mdpi.com/2075-1702/13/1/5) |
| igus i180, printed | same | 94,000–131,000 | [Machines, 2025](https://mdpi.com/2075-1702/13/1/5) |
| Nylon with carbon fibre (Onyx), printed | up to 470 W, 2,000 rpm | about 85,000, no failure | [KIT](https://publikationen.bibliothek.kit.edu/1000152178/149572947) |
| PEEK, printed | 0.7 N·m, 400 rpm | cracked at 30,000–60,000 | [KIT](https://publikationen.bibliothek.kit.edu/1000152178/149572947) |
| POM, moulded | literature value | 2 million, no failure | [PMC9147857](https://pmc.ncbi.nlm.nih.gov/articles/PMC9147857/) |
| PETG, printed | 1.5 N·m, 900 rpm | 22–37% longer than PLA or ABS | [PMC9147857](https://pmc.ncbi.nlm.nih.gov/articles/PMC9147857/) |

- **Heat nearby:** winding insulation fails around 130–150 °C, and a joint's continuous torque is about 25–30% of peak [estimate] ([humanoid.guide](https://humanoid.guide/humanoid-actuator-thermal-limits-continuous-torque/)).

### Inferences

- **Berkeley's test was light** [computed]. Its largest gravity load was 0.5 kg × 9.81 × 0.5 m = 2.45 N·m, about 12% of peak torque, for 60 × 3,600 × 0.5 = 108,000 cycles. It shows survival at light load, not at rated load.
- **PA12-CF failed at 48 × 60 × 33 = 95,040 cycles** [computed]. A cycle here is one turn of the input shaft, so at motor speed it is under an hour of running.
- A stiff filament such as PEEK does not help if layers bond badly. PA6/66 beat PC, igus and PEEK in these tests, though loads and machines differed.
- **Design rules** [estimate]: pressed metal sleeves around every bearing; steel pins; heat path from motor to metal, not through the gearbox; gear parts under 60–70 °C; run at no more than about 30% of the torque that breaks a new sample; replace gears on a schedule.

### Gaps

- **Urs et al. 2022** (printed planetary legged actuators) is cited by Berkeley, but the paper was not reached. No figures from it are given here.
- No comparable measured life for resin gears or printed POM was found.
- Berkeley's paper reports no temperatures in its 60-hour test.

## 6. When does making your own beat buying?

### Takeaway

For a standard 60 N·m joint, buying wins below roughly 1,800 units against US retail, and below roughly 33,000 against the Chinese list price. Against that Chinese price the margin is so thin that small errors in our estimate remove it. Build your own early only when no cheap unit fits.

### Cited Findings

- Prices to beat: RS-03, 60 N·m, 880 g, 9:1, at $306 [quote] ([Robotics Center](https://www.roboticscenter.ai/store/product/robstride-03/)), €239.95 ([OpenELAB](https://openelab.io/collections/robstride)), or ¥999 at its 2024 Chinese launch ([36Kr Japan](https://36kr.jp/311153/)).
- Dearer alternatives: CubeMars AK80-9 $479.90, Damiao DM-J8009 $780 [quote] ([Robotics Center](https://roboticscenter.ai/learn/robot-joint-motor-comparison)).
- Parts prices used as anchors: motor $129, driver $19–23, encoder $3, bearings $23 ([arXiv 2504.17249](https://arxiv.org/html/2504.17249v1)); aluminium parts $8.79–40 ([RapidDirect](https://www.rapiddirect.com/blog/cnc-machining-cost/)); dies $15,000–80,000 ([Fictiv](https://www.fictiv.com/articles/robotic-arm-components-manufacturing)).

### Inferences

**Worked example: our own 60 N·m planetary joint.** Every line is an **[estimate]** except where the anchors above apply. Engineering is $10,000 per person-month.

| Cost per joint | A: 1–10, CNC + bought motor | B: 100–1,000, batch CNC | C: about 10,000, die cast and stamped | D: about 1,000,000 a year, automated |
|---|---|---|---|---|
| Motor | $130 | $100 | $55 | $35 |
| Drive board | $20 | $15 | $12 | $9 |
| Encoder | $3 | $3 | $2 | $1 |
| Bearings | $23 | $10 | $5 | $3 |
| Gears | $60 | $35 | $20 | $12 |
| Housing | $100 (5 × $20) | $60 (5 × $12) | $22 (cast $12, machine $10) | $12 |
| Fasteners, grease, leads | $10 | $8 | $5 | $3 |
| Assembly and test | $60 (1.5 h × $40) | $30 (0.75 h) | $10 (0.4 h × $25) | $5 |
| **Total per joint** | **$406** | **$261** | **$131** | **$80** |
| Tooling | $5,000 | $20,000 | $310,000 | $30 million |
| Engineering | $60,000 | $60,000 | $150,000 | $2 million |

Tooling in C: three housing dies at $40,000, one lamination die at $40,000, $50,000 of gear tooling and four test benches at $25,000 = $310,000.

**Cost per joint with everything included** [computed]: $65,406 for one; $6,906 at 10; $1,061 at 100; $341 at 1,000; $177 at 10,000; $112 at 1,000,000.

**Break-even** = (tooling + engineering) ÷ (price to beat − cost per joint) [computed]:

| Price to beat | Route A | Route B | Route C | Route D |
|---|---|---|---|---|
| $780, dear unit | 174 | 154 | 709 | 45,714 |
| $306, US retail | never | 80,000 ÷ 45 = **1,778** | 460,000 ÷ 175 = **2,629** | 141,593 |
| $200, assumed bulk price | never | never | 6,667 | 266,667 |
| $145, China list | never | never | 460,000 ÷ 14 = **32,857** | 492,308 |

- **Sensitivity.** If route C's unit cost is 30% lower ($92), break-even against $145 falls to 8,630. If it is 30% higher ($170), it never comes. The answer against Chinese prices is therefore "unknown until quoted", not 33,000.
- Leaving out engineering time, route B passes $306 at 20,000 ÷ 45 = 444 joints. This is the case for a team that counts its own time as free.
- **Printed instead of bought:** Berkeley's $188 joint gives about 20 N·m. The RS-02 costs $228 in the US, or €166.95 in Europe, for 17 N·m with metal gears. Printing saves little cash; its value is shape, repair and learning.
- **Small servos:** at $17–22 for a ST3215-type servo with gears, encoder and driver, own manufacture cannot win at any volume a small team will see.
- **Decision rule:** buy while the joint is standard. Design your own when it saves mass or parts in the robot (hollow shaft, merged housing, odd shape), or when the nearest bought unit costs over about $500. Move to dies after about 3,000 of a frozen design.

### Gaps

- No volume price list for RobStride, Damiao or Feetech was found; $200 is our assumption.
- Damiao's Chinese price was not found. No published parts bill for a commercial 60 N·m joint was found.
- Routes C and D rest on our estimates and are the weakest numbers in these notes. The $30 million line is not based on a named factory.

## 7. How does design for assembly cut the cost, and who has done it?

### Takeaway

The large savings come from switching machined parts to tooled ones, using few actuator types, and putting motor, gears, drive and sensor in one housing. Assembly labour is already a small share in China, so testing and material are the next targets.

### Cited Findings

- **Figure:** parts that took over a week on a CNC machine now take under 20 seconds in steel tools. It moved to moulding, die casting, metal injection moulding and stamping. Its first line was sized for 12,000 robots a year, with a 100,000-robot goal over four years. Grease dispensing for gearboxes is automated for quality [claim] ([Figure BotQ](https://www.figure.ai/news/botq), [Figure 03](https://www.figure.ai/news/introducing-figure-03)).
- **Unitree:** one housing holds motor, reducer, driver and sensors. It makes core parts itself and sends out board assembly, moulding, machining and casting. Materials are 82% of cost; labour fell from 14% to 8%; plant spending was only about ¥50 million ([36Kr](https://eu.36kr.com/en/p/3945679641902464)).
- **RobStride** (its founder led Xiaomi's CyberGear motor): shells cast in one piece, few standard models, frequent small updates, and the view that cost is set in design ([36Kr interview](https://eu.36kr.com/en/p/3460201869497735), [36Kr Japan](https://36kr.jp/311153/)).
- **Tesla:** 28 body actuators in six designs, which saves tooling and testing ([humanoid.guide](https://humanoid.guide/humanoid-actuator-commonality/)).
- **Automation of joint assembly:** Quanzhibo's 90 s line ([East Money](https://finance.eastmoney.com/a/202605193742085682.html)). Eyou opened what it calls the first automated humanoid joint line in January 2026 [claim] ([humanoid.guide](https://humanoid.guide/eyou-launches-automated-humanoid-robot-joint-production-line/)). Figure plans to have its robots build robots; that is a plan, not a result ([Figure BotQ](https://www.figure.ai/news/botq)).
- **Share of the robot:** joints are over half of hardware cost [claim] ([East Money](https://finance.eastmoney.com/a/202605193742085682.html)).

### Inferences

- **Commonality** [computed]. Six designs at $310,000 of tooling each is $1.86 million; 28 different ones would be $8.68 million.
- **Order of work for a small team:** (1) two actuator sizes for the whole robot; (2) one housing for motor, gears, bearings and drive; (3) one bearing that carries the output, with no second support; (4) all screws from one side and one size; (5) encoder magnet on the rotor and chip on the drive board, so no cable; (6) an automatic test from the first ten units, with results stored by serial number.
- **Robots making robots.** The steps that suit it first are screwdriving, greasing, loading test benches and moving trays. Winding, magnet bonding, press fits and grinding already have dedicated machines that a general robot will not beat [estimate].
- **Where a machined design pays for itself:** at under 1,000 joints a year, merging five housing parts into three saves about 2 × $12 = $24 a joint with no tooling at all [computed from route B].

### Gaps

- No before-and-after part count from Tesla, Unitree, Figure or Xiaomi was found.
- No independent audit of automation rates or yield. Figures for Quanzhibo, Eyou and Figure are their own.
- **Search limits:** the shared web-search allowance ran out during this work. Searches on JLC3DP pricing formulas, brushless motor price history and Unitree and AgiBot automation were refused. Later pages were opened only by known address.
- **Pages that refused reading:** Xometry, ARK, Gasgoo, NBER, eScholarship, CustomPartNet and MIT's thesis archive (which asks for a human check).
