# Cut the load, then choose gears

Neither quasi-direct drive nor harmonic drive is best. **Low gearing wins where a joint gets hit or must feel what it touches. Harmonic gearing wins where a joint must hold still and place things accurately, and it needs a force sensor behind it to be gentle.** Between the two lies a cheap middle that suits most loaded arm joints: planetary gears of about 16:1 to 50:1. The gear ratio itself gives no free gain, because it only swaps heat for felt weight. What improves both is less torque to hold: a lighter arm, motors near the base, or a spring that carries the weight. On a fixed arm the motors are not even the main limit. A person steering a robot arm finishes 95.6% of everyday table tasks, while the programs tested on it finish 37 to 81% (measured by a third party, [PhAIL paper](https://arxiv.org/abs/2612.16633)). So Demiurge should buy its joints, build the test rig, and first measure how well it can predict one joint.

**The words.** A *quasi-direct drive* is a wide motor behind a small gear of about 10:1 or less. A *harmonic drive*, also called a strain wave gear, uses a thin steel cup that flexes inside a toothed ring and gears down 30:1 to 160:1 in one step. A *planetary gear* has a small central gear that turns several others inside a ring. *Torque* is twisting force. One newton-metre (N·m) holds about 100 g at the end of a 1 m stick.

**The labels.** *Measured* means tested by someone other than the maker. *Builders' test* means tested by the people who made it. *Maker's claim*, *computed* and *estimate* mean what they say.

| Joint or job | Drive | Why | Confidence |
|---|---|---|---|
| First experiments, light table arm | Bought hobby servo, about 345:1 | Cheapest. One such arm picked up a ball in [37 of 40 tries](https://arxiv.org/abs/2610.37170) | High |
| Shoulder that carries a load | Planetary, 16:1 to 50:1, or an oversized low-ratio unit, plus a spring | Heat decides. Near the base, motor weight matters less | Medium |
| Elbow | Planetary, about 36:1 to 48:1 | The shoulder has to carry this motor. [OpenArm](https://docs.openarm.dev/1.0/hardware/specifications/motor/) uses 40:1 here | Medium |
| Wrist of a cheap arm | Planetary, about 10:1 | Small loads, easy to push by hand | Medium |
| Accurate arm that never gets hit | Harmonic, plus a torque sensor if it touches things | No play. Standard in shop-floor arms that work near people | High |
| Legs that walk, run and fall | Planetary, 6:1 to about 22:1 | Impact, and force can be read from motor current | High for "low", medium for the number |
| Legs that lift heavy loads all day | Open | Makers disagree and nobody publishes life data | Low |
| Gripper | Low ratio to react, screw or brake to clamp for minutes | One drive can't do both | Medium |
| Hand with many fingers | Open, so buy | No layout has won | Low |

## A gear only swaps heat for felt weight

A motor makes torque by magnetic pull across a thin gap, times the radius of that gap ([MIT course notes](https://www.ocw.mit.edu/courses/6-685-electric-machines-fall-2013/06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1.pdf)). Heat limits the pull. So more torque mostly means a wider motor.

A loaded motor heats up even when it stands still. Holding 40 N·m without gears would take a 1 kg motor about 2,100 W. Behind a 10:1 gear it takes about 21 W (computed, [note 01](../research_notes/Robot%20actuation%20and%20automation/01_motor_physics.md)). That is why robots need gears. The price is that anyone pushing the joint also has to spin the rotor, the part of the motor that turns. This **felt inertia** grows with the ratio squared ([MIT Cheetah paper](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)).

Put the two together and the ratio disappears ([note 12](../research_notes/Robot%20actuation%20and%20automation/12_own_calculation.md)):

> **heat x felt inertia = (J/Km²) x torque²**

J says how hard the rotor is to spin up. Km, the motor constant, says how much torque the motor gives for its heat. **The ratio is a slider between hot and heavy, and no position on it is better than another.** Only a better motor or less torque helps, and torque counts squared.

Data from one maker fit this. Across 25 geared motors from 6:1 to 64:1, the heat for holding 10 N·m differs about 1,000 times and felt inertia about 400 times. Their product differs only about 4 times (computed from maker's figures, [note 12](../research_notes/Robot%20actuation%20and%20automation/12_own_calculation.md)).

![Heat against felt inertia for 25 geared motors. All lie in one diagonal band.](gearing.svg)

**What the formula leaves out is the real case for low gears:** shock, speed, fewer parts, and to some degree friction. Friction hides light touches. Four 9:1 units needed 2 to 9% of their rated torque to start turning, and three of them only 1 to 2% once moving (measured by [TU Darmstadt](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6720369c-1ee4-45f1-a18c-cf3c1f4a25c6/content) and [ActuBench](https://github.com/orribbie/ActuBench), shares computed here). A 100:1 harmonic gear can need up to 11%, typically half that, and its motor's own drag comes on top ([maker's claim](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf)). So the gap is smaller than often said. In a collision test, a 5:1 arm hit like 0.83 kg with a peak of 124 N, and a highly geared arm like 3.3 kg with 208 N ([builders' test](https://arxiv.org/pdf/2609.19194)). Felt mass fell four times, but the blow only 1.7 times.

**What low gears cost is heat.** A popular 9:1 unit is sold as 120 N·m. Held still, it gives that for one second, and 28.5 N·m without a time limit ([maker's test on a large aluminium plate](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS04/RS04User%20Manual261223.pdf)). Choose a joint by its hold-still figure. If none is given, a quarter of the peak is a fair first guess (estimate).

**The strongest lever is the load itself.** An arm with 2 kg at 0.6 m needs 20.6 N·m at the shoulder. A spring that carries the arm and half the load leaves 5.9 N·m. Heat times felt inertia then falls about 12 times, for any gear (computed, [note 12](../research_notes/Robot%20actuation%20and%20automation/12_own_calculation.md)). In small prototypes, springs removed about 50 to over 90% of the holding torque ([builders' test](https://t2r2.star.titech.ac.jp/rrws/file/CTT100605181/ATD100000413/)). A spring can't follow an unknown load, and it pulls the wrong way if the base tilts. It suits fixed arms better than walkers.

## Planetary gears win on price, harmonic on precision

| Gear | Good at | Bad at | Numbers |
|---|---|---|---|
| Planetary | Price, shock, low friction | Some play | About 90 to 95% efficient, 4 to 11 arcminutes of play ([maker](https://cdn.automationdirect.com/static/specs/suregearservogb-il.pdf), [review](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full)) |
| Harmonic | No play, small, high ratio | Friction, shock, price | Teeth jump at about 6.5 times rated torque ([maker](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf)) |
| Cycloidal: a lobed disc wobbles in a ring of pins | Shock, stiffness, almost no play | Friction | Tight versions need 26 to 27% of rated torque to push back ([maker, share computed](https://www.spinea.com/en/products/twinspin/t-series)) |
| Cable or rope drive | Low friction, no play, easy to build | Limited travel, rope wear | 95 to 96% efficient ([builders' test](https://www.osti.gov/pages/servlets/purl/1340266)) |
| Worm: a screw turns a wheel | Cheap, may hold itself | Wastes most of the power | 30 to 60% efficient ([maker](https://khkgears.net/new/worm_gear.html)) |

One arcminute is a sixtieth of a degree, or 0.17 mm at 0.6 m.

Two warnings change the usual picture. First, harmonic drives look light because catalogues list bare gears. One size weighs 0.28 kg bare and 1.2 kg in a closed box ([note 03](../research_notes/Robot%20actuation%20and%20automation/03_reducers.md)). A complete harmonic joint for 21 to 31 N·m weighs [1.94 kg](https://corematter.substack.com/p/humanoid-robot-actuator-cost-bom-analysis), while a complete 64:1 planetary joint for 48 N·m weighs [0.85 kg](https://www.cubemars.com/product/ak80-64-kv80-robotic-actuator.html) (makers' claims). Our own calculation made the harmonic joint lightest, but it counts only motor and gear.

Second, friction doesn't clearly follow the ratio. In one maker's catalogue, low-ratio joints need 3 to 9% of their rated torque to be turned from outside, and joints from 16:1 to 64:1 need 3 to 10%. The middle is the same, just under 6% (maker's claims, shares computed in [note 12](../research_notes/Robot%20actuation%20and%20automation/12_own_calculation.md)). A well-made [48:1 joint](https://www.cubemars.com/product/akh70-48-v-1-0-kv41-hollow-shaft-planetary-actuator.html) is listed at 3%, a [36:1 joint](https://www.cubemars.com/product/ak45-36-v3-0-kv80-robotic-actuator.html) at 10%. We found no independent test above 10:1, so Demiurge should measure it.

## Springs and screws beat new muscles today

| Idea | Verdict | Why |
|---|---|---|
| Spring or counterweight | Use now | Cuts holding torque before any motor is chosen |
| Brake | Use where a load must not fall | Holds without heat and works when power fails |
| Tendons (cords) | Use for hands and wrists | Motors move off the hand. One hand ran [400,000 cycles](https://arxiv.org/pdf/2608.28578) (builders' test) |
| Screws | Knees and ankles, later | Strong and slim. A maker's own table gives [69% efficiency, not the "above 80%" in its text](https://irp.cdn-website.com/619b2fde/files/uploaded/EWELLIX+Roller+Screws+Catalogue+%28%E6%BB%BE%E6%9F%B1%E8%9E%BA%E6%A1%BF%29.pdf) |
| Hydraulics | Leave | Very strong, but even a low-leak valve loses about 59 W per joint while holding still (computed from a [builders' test](https://www.frontiersin.org/articles/10.3389/frobt.2018.00051/full)) |
| Compressed air | Grippers only | About [10% efficient](https://pubdb.bfe.admin.ch/en/publication/download/5180), yet cheap for open and shut |
| Artificial muscles | Watch | Heated-wire types turn [under 1.3%](https://par.nsf.gov/servlets/purl/10105813) of their energy into work. Electrostatic ones hold a pose for [milliwatts](https://www.nature.com/articles/s41467-024-51568-3) but need thousands of volts |

Springs placed in line with a motor are a different idea. They add shock protection and a way to feel force, but [save little energy](https://pure.tudelft.nl/ws/portalfiles/portal/26525887/CEA_CR.pdf).

## Real robots choose by duty, not by fashion

| Robot | Drive | Evidence |
|---|---|---|
| Factory arms | Cycloidal at the base, harmonic at the wrist | [Trade report](https://www.evsint.com/industrial-robot-reducers-harmonic-cycloidal-rv-comparison-2026/) |
| Arms that work near people | Harmonic, about 100:1 | [UR5, gear supplier's claim](https://www.engineerlive.com/node/9690) |
| Learning arms under about $500 | Hobby servos, 150:1 to 350:1 | [SO-101 docs](https://huggingface.co/docs/lerobot/so101) |
| Learning arms, $3,000 to $8,500 | Planetary, 9:1 to 40:1 | [OpenArm](https://docs.openarm.dev/1.0/hardware/specifications/motor/), [YAM](https://github.com/i2rt-robotics/i2rt) |
| Small four-legged robots | One planetary step near 6:1 | [Go2, gear teeth counted](https://www.simplexitypd.com/blog/unitree-go2-motor-teardown/) |
| Spot | 51:1 at the hip, a screw at the knee | [Maker's documents](https://dev.bostondynamics.com/docs/concepts/joint_control/supplemental_data) |
| Unitree G1 humanoid | Planetary, 14:1 to 25:1 | [Simulation constants](https://raw.githubusercontent.com/mujocolab/mjlab/main/src/mjlab/asset_zoo/robots/unitree_g1/g1_constants.py) |
| Tesla Optimus | Harmonic plus roller screws | [Press report](https://optimusk.blog/blog/tesla-optimus-degrees-of-freedom-actuators/) |

The pattern is simple. Being hit pushes the ratio down. Holding a load and placing it precisely push it up. A clever mid-ratio design can also beat a clumsy low-ratio one: the G1's 16:1 joint works out at 0.0036 kg·m² of felt inertia, against 0.0091 for one 9:1 unit (computed, [note 02](../research_notes/Robot%20actuation%20and%20automation/02_quasi_direct_drive.md)).

The field disagrees most on humanoid legs. Unitree uses planetary gears, Tesla screws, and Agility [cycloidal gears for repeated lifting](https://www.prnewswire.com/news-releases/agility-unveils-digit-5-humanoid-robot-built-for-cooperatively-safe-work-at-scale-302878540.html). Hands are open too, and Tesla said in October 2026 that its hand [had not settled](https://evwire.com/p/tesla-tsla-q3-2026-earnings-call-full-transcript). Agreement also deserves care. OpenArm and YAM share a motor supplier, so they aren't two independent votes.

## Sensing force matters more than the gear

A sensor behind a harmonic gear cuts its torque error to about [0.4 to 0.65 N·m](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1416360/full) (builders' test). A low-ratio joint can estimate force from motor current for free. One test found an error of 0.16 N·m that way, against 0.03 with a sensor ([builders' test](https://arxiv.org/abs/2510.10843)). It needs calibration first. One motor gave [33% less torque per amp](https://arxiv.org/abs/2605.24127) than its maker states, and three RobStride units gave [17 to 24% more](https://github.com/orribbie/ActuBench) than commanded (measured).

For learned skills, feeling and yielding count for more than the gear type. Swapping a stiff harmonic wrist for a 13:1 one raised wiping success from 50 to 88%, though the wrist's shape changed too. The same swap on an arm with torque sensors turned 19 of 20 into 20 of 20, which is practically nothing ([builders' test](https://arxiv.org/abs/2507.01008)). Feeding motor current into the program of a research arm raised charger plugging from 0 of 20 to 17 of 20 ([authors' test](https://arxiv.org/abs/2509.07962)). The signal must drive a fast loop, though. Touch fed into a slow program scored 0.39, against 0.44 without touch and 0.95 in a fast loop ([authors' test](https://arxiv.org/abs/2503.02881)).

What breaks the step from simulation to reality seems to be delay first, then friction that changes with load. Models that include such friction cut the error [1.5 to 2.9 times](https://arxiv.org/abs/2410.08650) (authors' test). On a four-legged robot, five plain numbers per joint were enough: inertia, damping, friction, position offset and delay ([authors' test](https://arxiv.org/abs/2509.06342)). Those are almost exactly what rung 2 plans to measure.

## Copy the factory's habits, not its boxes

A PLC is the rugged computer that runs most factory machines. It reads inputs, runs its program, sets outputs and repeats. People trust it because its slowest case is known, not because it is fast. A small Siemens unit took about 7 ms from input to output in its default setting ([measured](https://forum.digikey.com/t/plc-response-time-explained-hardware-interrupts-vs-the-scan-cycle/63968)). A Raspberry Pi 5 with real-time Linux kept a 1 ms cycle within 0.21 ms for 48 hours under load ([builder's test](https://andergisomon.github.io/blog/posts/internship_reflections/building_a_soft_plc/report.pdf)). Those are two different tests, but they show that a cheap computer is quick enough.

| Take | Leave |
|---|---|
| Named states: off, ready, running, stopping, fault. A fault stays until a person clears it | A small PLC as the brain. The Siemens one [can't steer a six-joint arm](https://docs.rs-online.com/a227/A700000014287973.pdf) |
| A stop button that cuts motor power without any software | Factory programming languages and networks |
| A watchdog: if commands stop, the motor stops | Formal safety certification, for now |
| A log of every cycle's timing and every failure | Full automation as a goal |
| Hold the part in a fixture first, then remove one aid at a time | |

**Safety is a separate system.** Keep learned software out of it. From [20 January 2027](https://eur-lex.europa.eu/EN/legal-content/summary/machinery-safety-requirements.html), EU rules require an outside body to check self-learning parts that perform a safety function. Cutting power also removes torque, so a raised weight falls. Give it a stop or a resting place. The new low-risk robot class ends at [10 kg, 50 N and 250 mm/s](https://www.arxiv.org/pdf/2602.17822). Anything beyond belongs behind a guard.

Factories also show how much ordinary engineering surrounds a little learning. Amazon's shelf-filling robot succeeded in 85.9% of 100,000 attempts checked by people, and 4.8% needed clean-up ([maker's own test](https://arxiv.org/pdf/2505.04572)). Copy how it counts: success, harmless retry, defect, damage.

## A joint is priced on work, not metal

| A 500 g low-ratio joint | Cost | Label |
|---|---|---|
| Raw material | $3 to $6 | Computed |
| Factory cost at 100,000 a year | $43 to $61, give or take 40% | Estimate |
| Chinese list price | $104 to $127 | [Maker's list](https://github.com/RobStride/Product_Information) |
| One Western-facing shop | $480 without its driver board, $580 with it | [Shop price](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) |

The first two rows come from [note 08](../research_notes/Robot%20actuation%20and%20automation/08_materials_and_should_cost.md). One Chinese robot maker really paid about $202 per joint with its driver, at 36,000 joints a year ([company filing, via an analyst](https://corematter.substack.com/p/humanoid-robot-actuator-cost-bom-analysis)). So in volume a joint ought to cost around $50 to make. Cheaper steel or copper won't get anyone there. Fewer parts, fewer variants and volume would.

Two practical rules follow. Buy fewer, larger joints: RobStride's price per rated N·m falls from $41 for its smallest to about $5 for its largest (computed). And give the heat a metal way out, because aluminium conducts it about 390 times better than glass-filled nylon (computed from [tables](https://www.ensingerplastics.com/en-us/shapes/tecamid-66-gf30-black)). A printed housing around a motor lowers the torque it can hold.

Magnets are a supply risk more than a cost. They are worth about $2 per joint, but China's pause on wider export controls ends on [10 January 2027](https://news.metal.com/newscontent/CNTOCBN4QTSC2L3BEOVBYILPAZVOOIHVV6INVPY-china-extends-suspension-of-additional-rare-earth-export-controls-until-january-2027). Buying finished joints early avoids most of that worry.

## Buying wins until about two thousand joints

| Number of joints | Make or buy (60 N·m planetary joint) |
|---|---|
| 1 to 100 | Buy. An own design costs about $6,900 each at 10 and $1,060 at 100, engineering included |
| 1,000 | Still buy. About $341 own, against [$306](https://www.roboticscenter.ai/store/product/robstride-03/) in one US shop |
| About 1,800 | First break-even against that shop |
| 3,000 to 5,000 of a frozen design | Pay for casting moulds (count is per year) |
| About 33,000, or never | Break-even against the Chinese list price of $145 |

All break-evens are estimates from [note 09](../research_notes/Robot%20actuation%20and%20automation/09_manufacturing.md), and they are fragile. Another shop sells the same joint for [$225](https://www.seeedstudio.com/Robostride-03-Actuator-p-6774.html), which moves the first break-even to about 4,900 (computed here). A small team should print brackets, order simple metal parts, and buy motors, bearings and hardened gears. It should not try to make harmonic cups or roller screws.

Printed gears are fine for learning. A printed joint of about 20 N·m costs $188 in parts and survived 60 hours, but its play grew ([builders' test](https://arxiv.org/pdf/2504.17249)). The load in that test was only about 12% of its peak (computed).

## Reliability, not motors, holds robots back

| Who picks items from a bin | Items per hour | Items finished |
|---|---|---|
| Bare hands | 1,331 | 100% |
| Person steering the robot | 330 | 100% |
| Best program tested | 64 | 48.5% |

These are third-party measurements with one robot arm and gripper ([PhAIL, March 2026](https://positronic.ro/introducing-phail)). The arm could do far more than its programs got out of it, and the best program failed or needed help about every four minutes. By 30 December the best program on a related everyday-task board had reached [87.6%](https://phail.ai/), so this moves fast.

[Note 11](../research_notes/Robot%20actuation%20and%20automation/11_what_holds_robotics_back.md) ranks ten limits. Unattended reliability comes first and not knowing when a robot will fail comes second. The motors of ordinary arms come last. **So for a fixed arm, "which motor?" is the wrong first question.** Knowing where the arm really is can matter more. One cable-driven surgical robot went from 18 to 54% success to 120 of 120 through calibration alone ([builders' test](https://arxiv.org/abs/2012.12844)).

This has limits. The arm in that test has [torque sensors in all seven joints](https://franka.de/hubfs/Datasheet%20Franka%20Research%203_R02212_2.5_EN_June%202026.pdf) and its family cost [$29,900 in 2019](https://arxiv.org/pdf/1904.03815). It shows that a good arm is good enough, not that any arm is. Low-friction joints also help people guide an arm by hand, which gives [faster teaching](https://arxiv.org/abs/2611.21919). Legs and hands are different: there, heat, weight and wear do limit the machine. A steered humanoid took 72 s to carry a tool that a person carries in 4 s, and its [motors overheated](https://arxiv.org/abs/2610.00718) in long sessions.

## What this means for Demiurge

**The plan's core holds.** The research supports its order and its habits, and asks for eight changes.

| Part of the plan | Verdict | Reason |
|---|---|---|
| Commit a range before measuring | Keep, it is the strongest idea | We found no public work that scores such predictions for general handling by real robots |
| One joint before an arm, bought arm, legs last | Keep | Legs are where the drive matters and costs most |
| Rung 2 uses only a 345:1 servo | Extend | It says little about the joints a stronger robot needs |
| Rung 2 fits the servo from scratch | Add a baseline | A [published model](https://github.com/Rhoban/bam) of this exact servo exists |
| No spring anywhere | Add | It is the strongest lever we found |
| Delay read from time stamps on the bus | Change | USB adapters can hold data back [16 ms](https://github.com/huggingface/lerobot/blob/main/src/lerobot/motors/motors_bus.py), and the plan wants 2 ms |
| Rung 3 measures peak force | Specify | Hard hits can last [4 to 10 ms](https://elib.dlr.de/55653/1/haddadin_et_al_iros2008.pdf), and a common cheap sensor board reads [80 times a second](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf) |
| Rung 4: 50 tries, within 10 points | Strengthen | See below |
| MuJoCo as the second engine | Add a third for contact | On tossed cubes it was off by 25% of the cube's width, Drake by 13.5% ([2021 to 2022 versions, measured](https://arxiv.org/abs/2110.00541)) |
| Safety list for rung 2 | Keep, and add to it | Add a watchdog, a latched fault, and a resting place for the weight when power goes |

### Rung 0: the ruler

**Build** it as planned, and add a joint with delay, load-dependent friction, play and heat. **Buy** nothing. **Leave** single-path predictions of bounces, because all three engines in that study got them wrong. **Measure** how much each joint effect moves the answer. If one hardly matters, drop it.

### Rung 1: one slide

**Build** the ramp and **buy** nothing. **Measure** the scatter first. An accurate robot repeated the same push 2,000 times, and the object still ended up spread by 5 to 12.5% of the distance. The end points formed clusters, and friction fell by 2 to 22% as surfaces wore ([measured](https://arxiv.org/abs/1604.04038)). So record the order of the slides, take the range from the sorted distances, and spread the test over two days. **Leave** any hope of beating that scatter. **What would change our mind:** if the scatter alone is wider than a useful range, change the surface before the physics.

### Rung 2: one joint, then a second kind

**Buy** the two planned 12 V servos at [$19.90](https://www.dfrobot.com/product-2962.html) each. Then add one 9:1 unit, the RobStride EL05 at [$80](https://www.seeedstudio.com/Robostride-05-Edulite-Actuator-p-6667.html). Its rating of 1.8 N·m fits the planned loads. An [independent test](https://github.com/orribbie/ActuBench) of one unit exists with its raw data, so we can check our own rig against it. It only went up to 0.44 N·m, so heavier loads would be new. When a stronger arm is in sight, add a 36:1 unit such as the [AK45-36 at $185.90](https://www.cubemars.com/product/ak45-36-v3-0-kv80-robotic-actuator.html), driver included. Its maker publishes rotor and motor data, so we can predict it before it arrives. Power supply and adapter are extra, and we haven't priced them.

**Predict before buying.** The open project [BAM](https://github.com/Rhoban/bam) publishes fitted numbers for this exact servo, in both versions. They already help with a puzzle on the rung 2 page, where the seller's 1 Ω and 2.7 A don't fit together. The 12 V fits give 3.5 to 4.2 Ω, close to the 4.4 Ω that 2.7 A implies. So the 1 Ω is probably wrong. They also show far more friction in the 12 V version than in the 7.4 V one, so the plan is right not to mix them. Commit BAM's prediction first, then try to beat it.

**Build** the rig, plus a removable spring or counterweight.

**Measure** what the rung 2 page lists, with these changes:

1. Approach every held weight from above and from below. The gap between the readings is friction. Below about 0.2 N·m the gear may hold the weight alone, so the current may show nothing (computed here from BAM's fits).
2. Time the delay with a phone film at 240 frames per second. Over 20 repeats that should give about ±0.4 ms (computed, [note 10](../research_notes/Robot%20actuation%20and%20automation/10_sensing_electronics_power.md)).
3. Repeat the torque test when hot.
4. On the 9:1 unit, hold a weight with and without the spring. If the spring takes half the torque, a quarter of the heat should remain.
5. If the 20 motions include free drops, score them separately. In the independent test, the fitted models were off by 0.3 to 0.5° on average when driven, but by 1.2 to 3.4° in free drops. So ±2° looks loose for one and hard for the other, though an average error isn't the same as a 90% range.
6. Also predict a weight between the two fitted ones. The plan tests only a heavier one, and the authors of that test warn against stretching a model past the loads it was fitted on. With both, we can tell a bad model from too long a stretch.

**Leave** harmonic joints and home-made gearboxes for now. **What would change our mind:** if the 36:1 unit needs far more than the 10% its maker lists, or its play grows quickly, the cheap middle loses its appeal. Then the choice is a low ratio with a spring, or a harmonic drive with a sensor.

### Rung 3: one touch

**Build** a plate with a fast force sensor. Ten readings in a 4 ms hit need about 2,500 a second (computed here). Those times come from hits on a head, so ours may differ. **Measure** peak and holding force with both kinds of joint, and the smallest force each notices through its own current. **Leave** wrist force sensors, which cost roughly $700 to $3,900. **What would change our mind:** household work needs a robot to notice about 2 to 3 N (estimate). If the servo can't, **buy** or build a fingertip sensor. One open design costs [under $11 in parts](https://arxiv.org/abs/2503.19225).

### Rung 4: one arm

**Buy** the SO-101, about [$122 in parts](https://github.com/TheRobotStudio/SO-ARM100) for the working arm, and choose the same 12 V servos as in rung 2. **Leave** own arm motors.

**Build** the scoring. A simulator that is exactly right at 70% passes the planned test about 91% of the time. One that says 70% when the truth is 55% still passes 29% of the time (computed here). Worse, the setup of the day alone can shift a 50% task by about [18 points](https://arxiv.org/abs/2612.16633). So spread the 50 tries over several days and commit a chance of success before **each** try. Score it against the running average and a person's guess.

**Measure** two more things. First, compare bare hands, hands using the robot's gripper, steering with force feedback, steering without it, and the program. We found no study that does all five. Second, log everything that breaks. **What would change our mind:** if force feedback closes most of the gap, spend on touch next. If a task needs 2 kg at 0.6 m, buy a planetary arm for $3,000 to $8,500, picked by what it can hold without a time limit.

### Rungs 5 and 6: many tasks, another body

At rung 5, **buy** or borrow existing models. **Leave** large-scale data collection: 20,000 hours of robot data still gave only about [17% success on 100 tasks](https://arxiv.org/abs/2601.18692) (maker's test). **Build** the fixed safety layer and the fixtures. **Measure** human help per hour as well as success.

At rung 6 the drive finally matters. The knee of a 35 kg walker needs about 52 N·m at peak (computed from [human data](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00013/pdf)). **Buy** low-ratio units in the $225 to $330 class, and **measure** what they hold without overheating. **Build** our own joint only if no bought one fits, if the nearest costs over about $500, or if we need thousands.

## What we don't know

The web-search allowance ran out part-way for all researchers. "Not found" is therefore weak evidence throughout this report.

| Question | What the sources say |
|---|---|
| Starting friction of planetary gears, as a share of rated torque | Industrial gears about [0.5 to 0.7%](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full) in catalogues, 9:1 robot joints 2 to 9% when measured, 16:1 to 64:1 joints 3 to 10% by their maker's figures |
| Starting friction of the planned 12 V servo | About 0.2 to 0.27 N·m in one group's [fits](https://github.com/Rhoban/bam/tree/main/bam/params/feetech_sts3215_12V), a fifth or more of the seller's 1.0 N·m rating. The simplest fit stopped at the highest value it was allowed, so the truth may be higher |
| Efficiency of harmonic gears | 74% at full load and room temperature, about 33% at a tenth of the load (from the [maker's charts](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf)). A [trade report](https://faxiangongchang.com/en/reports/china-reducer-deep-dive-2026) says 80 to 85% |
| Price of harmonic gears | [$1,219](https://cdn.automationdirect.com/static/specs/sgstrainwave.pdf) for one in a US shop. A Chinese maker's average is about [1,100 yuan](https://eu.36kr.com/en/p/3965936541654273), or $160 |
| Price of one 120 N·m joint | $179 on the [Chinese list](https://github.com/RobStride/Product_Information), [$255](https://www.seeedstudio.com/Robostride-04-Actuator-p-6775.html) and [$330](https://www.roboticscenter.ai/store/product/robstride-04) in shops |
| Price of a roller screw | From about [$70](https://humanoid.guide/planetary-roller-screws-humanoid-robots/) to [$2,700](https://www.grabarobot.com/blog/humanoid-robot-bill-of-materials-cost-2026/), both second-hand |
| Felt inertia of one 9:1 unit | [0.074 or 0.119 kg·m²](https://github.com/orribbie/ActuBench), depending on the method |
| Benefit of a light-feeling arm | About ten times less felt mass when computed, four times when tested ([builders' data](https://arxiv.org/abs/2609.19194)) |

**Not found:** the same arm built twice with different gears, field life for the joints of cheap arms, humanoids or legged robots, independent tests of many popular joints, or the measured play of the servos we plan to buy.

**Weak spots in our own work:** the sizing calculation rests on estimated gear weights, friction and motor quality. The production costs are judgement, checked only against market prices. The BAM figures come from its public files, opened for this report. They aren't in the research notes, and we don't know how many servos they rest on. Many results marked "builders' test" come from teams with an interest in their own design, often with 10 to 20 tries.

## Conclusion

The question began as "which motor?" and ends as two others: how much torque can we avoid, and how well can we predict what is left? Both suit a small team, because they need care more than money.

They also point to something worth publishing. One servo, one 9:1 unit and one 36:1 unit cost about $286 together at the prices above, before power supply and adapter. Open data already cover the servo, two harmonic joints and some 9:1 units, but on separate rigs. We found none for a 36:1 joint, and none that puts the kinds side by side with predictions made beforehand. The motors would differ along with the gears, so it wouldn't settle the debate. But it would replace this report's weakest number, the friction of the middle ratios, with a measured one.
