# Many, small, modular, self-building, self-repairing: which of these is more than a demonstration?

**Short answer.** Three things here earn their keep today: large fleets steered from one computer, printers that print parts for more printers, and tools or limbs that swap quickly. One more is proven in the lab and fits Demiurge well: **a robot that notices it has changed and adapts within a minute or two**. Swarms without central control, robots that rearrange their own bodies, robots that copy themselves, and robots inside the human body are still demonstrations.

**Labels.** *Builders' test* means tested by the people who made it. *Maker's claim* means a company or press statement. *Computed* means worked out here. Links to ebi.ac.uk open the paper's free text or abstract as served by Europe PMC.

## 1. What changes when a robot gets ten times smaller or larger?

### Takeaway

Smaller robots are stronger for their weight, survive falls and turn faster. They also waste more energy, need faster control, and below a few millimetres they live in a world of stickiness and drag where ordinary designs fail. Nothing about size makes a problem go away: it swaps one problem for another.

### Cited Findings

- **Halving a legged robot was measured.** Harvard's HAMR-Jr is 22.5 mm long and weighs 0.32 g, against 45.1 mm and 1.41 g for its parent. Theory said top speed should stay about the same (1.06 times). It fell to 0.66 times: 313 against 478 mm/s. The least energy per weight and distance rose from 7.4 to 33.8 — [builders' test](https://arxiv.org/pdf/2003.03337)
- The authors blame foot slip: with so little weight on the feet, the small robot loses its grip — [same paper](https://arxiv.org/pdf/2003.03337)
- **Halving a drone was measured too.** Turning acceleration rises as 1/L or 1/L², depending on the assumption. A 73 g drone settled its tilt in under 0.2 s, twice as fast as a 500 g one, but flew for only about 11 minutes — [builders' test](http://www.roboticsproceedings.org/rss08/p28.pdf)
- **At the size of a cell, surface forces rule.** Weight and inertia follow volume, drag follows surface: "pushing on water is like pushing through tar". The smallest programmable robot measures 200 × 300 × 50 micrometres, lives on 75 nanowatts, and swims up to one body length per second — [University of Pennsylvania, makers' statement](https://blog.seas.upenn.edu/penn-and-umich-create-worlds-smallest-programmable-autonomous-robots/)

### Inferences

All computed here, for robots of the same shape and material. L is length, g is gravity (9.81 m/s²).

| Quantity | Formula | 10 times smaller | 10 times larger |
|---|---|---|---|
| Weight | L³ | 1/1000 | 1000 |
| Strength of a leg or tendon | L² | 1/100 | 100 |
| **Strength against weight** | 1/L | **10 times better** | **10 times worse** |
| Motor torque with the same heat per surface, against torque needed | L^3.5 / L⁴ | 3.2 times better | 3.2 times worse |
| Share of motor power lost as heat when walking | 1/√L | 3.2 times worse | 3.2 times better |
| Natural walking speed | √(gL) | 1 m leg: 3.1 m/s. 0.1 m leg: 1.0 m/s | 10 m leg: 9.9 m/s |
| Time to fall its own height | √(2L/g) | 1 m: 0.45 s. 0.1 m: 0.14 s | 10 m: 1.4 s |
| Fall energy per kilogram | gL | 1/10 | 10 |

- **Control.** A robot a tenth the size falls 3.2 times faster, so its control loop must be about 3.2 times faster. A one-metre robot has 0.45 s, a one-centimetre robot 0.045 s.
- **Stickiness overtakes weight at about 4 mm.** A water film pulls with up to 4 × 0.072 N/m × L on a cube's edge. The cube weighs 2,000 kg/m³ × L³ × g. The two are equal at 3.8 mm. At 1 cm the film is 15% of the weight, at 1 mm it is 15 times the weight. This is an upper limit for a fully wet edge.
- **Range.** With a quarter of the mass as a 200 Wh/kg battery, range is 18.3 km divided by the energy figure above. That gives 18 km at a figure of 1, 2.5 km at 7.4 and 0.54 km at 33.8. Tiny batteries are worse than 200 Wh/kg, so real numbers are lower.
- **Drones show theory failing.** The formula says hover power per kilogram should fall for smaller drones. The paper's figures give 200 W/kg at 2 kg, 150 W/kg at 0.5 kg and about 205 W/kg at 73 g. The gain disappears in small, inefficient propellers and motors.
- **Pulling a magnetic capsule through fluid gets harder with the square of size**: speed = M × d² × field gradient / (18 × viscosity). With 30 kA/m and 0.5 T/m, a 0.2 mm bead moves about 33 mm/s, a 0.02 mm bead 0.33 mm/s. That favours larger capsules, or many beads together.
- **For Demiurge:** a robot of about 0.3 to 0.5 m is the comfortable zone. It is strong for its weight, cheap to drop, and still far above the sticky range. A result won at that size does not carry over to a 1.7 m robot without redoing the sums.

### Gaps

- We found no clean measurement of the same walking robot built ten times apart in size. The two studies above cover a factor of about two.

## 2. Is the warehouse fleet the only swarm that pays?

### Takeaway

Fleets pay, swarms don't. Every paying system we found is planned or supervised centrally, or consists of single machines that merely work near each other. The case for local control (no single point of failure) is real, but we found no paying use of it.

### Cited Findings

- **Largest lab swarm: 1,024 Kilobots.** They received one infrared command, then formed a star or the letter K by talking only to neighbours, and corrected jams and strays among themselves — [Harvard, builders' statement](https://seas.harvard.edu/news/2014/08/self-organizing-thousand-robot-swarm). Parts cost [under $15 per robot](https://en.wikipedia.org/wiki/Kilobot). They moved themselves about; they did no work.
- **Largest warehouse fleet: Amazon**, with one million robots in more than 300 sites. A new model is said to cut travel time by 10% — [maker's claim](https://www.aboutamazon.com/news/operations/amazon-million-robots-ai-foundation-model). Amazon's own paper says the tasks come from "a centralized coordinator", and that queues and deadlocks are the hard part. The model learned from about 5 million robot-hours — [DeepFleet paper](https://arxiv.org/pdf/2508.08574)
- Amazon paid [about $775 million for the maker, Kiva, in 2012](https://en.wikipedia.org/wiki/Amazon_Robotics). The robots read barcodes on a floor kept free for them (same page).
- **Drone shows:** 22,580 drones from one computer in February 2026 ([list of verified records](https://www.droneranker.com/largest-drone-show-world-record-2026/)) and 33,615 from several computers in May 2026 ([trade site](https://www.illuminatedrones.com/post/what-is-the-world-s-biggest-drone-show)). Each drone follows a [path programmed beforehand](https://en.wikipedia.org/wiki/Drone_display).
- One missing path file made drones collide at a 500-drone show in Florida in December 2024. One hit a seven-year-old boy, who needed heart surgery — [Wikipedia, citing news reports](https://en.wikipedia.org/wiki/Drone_display)
- A 2020 survey of the field found that companies often say "swarm" but use central control, and that the step to industry "has not been mastered" — [Frontiers survey](https://www.frontiersin.org/articles/10.3389/frobt.2020.00036/full). Another says swarms remain "demonstration platforms in carefully controlled laboratory environments" — [Frontiers](https://www.frontiersin.org/articles/10.3389/frobt.2020.00083/full)
- **Farming is the best counter-example.** SwarmFarm says about 300 of its robots work in Australia, with over 700,000 engine hours. The reporter found that its area figures contradict each other — [press check of maker's claims](https://news.sulat.com/2026/12/03/swarmfarm-robotics/). One farmer ran two robots for about 7,500 hours each over five years, with one hour of labour a day, and puts his running costs about 70% lower. That is his own estimate — [user report](https://www.arablewire.com/articles/7-500-hours-in-farmer-rates-swarmbot-5-after-five-years-949bcb59)

### Inferences

- **Averages (computed):** one million robots over 300 sites is about 3,300 per site. SwarmFarm's figures give about 2,300 hours per robot.
- SwarmFarm sells robots that work alone, one or two per farm. It is proof for *simple autonomous machines in an open field*, not for swarm control.
- **Many robots multiply failures.** If each works 99.9% of the time in a show, 1,000 robots all succeed only 37% of the time, and a show of 22,580 loses about 23 (computed). A swarm therefore needs either cheap, harmless failures or very reliable members. In a home neither is given.
- What these successes share is not the number of robots. The task is one movement, the ground is prepared, and failure is cheap. They avoid the general problem Demiurge wants to solve.

### Gaps

- We didn't research military drones, where local control may matter most because radio gets jammed.
- We found no paid deployment that measured central against local control side by side.

## 3. Why did modular and shape-changing robots never pay?

### Takeaway

The joint between modules is the problem. It must be strong, light, cheap, precise and removable at once, and every module carries several. Swappable tools and limbs keep the benefit (one strong connection, used rarely) and drop the cost.

### Cited Findings

- In 2005 the researcher Kasper Stoy called modular robots "(1) useless, (2) expensive and (3) they break all the time". Other researchers wrote in 2015 that this "still largely holds true" — [Soldercubes paper](https://fab.cba.mit.edu/classes/865.18/discrete/micro/solder_cubes.pdf)
- A 2023 review still found "poor load and self-mass ratios", weak connections, and most designs without validation in real use — [Actuators review](https://www.mdpi.com/2076-0825/12/9/361)
- **Price per module** in lab batches: M-Blocks $260, SMORES $300, Molecubes $349. The largest batch of a self-rearranging system by 2015 was 100 modules (ATRON). The one that sold, 50,026 modules by 2013, was Cubelets, a toy that children plug together by hand — [same paper](https://fab.cba.mit.edu/classes/865.18/discrete/micro/solder_cubes.pdf)
- The newest shape-planning study (December 2026) completed 167 of 180 missions, **all in simulation**. Its modules can dock only where a fixed outside camera sees them — [arXiv](https://arxiv.org/pdf/2612.09241)

| Connection | Strength | Can release itself? | Evidence |
|---|---|---|---|
| Switchable magnets, 2025 | 14.6 N in contact, 7.7 N with a 0.1 mm gap, 2.3 N at 1 mm. Docked at 59% of tested offsets when straight, 45% when tilted 20° | Yes | [Builders' test](https://arxiv.org/pdf/2508.16008) |
| SMORES-EP magnets | Up to 90 N per pair on an 80 mm module. Needs outside cameras and a central computer | Yes | [Builders' figure](https://arxiv.org/pdf/2104.00800) |
| Self-soldering | 173 N on average, spread 46 N, 20 tests. Lasts 220 connections on average | Yes | [Builders' test](https://fab.cba.mit.edu/classes/865.18/discrete/micro/solder_cubes.pdf) |
| Six M4 screws, Northwestern legs | 150 N·m and 3,500 N | **No, a person does it** | [Builders' test](https://arxiv.org/pdf/2505.00784) |
| Factory tool changer, ATI QC-11 | 16 kg payload, 20 N·m, repeats within 0.01 mm, weighs 245 g | Yes, with compressed air | [Maker's data, converted](https://www.ati-ia.com/products/toolchanger/QC.aspx?ID=QC-11) |

- **The best modular robot of 2026 gave up self-rearranging.** Northwestern's robots join up to five one-motor legs, each with its own battery and computer. They run on grass and brick. The authors say they "cannot yet" add modules or repair themselves — [preprint](https://arxiv.org/pdf/2505.00784)
- Boston Dynamics says any limb of its new Atlas can be replaced in the field in under five minutes — [maker's claim](https://bostondynamics.com/blog/enterprise-robotics-redefined/)
- A printed tool changer from Japan tolerates 20° and 7 mm of misalignment, five of five tries each — [builders' test](https://arxiv.org/pdf/2603.04760)

### Inferences

- **Why magnets lose (computed).** 90 N acting 40 mm from the edge resists about 3.6 N·m of bending. That is under 1 kg held 0.4 m out. The six screws hold about 40 times more. A robot arm of useful size needs [20 N·m or more at the shoulder](../../reports/Robot%20actuation%20and%20automation.md).
- **The deeper reason is economic.** A module must contain everything for every role, so each one is mediocre and expensive in all of them. The promised savings of mass production never came, because nobody had a job that needed the shape to change often. Changing the *tool* covers most of that need.
- Modularity does pay when it serves people: repair, spare parts, trying designs. That is worth copying.

### Gaps

- We found no independent test of a modular robot against a fixed robot of the same price on the same job, and no measured mean time between failures for PolyBot, M-TRAN or their successors.

## 4. Machines that make machines: how much of a robot can be made and assembled today?

### Takeaway

A desktop printer can make about half of a small arm by weight and by number of parts (without screws), but only about 5% of its cost. That half hasn't grown since 2010. The parts that block it are motors, magnets, chips, bearings and cables. Assembly by robot works for some steps, but not reliably from end to end.

### Cited Findings

**The idea**
- Von Neumann (1948 to 1949) imagined a machine that builds its copy from a "sea" of spare parts — [Wikipedia](https://en.wikipedia.org/wiki/Self-replicating_machine)
- NASA's 1980 summer study sketched a 100-ton lunar seed factory that copies itself in a year. It called 90 to 96% self-supply plausible and the rest "vitamin parts": chips, ball bearings, precision instruments. The last few percent would cost 10 to 1,000 times more raw material. The authors call their numbers "crude estimates" — [study text](https://space.nss.org/wp-content/uploads/1982-Self-Replicating-Lunar-Factory.pdf)

**Printers**
- RepRap, the self-copying printer, made 48% of its own parts, not counting screws, nuts and washers. **Counting them, it was 13%.** The share didn't change from the first version to the second — [project paper, 2011](https://fab.cba.mit.edu/classes/865.18/replication/Jones.pdf). The project's site now says [70%](https://reprap.org/wiki/About), with no count shown.
- Its commercial heir, Prusa, runs 700+ printers that print parts for new printers. One printer makes a full set of plastic parts in 27 hours — [maker's claim](https://www.prusa3d.com/page/about-us_77/)

**Factories**
- The famous "lights-out" Fanuc factory (50 robots a day, up to 30 days unattended) comes from a [2003 magazine article](https://web.archive.org/web/20091123213549/http://money.cnn.com/magazines/business2/business2_archive/2003/06/01/343371/index.htm). Fanuc's own page today claims long unmanned running for *machining* parts, and full automation for servo amplifiers. For two of its machines it describes heavy parts "assembled jointly by workers and collaborative robots" — [Fanuc](https://www.fanuc.co.jp/en/profile/production/factory1.html)
- Figure promised in 2025 that its humanoids would help build humanoids [that same year](https://www.figure.ai/news/botq). We found no published share.
- In December 2026 X-Humanoid in Beijing showed wheeled robots fitting chips, screws and a battery into humanoids. It has published no cycle times or success rates, and the parts arrived finished — [trade press](https://www.humanoidsdaily.com/news/x-humanoid-tianyi-robots-assemble-tiangong-3-0-tianyi-3-0-launch)
- A visit in November 2026 found that Unitree, one of the largest makers, still assembles its robots mostly by hand — [trade press](https://www.humanoidsdaily.com/features/humanoid-robotics-physical-ai-2026-year-in-review)

**Robots assembling things, measured**
- MIT's two-arm system assembled seven unseen products from their drawings. 80% of single steps worked. **Whole products without help: 15%.** With one intervention 81%, with two 95%. Three runs per product — [builders' test](https://arxiv.org/pdf/2506.05168)
- In December 2026 AI coding agents practised recovering from failed fits in simulation, fed by real failures. On the real robot, gear insertion worked 8 of 10 times and a cover 10 of 10, against 2 and 1 of 10 for the best rival — [builders' test](https://arxiv.org/pdf/2612.18043)
- MIT's blocks that build robots out of blocks: the parts are real, but the self-copying was shown [in simulation](https://www.nature.com/articles/s44172-022-00034-3), steered centrally. A real arm did build stools and shelves from 40 magnetic blocks in [about five minutes](https://arxiv.org/pdf/2409.18390).
- A company shows an arm assembling an SO-101 arm, [in simulation only](https://tezjn.com/).

**Printed whole**
- A six-legged robot walks off the printer after someone attaches a gas cartridge. It costs about $20 and ran three days on steady air — [university statement](https://today.ucsd.edu/story/these-electronics-free-robots-can-walk-right-off-the-3d-printer)
- MIT printed a linear motor in about three hours for about $0.50 of material. Its magnets still had to be magnetised afterwards, and a rotating version is future work — [MIT, makers' statement](https://news.mit.edu/2026/3d-printing-platform-rapidly-produces-complex-electric-machines-0218)
- Another group printed rotating motors, bearings included, except for the magnets. Best efficiency was 28.2% — [abstract, builders' test](https://api.crossref.org/works/10.1002/admt.70994)

### Inferences

**Our own count for the SO-101 follower arm** (computed from its [parts list](https://raw.githubusercontent.com/TheRobotStudio/SO-ARM100/main/README.md), [assembly guide](https://huggingface.co/docs/lerobot/so101), [model file](https://raw.githubusercontent.com/TheRobotStudio/SO-ARM100/main/Simulation/SO101/so101_new_calib.urdf) and the [servo's 55 g](https://www.dfrobot.com/product-2962.html)):

| Measure | Printed share | Sum |
|---|---|---|
| Parts, without screws | 50% | 11 printed, 11 bought (6 servos, board, power supply, cable set, 2 clamps) |
| Parts, with screws | 11% | 74 more screws: 24 small, 50 larger |
| Weight | about 48% | 632 g in the model file, less 6 × 55 g of servos |
| Cost | about 5% | 0.30 kg of plastic at an assumed $20/kg, of $122 |

- That is almost exactly RepRap's 48% and 13%. **Fifteen years of better printers didn't move the share**, because the missing half isn't a matter of shape. It is copper, magnets, silicon and steel.
- **Reliability blocks the assembly half too.** To place 74 screws with an even chance of no mistake, each must work 99.1% of the time. For 90% it takes 99.86%. The best general system above manages 80% per step.
- So the cheapest route isn't a cleverer robot but a robot *designed to be assembled by a robot*: snap-fits and one direction of assembly instead of 74 screws.
- The 28% motor shows why printing motors isn't worth it yet: it turns nearly three quarters of its power into heat.

### Gaps

- The paper on MIT's motor was blocked to us, so the claim that it matches similar motors is unchecked. The abstract on the rotating motors gives a torque of "7.62" with its unit missing.
- We found no factory that publishes what share of a robot's assembly is done by robots.

## 5. Very small robots and living ones: measured, hyped, or in patients?

### Takeaway

Steering magnetic capsules works in pigs and sheep. No published human data exist. Living-cell robots are biology experiments, and DNA machines are drug-delivery chemistry. None is a way to general robotics.

### Cited Findings

| Kind | Best measured result | Where it stands |
|---|---|---|
| Magnetic capsule, ETH Zurich | Right place in over 95% of cases **in vessel models**. All steering methods shown in pigs, and steering in a sheep's brain fluid — [university statement](https://ethz.ch/en/news-and-events/eth-news/news/2025/11/microrobots-finding-their-way.html) | Human trials were "the next goal" in November 2025 |
| Whole field | "So far, no human data was shown with milli/microrobots" — [review, February 2026](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13247406/fullTextXML) | Before first use in people |
| Magnetically steered pill camera | 43 registered studies, one planned for 10,000 people — [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=%22magnetically%20controlled%20capsule%22&countTotal=true) | In patients. A swallowed camera moved by an outside magnet |
| Brain biopsy robot, 1.8 mm, Robeauté | Tested in sheep — [press](https://www.futura-sciences.com/en/a-french-start-up-built-a-robot-smaller-than-a-grain-of-rice-to-travel-through-the-brain-tested-in-sheep-it-enters-through-a-1-millimeter-opening-to-sample-tumors_903909/) | Human trial announced for 2026. We couldn't confirm a start |
| DNA "nanorobot" | Shrank tumours in mice, safe in small pigs, 2018 — [abstract](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1038/nbt.4071%22&format=json&resultType=core) | No registered trial found eight years later |
| Xenobots (clumps of frog cells) | Push loose frog cells into new clumps. 1.2 rounds on average, 3 with a computer-designed shape, 4 at most, then it stops — [paper](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8670470/fullTextXML) | Petri dish |
| Muscle-driven crawler | 6.2 mm/s on average with bullfrog muscle, in liquid, 2026 — [abstract](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1177/21695172261421859%22&format=json&resultType=core) | Lab. An earlier muscle joint lasted [about a week](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1126/scirobotics.aat4440%22&format=json&resultType=core) |
| Insect-size flyer, 1.29 g | 30-second flight with its own sensors and computer, November 2026 — [abstract](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1126/scirobotics.aeg6618%22&format=json&resultType=core) | Lab. Carrying its own power is named as a next step |

- A search of ClinicalTrials.gov on 31 December 2026 for ["microrobot"](https://clinicaltrials.gov/api/v2/studies?query.term=%22microrobot%22&countTotal=true), "nanorobot", "DNA origami" and "xenobot" returned zero studies each.

### Inferences

- "Xenobots replicate" is true in a narrow sense. The parts they gather are living cells that would form tissue anyway, and people supply new cells and dishes every round.
- The intelligence of medical microrobots sits outside the body, in a magnet system built for the operating room and in X-ray imaging. They are a precise tool more than a robot.

### Gaps

- Word searches in one registry miss trials under other names or in other countries. A first human use in late 2026 could have escaped us.

## 6. Self-repair and coping with damage: what is real?

### Takeaway

Coping is real, healing is not yet useful. Robots have found a new way to walk about a minute after losing a leg, in hundreds of physical trials. Materials that close their own cuts exist, but need heat or days, and don't fix motors or wires.

### Cited Findings

- **The strongest result is still from 2015.** A six-legged robot with four kinds of leg damage found a working gait in a median of 66 seconds and 8 tries. It walked at over 0.15 m/s, against about 0.04 m/s with its old gait. The main experiment had 240 runs on the real robot, 160 of them with damage. A flat eight-joint arm that only had to reach a target coped with 14 kinds of joint damage in under two minutes and fewer than 10 tries (15 real runs each) — [builders' test](https://arxiv.org/pdf/1407.3501)
- **Its trick:** compute about 13,000 different gaits beforehand for the intact robot, then use a handful of real tries to find which still work (same paper).
- A follow-up works without anyone resetting the robot between tries. In simulation it recovered 52 to 80% of a six-legged robot's ability (50 runs per case). On the real robot with one leg removed, learning cut the steps needed to reach a target from 28 to 13, or from 25 to 18 with an obstacle (5 runs each) — [builders' test](https://arxiv.org/pdf/1610.04213)
- In 2025 a single learned program from Skild AI walked on three legs 2 to 3 seconds after a knee was locked. After its lower legs were cut off, it walked on its knees within tens of seconds, though it had never trained for either. The real-robot part gives examples, not counts — [makers' test](https://arxiv.org/pdf/2509.23745)
- Northwestern's modular robots kept moving with modules cut off, including combinations not seen in training — [builders' test](https://arxiv.org/pdf/2505.00784)
- **Self-healing rubber:** cuts up to 9.5 mm healed at 80 °C in more than 24 hours. With a built-in heater at 90 °C it took 15 minutes, at room temperature 14 days — [figures collected in a 2025 paper](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12786329/fullTextXML)
- "Few existing robots" can carry out most steps of healing (notice, clean, close, heal, check) on their own — [2025 review](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12370171/fullTextXML)
- **Growing by adding parts:** Columbia's magnetic rods joined into a pyramid that moved 66.5% faster *down a 10° slope* after picking up one more rod. A person steered with a keyboard. The first pyramid took 37 attempts of adjusting the setup and practising. With another robot's help, 3 of 10 worked after the final change. Each rod costs over $200 in material — [builders' test](https://arxiv.org/pdf/2411.11192)

### Inferences

- **Damage is just an unannounced new body.** The skill of coping with a locked joint is the skill Demiurge needs at rung 6 (another body), and a locked joint costs nothing.
- The 2015 method matches Demiurge's own: predict from a model, act, measure, correct. What it lacks is an honest statement beforehand of how likely the new gait is to work.
- For real machines, swapping a limb in five minutes beats healing it in a day.

### Gaps

- We found no field data on robots that kept a paying job after adapting to damage, and none of these studies scored its own forecast of success after the damage.

## 7. What could a small team with printers and AI agents do here?

### Takeaway

Use printing and quick swaps as habits, treat damage as a free test of adaptation, and possibly keep an honest public count of how much of a robot a robot can assemble. Don't build swarms, shape-changers or micro robots.

### Cited Findings

- The base costs little: [about $122 in parts](https://raw.githubusercontent.com/TheRobotStudio/SO-ARM100/main/README.md) for an SO-101 working arm.
- AI coding agents can already improve assembly programs from real failures: [8 and 10 of 10](https://arxiv.org/pdf/2612.18043), two tasks, builders' test.
- Printed quick-change couplings with wide tolerance [exist to copy](https://arxiv.org/pdf/2603.04760).

### Inferences

| Idea | Cost (estimate) | Worth it? |
|---|---|---|
| **Broken-joint test** on the rung 4 arm | Almost nothing beyond the arm | Yes, see the verdict |
| **Design for a robot's hands:** rebuild one arm joint so a second arm can assemble it without screws, and publish human touches per joint | $250 to $400 for two arms, plus plastic | Later, after rung 4. Interesting because nobody publishes that number |
| Spare limbs and tools on one coupling | $20 to $50 | Yes, as a habit |
| 20 cheap robots cooperating | $300 to $2,500 | No. It adds reliability problems before one robot is reliable |
| Self-rearranging modules | $200 to $350 each | No |
| Micro robots | Clean room or magnet system | No |

### Gaps

- We don't know how much play or lost stiffness a printed quick-change coupling adds on a small arm. It would have to be measured on rung 2's rig.

## Verdict for Demiurge

1. **What it gives that the others don't.** It treats the body as something that can change during the job. A robot that detects its own change and re-plans gets repair, new tools and new bodies from one ability.
2. **Best proof in the real world.** Two, of different kinds. In the lab: 160 runs on a damaged real six-legged robot, with a median of 66 seconds and 8 tries to walk again — [builders' own test](https://arxiv.org/pdf/1407.3501). In use: one million centrally steered warehouse robots — [maker's claim](https://www.aboutamazon.com/news/operations/amazon-million-robots-ai-foundation-model). We found no independent repeat of the first.
3. **Where it breaks.** At connections and at long chains of steps. Self-soldering joints last 220 connections on average ([test](https://fab.cba.mit.edu/classes/865.18/discrete/micro/solder_cubes.pdf)). Robot assembly works in 80% of steps but 15% of whole products ([test](https://arxiv.org/pdf/2506.05168)).
4. **What it costs.** (a) Leaders: Amazon paid about [$775 million](https://en.wikipedia.org/wiki/Amazon_Robotics) for its start. SwarmFarm raised [A$46.5 million](https://news.sulat.com/2026/12/03/swarmfarm-robotics/) (three rounds, added here). Lab modules cost $200 to $350 each. (b) A small team: one $122 arm, one printer, and days of agent time for the damage test. No large computing, since the 2015 method needs simulation once per body.
5. **What a small team could do that large labs neglect.** Two things. First, commit a chance of success *before and after* a robot is changed, and score it: we found no study that does. Second, publish how many human touches a robot-assembled joint needs. The factories showing "robots building robots" don't say.
6. **The smallest experiment: the broken-joint test.** About $150 to $250 and two weeks, on one SO-101.
   - Run a known pick-and-place task 20 times, intact.
   - Lock one joint in software at an angle drawn by lot. Do this for three different joints. Don't tell the program.
   - The system gets at most 10 free movements and five minutes. It must name what changed, commit a chance of success, then make 20 tries. "I can't do this any more" is a valid and scorable answer.
   - Compare with the unchanged program (floor) and one that is told the fault (ceiling).
   - **Drop it if** over the 60 tries it recovers less than half the gap between floor and ceiling, or if its forecasts score no better than simply repeating the intact success rate.
7. **Borrow.** Take damage adaptation, printed parts and quick-swap tools into the existing ladder, and leave swarms, shape-changers, self-copying and micro robots alone. They make the hard problem (one robot doing one new task reliably) harder, not easier. Confidence: high for leaving those out, medium that the damage test will pay off, because the proof so far is walking and plain reaching, not picking things up.
