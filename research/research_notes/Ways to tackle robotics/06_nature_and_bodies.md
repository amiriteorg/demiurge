# 06. Nature's way: brains, reflexes, growing up, and bodies that do part of the thinking

Date: 2026-12-31. Question: how do animals do so much with slow nerves, noisy muscles and little data, and which of those tricks have helped a real robot by a measured amount?

**Labels.** "Real" means physical robots. "Makers' test" means the people who built it also tested it; every robot result here is one unless it says otherwise. "Abstract" means only the abstract could be read, on Europe PMC; so were three neuron counts in section 6. "Search extract" means only a search engine's extract was read. "Computed" and "inference" are ours.

**Short answer.** Animals don't beat delay with speed. They predict, keep small fast loops near the muscles, let the body absorb what neither can catch, and are born with much of this wired in. Robots have the opposite handicap: wires over 1,000 times quicker than nerves, but thinking programs that take half a second to react. Three tricks carry over well: predicting across the delay, a fast touch loop under a slow planner, and springs or softness in the right place. Copying the animal's shape carries over badly.

| Trick | Best measured gain on a real robot | Tries | How far to trust it |
|---|---|---|---|
| Predict across the delay | Table tennis returns 0/20 to [11/20](https://arxiv.org/abs/2512.01031); catching thrown objects 0/30 to [19/30](https://arxiv.org/abs/2606.02486) | 20 and 30 | Good: two teams, same idea |
| Fast touch loop | Lifting 31 kinds of object: 52.6% to [91.9%](https://arxiv.org/abs/2506.18960) | 310 | Good, but gripping hard wins on sturdy objects |
| Soft hand, no sensing at all | One cube move repeated [140 times](https://www.roboticsproceedings.org/rss17/p089.pdf) in a row | 33 tracked runs | Good, for one hand and one kind of task |
| Spring beside the knee motor | [33% less](https://arxiv.org/abs/2301.03509) heating effort, 11% longer battery life | 6 walks each | Good |
| Leg that swings by itself | Energy per distance about 0.2 against about [3.2](http://ruina.tam.cornell.edu/research/topics/locomotion_and_robotics/efficient_bipedal_robots/efficient_bipedal_robots.pdf) for Asimo (estimate) | One robot | Real, but flat floors only |
| Built-in rhythm | 0.36 m/s against [0.04](https://arxiv.org/abs/2310.05808) for a learned policy | 10 | Weak: the learned policy had no help |
| Body designed by computer | Grip 2.7 N to [29 N](https://arxiv.org/abs/2111.01952) | 5 per object | Real, but against a weak human design |
| Curiosity | Ball moved over [1.1%](https://arxiv.org/abs/1708.02190) of its arena, against 0% for random moves | 20,000 | Real, and small |

## 1. The numbers of biology

### Takeaway

Nerve delay eats a quarter to more than half of a running animal's ground contact, so no animal can run by feedback alone. Practice is enormous, varied and full of failure, but it starts from working circuits: walking follows a growth schedule set mostly before birth.

### Cited Findings

**Delay**

- From sensing to useful force takes about 10 ms in a 5 g shrew and about 180 ms in a 5,000 kg elephant. That is about 25% and 60% of the time the foot is on the ground at the change from trot to gallop. The slowest part is the muscle building force, not the nerve. — [More and Donelan 2018](https://sfu.ca/locomotionlab/assets/More-PRSB-2018.pdf)
- When an object slips in the fingers, people tighten their grip after 74 ± 9 ms, about half the fastest deliberate reaction. — [Johansson and Westling 1987](https://doi.org/10.1007/bf00236210), abstract
- Scaled to stride time, delay is at least 1,000 times longer in nerves than in an Ethernet cable. — [Burden and others 2024](https://sponberg.gatech.edu/wp-content/uploads/2024/06/scirobotics.adi9754.pdf)

**Sensors, noise, energy**

- The skin has about 230,000 touch fibres, 15% of them in the palms and fingers of both hands. — [Corniani and Saal 2020](https://doi.org/10.1152/jn.00313.2020), abstract. That is about 17,000 per hand (computed).
- Muscle noise grows in proportion to force, and stronger muscles are steadier because more nerve cells drive them. — [Jones 2002](https://doi.org/10.1152/jn.2002.88.3.1533) and [Hamilton 2004](https://doi.org/10.1007/s00221-004-1856-7), abstracts
- The human brain has about 86 billion neurons, only 19% of them in the cortex ([Azevedo 2009](https://doi.org/10.1002/cne.21974)). About 80% sit in the cerebellum, at the back of the head ([one 2018 paper](https://doi.org/10.1371/journal.pone.0196964)). It takes in about 20 W as sugar, of which the cortex spends about 0.1 W on computing and 3.5 W on long-distance signals ([Levy and Calvert 2021](https://doi.org/10.1073/pnas.2008173118)). All abstracts.

**Practice**

- Toddlers of 12 to 19 months averaged 2,368 steps, 701 m and 17 falls an hour in free play. The authors reckon about 14,000 steps and 100 falls a day, assuming six active hours. 46% of walks were one to three steps long. — [Adolph 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3591461/)
- At home, 40 infants of 13 to 23 months handled things 63.5 times an hour, half of those for under 10 seconds, and touched about 60 different objects per two-hour visit. — [Herzberg 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8974536/)
- They change posture or activity about 642 times an hour. The authors argue that these changes, not only the steps, are what is practised. — [2026 study, 36 infants](https://doi.org/10.1037/dev0002131), abstract

**What is there at birth**

- Across 24 species, adult brain mass explains 94% of the differences in when walking starts, if you count from conception instead of birth. Humans start on schedule for their brain size. — [Garwicz 2009](https://doi.org/10.1073/pnas.0905777106), abstract
- Farm guidance expects a foal to stand within 55 minutes and walk or run within 90. — [Horse extension service](https://horses.extension.org/care-of-the-newborn-foal/). This is advice, not a study.
- Newborn babies' stepping uses two basic patterns of muscle activity. Both are kept for life, and two more are added in toddlers. Rats, cats, macaques and guineafowl show similar ones. — [Dominici 2011](https://doi.org/10.1126/science.1210617), abstract
- Spiders of under 0.005 mg repeat a web-building move as precisely as spiders up to about 100 mg. — [Eberhard 2007](https://doi.org/10.1098/rspb.2007.0675), abstract
- Zador argues that most animal behaviour is encoded in the genome, as rules for wiring too compact to hold the full plan. — [Zador 2019](https://www.nature.com/articles/s41467-019-11786-6), an argument, not a measurement

### Inferences

- Six months at 14,000 steps a day is about 2.5 million steps (computed). So "infants learn from little data" is wrong for movement. They learn from few *labels*, few *falls that break something*, and a start that already half works.
- The useful split seems to be: body, reflexes, rhythm and timing given; aiming, sequencing and objects learned. That argues for giving a robot good low-level control by hand and spending learning on what to do.
- Six hours of a toddler's day is roughly 380 handlings (computed). The point to copy may be variety and short length more than number.

### Gaps

- No measured share of innate against learned skill exists that we could find, only arguments.
- The papers on muscle noise give the shape of the law in their abstracts, not a percentage.

## 2. How brains deal with delay, and which robots do the same

### Takeaway

Prediction is the trick with the strongest and cheapest proof. A robot that merely works out where *it* will be when its next command arrives does tasks it otherwise never does. Fast touch loops help clearly in contact work, though part of the gain comes from having touch at all.

### Cited Findings

**In animals**

- Disturbing the cerebellum with a magnetic pulse made people start a reach from where their hand had been 138 ms earlier. So the brain normally fills that gap with a forecast. — [Miall 2007](https://doi.org/10.1371/journal.pbio.0050316)
- In a computer model of the fruit fly's nerve cord, three neurons were enough to make the walking rhythm for all six legs. — [Nature 2026](https://doi.org/10.1038/s41586-026-11195-y), abstract. A separate team found that 19 of 20 single changes to the model left the rhythm intact, but only 20 of 48 combined ones. — [preprint, November 2026](https://doi.org/10.64898/2026.11.11.765831), abstract
- When people shape a hand for familiar tools, two combined movements explain over 80% of the variation in 15 finger joints. The rest is not noise: it carries information about the object. — [Santello 1998](https://doi.org/10.1523/jneurosci.18-23-10105.1998), abstract

**Prediction in robots**

- A large robot model called π0.5 needs only 23 to 32 ms to compute, but because it waits, acts and then looks again, its worst reaction time is 546 to 565 ms. Working ahead, and rolling the robot's own state forward by the commands already sent, cut that to 46 to 65 ms. Table tennis: 11 of 20 returns, against 0 of 20 for three alternatives, including a popular one that also works ahead. Real, on a laptop graphics card. — [VLASH](https://arxiv.org/abs/2512.01031). Code is open ([repository](https://github.com/mit-han-lab/vlash)).
- Predicting the *scene* too: 30 of 30 when placing into a moving box (best rival 12), 23 of 30 on hitting a ball (best rival 9), 19 of 30 on catching a thrown object (all six rivals 0). But on a belt at 25 cm/s it fell to 2 of 10. Real. — [AHEAD](https://arxiv.org/abs/2606.02486)
- A small loop of 319,000 parameters under a slow remote model raised success by 17.6 points at 250 ms delay. Simulation only. The same paper measured a median 845 ms response from one remote robot service. — [Sys0.5](https://arxiv.org/abs/2612.19876)

**Fast touch loops**

- A soft 3D-printed gripper with air channels feels slip within 100 ms. With slip sensing 91.9% (285 of 310). With gentle fixed force 52.6%. Closing fully without sensing, 60%. But on sturdy everyday objects, closing fully won: 100% against 85%. Real. — [FORTE](https://arxiv.org/abs/2506.18960)
- Peeling a cucumber: score 0.95 with a slow planner (1 to 2 Hz) plus a fast force loop (about 24 Hz), 0.44 with the planner alone. Simply adding touch to the planner didn't help (0.39 to 0.41). Making the planner itself quicker made it worse. Real, 10 tries per condition. — [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881)
- Finger reflexes at about 300 Hz under a planner slower than 1 Hz enlarged the area of successful grasps by 55.6%, and cleared clutter in 106 of 117 grasps. Real. — [MIT 2022](https://arxiv.org/abs/2209.11367)
- Pouring from a flimsy cup: 9 of 10 with a 12 Hz grip reflex, 0 of 10 with the force frozen. The cup didn't fall; it slowly tilted. Real. — [TactileReflex](https://arxiv.org/abs/2605.23568)

**Evidence against**

- In a larger study, switching off the fast, separate timing of touch cost only 5 points (65% to 60%), while removing touch altogether cost 23. Real, six tasks, 16 tries each. — [T-Rex](https://arxiv.org/abs/2606.17055)
- In a simulated slip test, *removing* touch raised the number of finished tries from 13 to 15 of 20, because the robot squeezed too hard from the start. — [DexGauge](https://arxiv.org/abs/2612.38303)

**Built-in rhythms** (central pattern generators: small circuits that swing legs in turn without being told each step)

- Oscillators with fewer than 25 settings and no sensing walked a springy four-legged robot at 0.36 m/s. A learned policy reached 0.81 in simulation and 0.04 in reality. Ten runs each, but the learner was deliberately given none of the usual help. — [Raffin 2024](https://arxiv.org/abs/2310.05808)
- Learning on top of rhythms carried 13.75 kg, 115% of the robot's weight, on real hardware. The comparison with plain learning was done only between two simulators, and training returns were similar. — [CPG-RL](https://arxiv.org/abs/2211.00458)

### Inferences

- Human grip reflexes (74 ms) and the printed gripper (under 100 ms) are about equally quick. Useful reflexes don't need a kilohertz loop. They need *a* loop that doesn't wait for the camera.
- Today's robots have built themselves an elephant's delay out of software. That is fixable for almost nothing, and is the best bargain in this note.
- Rhythms save tuning and make walking smooth, but nothing we found shows that they beat well-trained policies on hardware.

### Gaps

- We found no independent repeat of any of these gains, and no hardware test of a rhythm circuit against a well-tuned learned walker.
- We found no robot controlled by muscle-like groupings that beat ordinary control on legs. For hands, see note 07: one number per move cut demonstrations by [72%](https://arxiv.org/abs/2612.47051).

## 3. Bodies that do the thinking

### Takeaway

A well-chosen body removes control problems for free, inside a narrow range. It wins on energy and simplicity, and it loses as soon as the world leaves that range. The parts that escaped the lab are humble: springs, bendy fingers and rubber pads, not whole soft or tensegrity robots.

### Cited Findings

**Walking by falling**

- *Passive walkers* go down a slope with no motor. Adding small motors gave a 13 kg machine that walked on the level with 11 W: an energy cost of about 0.2 per unit of weight and distance, the same as a person. The authors *estimated* 3.2 for Honda's Asimo. Its only sensing was foot contact. — [Collins and others 2005](http://ruina.tam.cornell.edu/research/topics/locomotion_and_robotics/efficient_bipedal_robots/efficient_bipedal_robots.pdf)
- **The most overlooked result:** a walker with such a body learned to walk in about 10 minutes, or 600 steps, on the real robot, without a simulator, with 35 adjustable numbers. — same paper, MIT's robot. For comparison, an ordinary four-legged robot took [20 minutes](https://arxiv.org/abs/2208.07860) in 2022, and [one hour](https://arxiv.org/abs/2206.14176) to learn to roll over, stand and walk.
- Its descendant, Ranger, walked 65.2 km on one charge at 16 W and a cost of 0.28. A person steered it, and it can't stand still. — [Cornell](http://ruina.tam.cornell.edu/research/topics/locomotion_and_robotics/ranger/Ranger2011/). "A small rock could cause it to stumble and fall." — [Burden 2024](https://sponberg.gatech.edu/wp-content/uploads/2024/06/scirobotics.adi9754.pdf)

**Springs**

- A spring beside the knee motor of the ANYmal robot cut the sum of squared torques (what heats motors) by 33%, peak torque by about 30%, and gave 11% more walking time. Spring and controller were tuned together by computer. — [Bjelonic 2023](https://arxiv.org/abs/2301.03509)
- BirdBot's bird-like tendons cut the torque for bending the knee to a tenth of that of the same leg without the clutch, and it runs with no feedback. — [2022, abstract](https://doi.org/10.1126/scirobotics.abg4055)

**Soft hands**

- An air-driven soft hand turned a cube with a fixed sequence and no sensors. The same sequence worked on seven objects, started from positions off by over 90% of the cube's width, and ran at speeds from 7.5 seconds to 5.5 minutes. — [Bhatt 2021](https://www.roboticsproceedings.org/rss17/p089.pdf)
- Where the stiffness sits matters. Soft fingertips without a nail failed to pick a coin off a table in all 36 settings; with a hard nail behind the pad they could. — [2026 study](https://arxiv.org/abs/2608.07887)

**Why many stayed in the lab**

- Empire Robotics sold a soft bean-bag gripper from 2014 and closed in 2016 without a sustainable business. — [founders' account, abstract](https://doi.org/10.1089/soro.2016.0021). Wear of the skin was a central problem (search extract).
- Leading researchers warned in 2021 that the field must get beyond "soft for soft's sake" and be measurably better than the alternatives. — [Hard questions](https://doi.org/10.1126/scirobotics.abg6049), abstract
- *Tensegrity* robots, rods held apart by cables, survive drops but crawl. One climbed a slope at [2 to 4 cm/s](https://arxiv.org/abs/1708.08150) in 2017. A 2026 one rolled at [0.26 m/s](https://arxiv.org/abs/2510.26067) and turned at under 3° per second; its makers blame uneven cable stretch, friction and delays that their simulator doesn't capture.

### Inferences

- "Morphological computation" is real but not magic. The body is a controller with fixed settings: perfect speed, no energy, no ability to notice that it failed.
- A body that makes the task easy also makes *learning* easy, and that may matter more than the energy. Ten minutes in 2005 with 35 numbers is hard to explain otherwise.
- Very soft bodies are bad for our method: they are hard to predict, and Demiurge scores predictions. Rigid links with softness only at the contact keep both.

### Gaps

- We found no test of the same task, same policy and same budget with a soft and a rigid hand.
- NASA's own redesign report for its tensegrity robot couldn't be opened.

## 4. Designing body and controller together

### Takeaway

Yes, a body designed by computer has beaten a human-designed one in real tests, several times. But every time the human design was one the authors made or chose, usually a simple one, and the tests were small. Nobody has beaten a strong commercial product, and no outsider has checked.

### Cited Findings

| Result (all real, makers' tests) | Computer's design | Human's design | What weakens it |
|---|---|---|---|
| [Soft crawler, 2022](https://www.roboticsproceedings.org/rss18/p062.pdf) | 2.3 times faster | Authors' "expert" crawler | 5 tries; the fifth-best design only tied |
| [Bean-bag gripper, 2021](https://arxiv.org/abs/2111.01952) | 29 N | 2.68 N | The rival was a 3D-printed bag, known to bend badly; objects about 25 mm |
| [Balloon walker BALLU, 2026](https://arxiv.org/abs/2606.07424) | Clears 24 cm | Clears 8 cm | Hand-steered. The leg lengths barely changed: the gain came from more lift and a stiffer spring |
| [Robot hand, 2026](https://arxiv.org/abs/2512.03743) | Three-finger hand turned 15 of 17 objects | Five-finger human-like hand: 3 of 17 | The shared policy was trained on the high-scoring designs |
| [Knee spring, 2023](https://arxiv.org/abs/2301.03509) | 33% less heating effort | Same robot, no spring | A person chose the idea; the computer sized it |

- The bean-bag gripper needed no simulator: 15 rounds of 5 printed grippers, 75 in all, tested on a machine. The winners found three ways of holding at once, including a suction pocket.
- Northwestern's method designed a walking blob in under 30 seconds on a laptop, by tracing failures back to body parts. The built robot moved, but was tested between rails on a surface dusted with cornstarch, and wasn't compared with any human design. — [Matthews 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10576117/).
- A four-legged robot that changes its leg length evolved body and gait entirely in the real world, with 256 tests per run. It adapted to each floor, but wasn't compared with a hand-designed gait. — [Nygaard 2020](https://arxiv.org/abs/2003.13254)
- An AI agent that designs modular arms beats fixed arms on a set of 100 tasks. Simulation only; the paper has a "roadmap" for reality. — [December 2026](https://arxiv.org/abs/2612.30328)
- Without computer search, a team that modelled every energy loss built RAIBO2, a four-legged robot that finished a marathon on one charge in 4 h 20 min. Its cost of 0.25 beats the paper's human figure of 0.37, and its range is three times that of earlier robots. — [Nature 2026](https://doi.org/10.1038/s41586-026-11102-5), abstract

### Inferences

- Search pays where physics is hard to imagine and tests are cheap: finger pads, grippers, springs, fins. It pays little for whole robots, where motors, wiring and repair decide.
- The strongest single number is ten times the grip from 75 prints. It is also the easiest for a small team to repeat, with a harder rival.

### Gaps

- We found no fair test in our sense: the same budget and tuning for both sides, a strong human design, and outside testers.

## 5. Twenty years of babies as a model

### Takeaway

Developmental robotics gave the field good ideas (choose your own goals, practise where you are improving, play first) and almost no useful skills. The ideas return in 2026 in a stronger form: robots that play for hours and then plan with what they learned.

### Cited Findings

- iCub, a child-sized robot begun in 2004 with European money, had 35 copies in about as many labs by 2021. Its own team says no such platform reached wide use, largely because of cost. — [iCub chapter](https://arxiv.org/abs/2105.02313). About €250,000 each ([Wikipedia](https://en.wikipedia.org/wiki/ICub)), so roughly €9 million of robots (computed).
- The clearest real test of curiosity let a robot arm choose goals by where it was learning fastest. After 20,000 moves it had covered 22% of the first joystick's range, against 4.7% for random moves; 18% against 0.9% for the second joystick; and 1.1% against 0% for the ball at the end of the chain. Choosing goals at random was nearly as good (18%, 11%, 1.0%). — [Forestier 2022](https://arxiv.org/abs/1708.02190), six runs per method
- A network trained on 61 hours of video from one child's head camera linked many words to objects. — [Vong 2024](https://doi.org/10.1126/science.adi1374), abstract. Learning from an infant's *input* works, at least for seeing and naming.
- In October 2026 a robot hand copied minutes of aimless human play, then played alone for up to five hours, and learned to predict the result. Planning with that model turned a cube to within 0.8 rad in 97.1% of real tries. The play policy alone reached 54.1%, and random moves 17.5%. It used about 490 times less interaction than standard trial-and-error learning needed in simulation. — [Dexterity from Supervised Play](https://arxiv.org/abs/2610.22340)

### Inferences

- "Which goal next?" mattered less than having *many separate goals per object* at all. The big jump is from random moves to random goals.
- Play works when the robot already moves sensibly. Random joint motion reached no goal at all in the 2026 study. That fits section 1: babies don't start from random either.
- The play result is close to Demiurge's own loop: act, predict the outcome, correct. It deserves a place next to note 02.

### Gaps

- We found no developmental robot that learned over months and kept its skills, and no independent review of what the iCub years produced.

## 6. What small brains do that robots don't

### Takeaway

The gap isn't in any single skill. Bees, crows and cockroaches combine dozens of skills in one body for years, in weather and with injuries. In single skills robots are catching up, and in jumping and arguably in energy on flat ground they have passed.

### Cited Findings

| Animal | Neurons | What it does | Nearest robot |
|---|---|---|---|
| Smallest parasitic wasps | [fewer than 400](https://sponberg.gatech.edu/wp-content/uploads/2024/06/scirobotics.adi9754.pdf) | Flies, feeds, finds hosts | None at that size |
| Fruit fly | [139,255 in the brain](https://doi.org/10.1038/s41586-024-07558-y) | Walks, flies, courts | Simulated flies |
| Honeybee | [960,000](https://doi.org/10.1016/j.conb.2003.10.015) | Flies kilometres and returns; learns rules | Bee-Nav, below |
| Octopus | [170 million in the brain, 350 million in the arms](https://www.frontiersin.org/articles/10.3389/frobt.2022.862391/full) | Eight arms that work mostly by themselves | Soft arms in tanks |
| Crows | [Forebrain counts like primates with much larger brains](https://doi.org/10.1073/pnas.1517131113) | Invent tools | None |

- **Bees and navigation.** Copying the bee's short learning flight, a small drone found home with a network of 3.4 to 42 kB, about 1,000 times less memory than a detailed map. It got home in 48 of 48 indoor tries and in all trips of 30 to 110 m. At 200 to 330 m outdoors it managed 80% in light wind and 50% in strong wind. Bees do kilometres in weather. — [Nature 2026](https://www.nature.com/articles/s41586-026-10461-3)
- **Bees and learning.** Bumblebees that watched another bee roll a ball to a goal learned the trick faster, and improved it by using the nearest ball. — [Loukola 2017](https://doi.org/10.1126/science.aag2360), abstract. They also learned from each other a two-step puzzle that none solved alone. — [Bridges 2024](https://www.nature.com/articles/s41586-024-07126-4)
- **Crows.** Four of eight New Caledonian crows, untrained, joined short pieces into a longer tool to reach food. One made tools of three and four pieces. — [2018](https://doi.org/10.1038/s41598-018-33458-z), abstract
- **Octopus.** Brain and arms talk through only about 32,000 fibres down and 140,000 up, against 350 million neurons in the arms. The brain can't micromanage; it asks. — [Sivitilli and others 2022](https://www.frontiersin.org/articles/10.3389/frobt.2022.862391/full)
- **Six legs.** Many insects shed legs and keep going, while robots' range and agility collapse with damage. — [Burden 2024](https://sponberg.gatech.edu/wp-content/uploads/2024/06/scirobotics.adi9754.pdf). A six-legged robot that had practised many gaits in simulation found a new one in under two minutes after losing the use of a leg. — [Cully 2015](https://doi.org/10.1038/nature14422), abstract
- **Energy.** A hovering bumblebee burns 559 W per kg on average, or about 0.1 W for a 0.19 g bee (computed), at 8 to 9.5% efficiency. — [Leeds study](https://eprints.whiterose.ac.uk/id/eprint/235076/1/Energetics%20of%20free%20and%20tethered%20flight.pdf). So insects are not efficient flyers. They are tiny, and refuel everywhere.
- **Why animals still win at running.** Engineered parts match or beat biological ones in almost every category, except energy storage (fat holds about 50 times more than batteries) and number of sensors and neurons. The authors conclude that the gap is in *fitting the parts together*. — [Burden 2024](https://sponberg.gatech.edu/wp-content/uploads/2024/06/scirobotics.adi9754.pdf), a review
- **Does the wiring matter?** A controller wired like the fruit fly's brain learned a simulated fly's walking and flying faster than the same network with shuffled connections. — [FlyGM 2026](https://arxiv.org/abs/2602.17997), simulation

### Inferences

- Walking and homing need very little computing. What small brains show is that the *structure* is worth more than the size. Dexterity is different: nothing with a tiny brain handles varied objects well.
- The octopus is the best argument for narrow links between planner and limb. "Hold this, gently" is a better message than 1,000 joint commands.

### Gaps

- We found no fair measurement of brain energy for bees or crows, nothing usable on rats, and no benchmark that puts an animal and a robot through the same handling task.

## 7. Where copying nature misleads

### Takeaway

Evolution had no wheels, bearings, vacuum pumps, electric motors or radio, and had to build everything from growing tissue. Where those are available, copy the principle and not the shape.

### Cited Findings

- **Wheels.** Wheels on a four-legged robot's feet gave three times the speed at 53% lower mechanical energy cost than the same maker's legged robot, on roughly comparable but not identical ground. — [ETH Zurich 2024](https://arxiv.org/abs/2405.01792)
- **Suction.** Nine of 25 teams used suction at the 2015 Amazon Picking Challenge. Eight of those nine scored, against five of the other sixteen (computed). The winner, from the same Berlin lab as the soft hand in section 3, used only suction, from a vacuum cleaner. — [organisers' analysis](https://arxiv.org/abs/1601.05484)
- **Rotation.** A muscle works in one stroke, while a motor can keep winding a spring. A small jumper built on that jumped over 30 m, more than ten times the best animal. — [Hawkes 2022](https://www.nature.com/articles/s41586-022-04606-3)
- **Wings.** Hummingbird wings and an advanced small helicopter rotor are "remarkably similar" in efficiency. — [Lentink 2014](https://doi.org/10.1098/rsif.2014.0585), abstract. So flapping buys no lift for its extra complexity (inference).
- **Human-shaped hands.** The human-like hand managed only 3 of 17 objects in section 4, no better than a four-finger one.

### Inferences

- A useful test before copying: *would the animal do it this way if it had a bearing and a wire?* Reflexes near the muscle exist because nerves are slow. Robots need them because *cameras and planners* are slow. The reason differs, the answer happens to be the same.
- Nerve delay itself is not worth copying. Animals can't shorten it. We can.

### Gaps

- RAIBO2's human figure (0.37) and the passive-walker paper's (0.2) don't agree. They may count running and walking, or resting energy, differently. "Beats a human" depends on which is right.

## Verdict for Demiurge

1. **What it gives that the others don't.** Ways to act well with old, noisy information: predict across the delay, react locally, and let the body forgive the rest. They cost almost nothing and work under any planner or learned policy.

2. **Best proof in the real world.** Prediction across delay: 11 of 20 table tennis returns against 0 of 20 ([VLASH](https://arxiv.org/abs/2512.01031)), and 19 of 30 catches against 0 of 30 ([AHEAD](https://arxiv.org/abs/2606.02486)). Fast touch: 285 of 310 lifts, against 163 of 310 without slip sensing ([FORTE](https://arxiv.org/abs/2506.18960)). All tested by their makers. We found no independent repeat.

3. **Where it breaks.** Scene prediction fell from 10 of 10 to 2 of 10 when the belt sped up from 10 to 25 cm/s (AHEAD). Bee-style homing fell from 100% to 50% in strong wind ([Bee-Nav](https://www.nature.com/articles/s41586-026-10461-3)). The slip reflex lost to simply gripping hard on everyday objects, 85% to 100% (FORTE). Ranger, the marathon walker, could be tripped by a small rock.

4. **What it costs.** *Leaders:* iCub, about €250,000 each and five years of European funding to start; RAIBO2 or ANYmal, a full lab for years (no figures found). *Small team:* prediction is software, free, days of work, on a computer already owned. A reflex needs one contact or force signal and a loop on the motor's own bus, tens of dollars (estimate). Springs and pads are printed or bought for a few dollars (estimate).

5. **What a small team could do that large labs neglect.**
   - Measure the *whole* delay from light to force on a cheap arm, publish it, and show how much prediction buys at each delay. Papers report computing time and leave out most of the rest.
   - Evolve a fingertip in reality, as with the 75 printed grippers, but against the best bought pad and with the comparison committed beforehand. That would be the first fair test of computer against human design we know of.

6. **The smallest experiment.** *One joint, four ways to be late.* Use the servo rig already planned for rungs 2 and 3: two servos at about $20 each, a load cell and printed parts, under $150 (estimate), about one week.
   - The joint follows a moving target, then touches a plate that measures force, while its information is delayed on purpose by 0, 100, 250 and 500 ms.
   - Compare: (a) plain slow control; (b) the same, with its own state rolled forward by our fitted model; (c) plain, plus a local reflex that stops on a jump in load; (d) plain, plus a rubber pad. Also (e), plain but simply moving slower. Twenty new motions each. Commit the expected errors first.
   - *Keep* prediction if (b) at 250 ms comes within 20% of the error at zero delay. *Keep* the reflex if (c) halves the peak force.
   - *Drop* prediction if (e) does as well in the same time. *Drop* the reflex if the rubber pad does as well. *Drop* the whole idea if our model is too poor to roll 250 ms forward, because then rung 2 has failed first.

7. **Borrow.** Take the three tricks, leave the animal shapes: they plug into whatever else we choose and can be tested on hardware we need anyway. How sure: high for prediction across delay and for softness at the contact, medium for touch reflexes, low for rhythms, curiosity and computer-designed bodies.
