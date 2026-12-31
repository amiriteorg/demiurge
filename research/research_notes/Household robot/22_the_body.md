# The body of a household robot

Research note, 31 December 2026. "Maker" means the maker's own figure, which is a claim until somebody else measures it. "Estimate" means my own sum or judgement.

**Short answer.** A body on wheels, about 50 × 55 cm on the floor, with a column that lifts two arms from floor height to cupboard height, covers dishes, laundry, sorting and surface cleaning on one floor. Legs add only stairs, and today they cost load, running time and a safe way to fail. The hard numbers are 2 kg at 0.6 to 0.7 m per arm, and a shoulder that travels between about 0.65 and 1.2 m (1.5 m for a second cupboard shelf). Build it in steps of about $1,000 and $4,400. The one ready-made body near that price, at $8,790, has no independent test that I could find.

## 1. The space

### Takeaway

Design for a 75 cm door, a 90 cm hall, a 13 to 19 mm threshold, and hands from the floor to 1.5 m. The second cupboard shelf, at about 1.9 m, is the expensive part: it adds roughly 70% to the lift's travel.

### Cited Findings

- **Doors.** England's rules accept a clear opening of [750 mm when approached head-on from a 900 mm corridor](https://assets.publishing.service.gov.uk/media/5a7f8a82ed915d74e622b17b/BR_PDF_AD_M1_2015_with_2016_amendments_V3.pdf). German accessible housing asks for [at least 80 cm, or 90 cm for wheelchair users](https://nullbarriere.de/din18040-2-tueren.htm). The US accessibility standard asks for [815 mm](https://www.access-board.gov/ada/).
- **Halls and turning.** The same English document allows 900 mm halls, locally 750 mm for up to 2 m. A wheelchair needs a [1,525 mm turning circle](https://www.access-board.gov/ada/).
- **Thresholds.** At most [13 mm, or 19 mm if existing and bevelled](https://www.access-board.gov/ada/), in the US standard. The German guide wants none, and [1 cm at most where one can't be avoided](https://nullbarriere.de/din18040-2-tueren.htm).
- **Kitchens.** US counters are [914 mm high and 610 mm deep, with wall cupboards 305 mm deep hung at least 381 mm above](https://cutplan.ai/en/blog/standard-kitchen-cabinet-dimensions.html). IKEA's metric system is planned for [total heights of 208, 228 or 248 cm](https://www.ikea.com/gb/en/files/pdf/68/5b/685bdadb/metod-installation-guide.pdf), with [wall cupboards 37 cm deep](https://www.ikea.com/gb/en/files/pdf/f8/4f/f84f4466/metod-cabinets-guide.pdf).
- **Laundry.** The US standard puts the bottom of an accessible front-loader's opening at [380 to 915 mm](https://www.access-board.gov/ada/).
- **Where things are.** In a benchmark of 1,000 household activities, object heights cluster at [0.09, 0.49, 0.94 and 1.43 m](https://arxiv.org/html/2503.05652). These are simulated homes.
- **Weights.** A consumer group's small test found [mixed laundry loads of 2.4 to 4.9 kg, 3.8 kg on average](https://consumer.org.nz/articles/what-size-washing-machine-do-you-really-need). A standard robot test set lists [a 279 g plate, a 1,022 g full spray bottle and an 895 g drill](https://arxiv.org/pdf/1502.03143); its plate is metal, so china is heavier. The heaviest pot in the Mobile ALOHA kitchen tests was [1.4 kg](https://arxiv.org/html/2401.02117).
- **Floors.** US homes are designed for [40 lb/ft² (1.9 kPa), 30 in bedrooms, and a 300 lb point load on stairs](https://lawfilesext.leg.wa.gov/Law/WACArchive/2024/pdf/WAC%20%2051%20-%2051%20%20CHAPTER/WAC%20%2051%20-%2051%20-0301.pdf).

### Inferences

The geometry, for an arm that reaches 0.70 m from the shoulder to the object in its gripper. The base stops at the counter edge and the shoulder sits 0.15 m behind the robot's front. The cupboard shelf's middle is about 0.45 m behind the counter edge, so the arm must reach 0.60 m sideways before it reaches up at all. Shoulder height = hand height ± √(0.70² − sideways distance²).

| Place | Hand height | Sideways | Shoulder must be between |
|---|---|---|---|
| Object on the floor | 0.09 m | 0.40 m | 0 and 0.66 m |
| Lower dishwasher rack, washer drum (height estimated) | 0.35 m | 0.50 m | 0 and 0.84 m |
| Table | 0.75 m | 0.50 m | 0.26 and 1.24 m |
| Back of the counter, sink | 0.95 m | 0.60 m | 0.59 and 1.31 m |
| First cupboard shelf | 1.52 m | 0.60 m | 1.16 and 1.88 m |
| Second cupboard shelf | 1.88 m | 0.60 m | 1.52 and 2.24 m |

- Without the second shelf the shoulder travels about 0.50 m (0.66 to 1.16). With it, 0.86 m.
- **An arm that reaches only 0.60 m to the object can't use a wall cupboard over a counter**, whatever the lift does. Reach is worth more than a taller column. Check where a maker measures it: to the flange or to the fingertips.
- A 52 × 56 cm base passes a 75 cm door with about 10 cm on each side. Its diagonal is 76 cm, so it can turn on the spot in a 90 cm hall, but not with a basket held 40 cm in front. That favours a base that can also drive sideways.
- A 60 kg robot weighs half as much as the 300 lb (136 kg) point load that stairs must bear. Floors are not a limit.

**Target envelope:** 55 cm wide or less, 1.6 m tall or less when driving, hands from the floor to 1.5 m (1.9 m later), 2 kg per arm at 0.6 to 0.7 m, and 4 to 5 kg with both arms held close.

### Gaps

I found no drawing with rack heights above the floor for a dishwasher or the centre height of a washing machine door; measure real ones. Older doors can be narrower than any rule here. I couldn't open the European floor-load standard.

## 2. Legs or wheels

### Takeaway

No chore on the list needs legs, except work on another floor. Weave, Sunday, Hello Robot and the open projects chose wheels and a lift; 1X, Figure and Tau chose legs.

### Cited Findings

- **How many homes have stairs.** 49% of US households had [stairs inside the home](https://demomemo.blogspot.com/2016/11/most-homes-do-not-have-inside-stairs.html) in the 2015 housing survey (a blog quoting the survey). In the EU, [51% of people live in a house and 48% in a flat](https://ec.europa.eu/eurostat/web/interactive-publications/housing-2025).
- **Legged robots on stairs, seen by an outsider.** A reporter tested a cleaning service that uses a legged humanoid driven by a remote operator. It [struggled up eight entrance steps, and a carpeted staircase defeated it, so a person carried it](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/). On a second visit it climbed the same stairs without much help, and cleaned a kitchen and toilet acceptably.
- **Legged numbers (makers).** [Unitree G1](https://www.unitree.com/g1): $13,500 before tax and shipping, 35 kg, about 2 kg per arm, about 2 hours, and no programming access on the basic version. [1X NEO](https://www.1x.tech/neo): 30 kg, 8 kg arm load, about 4 hours, [$20,000 or $499 a month](https://www.1x.tech/order).
- **Wheeled numbers (makers).** [Isaac 1](https://www.weaverobotics.com/isaac-1): 8 hours, 2.03 m vertical reach, $7,999. [Unitree G1-D](https://www.unitree.com/G1-D): 6 hours, 4 kg per arm. [Stretch 4](https://hello-robot.com/stretch-4): 8 hours, 46 kg. The small [Unitree R1-D](https://www.unitree.com/R1-D) manages only 1.5 hours.
- **Failing safely.** Sunday says of its wheeled Memo that you can [cut the power in any state and it will not fall](https://www.sunday.ai/). For legged robots, a 2026 paper on fall protection starts from the fact that [falling humanoids experience high-energy impacts](https://arxiv.org/abs/2602.16511).
- **Energy.** A four-legged robot with wheels for feet had [three times the speed at 53% lower mechanical energy cost](https://arxiv.org/pdf/2405.01792) than a similar one that only walks (makers' test, different routes).
- **The case for legs.** Epoch AI writes that in homes humanoids [have the advantage of fitting human spaces](https://epoch.ai/blog/where-autonomy-works-evaluating-robot-capabilities-in-2026). NEO's first deliveries came on 29 December 2026, but [to friends and family only, with developers next](https://interestingengineering.com/ai-robotics/1x-neo-humanoid-robot-first-delivery).

### Inferences

- A 35 kg body whose centre of mass falls 0.7 m releases about 240 J (35 × 9.81 × 0.7). A 50 kg wheeled robot at 0.25 m/s carries 1.6 J.
- About half of homes have stairs, but the kitchen, table and living room are usually on one floor. The chores that truly cross floors are carrying laundry and cleaning the stairs. A person can carry a basket.
- NEO's 8 kg arm at 30 kg shows that legs and strong arms can go together. If it works in ordinary homes, this section changes.

### Gaps

No independent run-time, fall-rate or load test of any home humanoid turned up. I found no measured share of chores that need stairs.

## 3. One arm or two

### Takeaway

One arm can do more than expected: fridge, wiping, trash, even part of the dishwasher. Folding, bagging, baskets and heavy pots need two. Buy two, but teach one-armed skills first.

### Cited Findings

- In daily life, [57% of grasps use both hands](https://h2t.iar.kit.edu/pdf/HaasEndrikat2024.pdf), 28% the right and 15% the left (right-handed people, quoted in a review). Simply [moving an object was about 15% two-handed](https://www.homepages.ucl.ac.uk/~ucacyna/papers/bimanual-jmb.pdf) in the cooking and eating cases of another.
- The one-armed [TidyBot++](https://arxiv.org/html/2412.10447), running learned skills in real homes, opened a fridge 10/10, wiped a counter 9/10, took out trash 10/10, loaded a dishwasher 7/10, loaded laundry 7/10 and watered a plant 6/10. Makers' own test, 50 to 100 demonstrations per task.
- Two arms share weight: Mobile ALOHA lifted a [1.4 kg pot with arms rated for 750 g each](https://arxiv.org/html/2401.02117).
- Against two: in a 2026 simulation benchmark, [adding a second plate or a second hand lowered success](https://arxiv.org/html/2610.07594).
- In the TidyBot++ paper, one task succeeded [9 times in 10 on a base that could drive sideways, against 4 in 10 on one that couldn't](https://arxiv.org/html/2412.10447). Its demonstrations took 27 seconds instead of 65.

### Inferences

| Chore | One arm | Two arms |
|---|---|---|
| Sort small things, wipe, load cups and plates | Yes | Faster |
| Empty a washer, carry single items | Yes, slowly | Better |
| Fold clothes, hold a bag open, scrub a held pan | Poor | Needed |
| Lift a 3 to 5 kg basket or a full pot | No | Needed |

A lift and a sideways-driving base replace some of what a second arm or a sixth joint would do, and they are cheaper.

### Gaps

No study I found splits household chores into one-handed and two-handed by time.

## 4. Payload against reach

### Takeaway

Holding 2 kg at 0.7 m takes about 24 N·m at the shoulder, all day. Cheap servos can't do it, and most published payloads are short holds. A spring cuts the motor's share to 7 N·m or less. Arms that swing horizontally avoid the problem.

### Cited Findings

- **OpenArm 2.0**, from $6,500: "4.1 kg nominal" means [held for one minute with the arm stretched out](https://www.cnx-software.com/2026/09/30/openarm-2-0-an-open-source-7-dof-robot-arm-with-qdd-joints-bilateral-force-feedback-in-hand-camera/). Shoulder motors: 20 N·m rated, 40 peak. Reach 606 mm.
- **reBot B601**: [1.5 kg or 2.5 kg depending on motors, with a reach near 760 mm](https://github.com/Seeed-Projects/reBot-DevArm), but for work the maker recommends 70% of that reach, or about 0.53 m.
- **RobStride RS04** motor, $255: [40 N·m rated, 120 peak](https://www.seeedstudio.com/Robostride-04-Actuator-p-6775.html). Its [manual](https://raw.githubusercontent.com/RobStride/Product_Information/main/Product%20Literature/CAN2.0/RS04/RS04User%20Manual261223.pdf) gives 28.5 N·m without a time limit.
- **SO-101 class.** The 12 V servo stalls at [30 kg·cm, or 2.9 N·m](https://github.com/TheRobotStudio/SO-ARM100). An outside group measured the arm giving way at [18.5 N with four-wall prints and 11.1 N with two-wall prints](https://arxiv.org/html/2603.09051) (5 tries each), and calls 1 kg usable.
- **AlohaMini2**: [1 kg at 52 cm](https://github.com/liyiteng/AlohaMini) (maker), with shoulder servos that [stall at 95 kg·cm](https://raw.githubusercontent.com/liyiteng/AlohaMini/main/AlohaMini2/docs/BOM.md), or 9.3 N·m.
- **Horizontal arms.** AhaRobot's makers lay the arms flat and let the lift do the vertical work, because ordinary arms ["must continuously counteract gravity at the shoulder and elbow"](https://arxiv.org/html/2503.10070). Stretch does the same [with a telescope](https://docs.hello-robot.com/stretch-4-safety-guide/stretch-4-safety-guide.md).

### Inferences

My sum: the moving arm weighs 3.0 kg with its centre at 0.35 m; the forearm and gripper weigh 1.5 kg; the elbow is halfway. Shoulder torque = 9.81 × (3.0 × 0.35 + load × 0.70). The spring is set to carry the arm plus 1 kg.

| Load at 0.7 m | Shoulder, no spring | Shoulder motor with spring | Elbow, no spring |
|---|---|---|---|
| 0 kg | 10.3 N·m | −6.9 | 2.6 N·m |
| 1 kg | 17.2 | 0 | 6.0 |
| 2 kg | 24.0 | 6.9 | 9.4 |
| 3 kg | 30.9 | 13.7 | 12.9 |

- Heat grows with torque squared, so the spring cuts the shoulder's heat at 2 kg by (24.0 / 6.9)² ≈ 12.
- OpenArm at full stretch: with an assumed 4 kg of moving arm, 20 N·m leaves about 1.4 kg to hold without a time limit, a third of the headline figure.
- One RS04 per shoulder holds 2 kg without a spring, with 4 N·m to spare.
- An AlohaMini2 shoulder needs about 8 N·m for 1 kg at full reach (with an assumed 1.2 kg arm). That is close to stall, so it is a lift of seconds, not a pose to hold.
- **Working rule:** plan with a third of a published payload at full stretch until a one-hour hold test says otherwise. Carry close to the body.

### Gaps

I found no independent hold-until-hot test of any of these arms.

## 5. What can be bought at the end of 2026

### Takeaway

Under $5,000, a wheeled body with two arms means open plans and your own labour. The first ready-made one with a lift and programming access costs $8,790. Consumer products exist only in California or on waiting lists.

### Cited Findings

Makers' figures unless noted.

| Body | Price, who can buy | Size and mass | Hand reach, load per arm | Notes |
|---|---|---|---|---|
| [LeKiwi](https://raw.githubusercontent.com/SIGRobotics-UIUC/LeKiwi/main/BOM.md) | About $480 to $500 in parts | One SO-101 arm on three wheels | Low, no lift | Open |
| [XLeRobot](https://xlerobot.readthedocs.io/en/latest/) | About $660 in parts | IKEA trolley, 12 kg | Fixed height, under 1 kg | Open; outside check below |
| [AlohaMini2](https://raw.githubusercontent.com/liyiteng/AlohaMini/main/AlohaMini2/docs/BOM.md) | $1,097 in parts, $820 without leader arms | Prints on a 256 mm printer | 52 cm, 1 kg; lift | Open; lift travel not stated |
| [AhaRobot](https://arxiv.org/html/2503.10070) | "$1,000", or $1,800 with computer | 55 × 50 × 155 cm, 51 kg | Floor to high, 75 cm, 1.5 kg | Open; others [couldn't confirm the cost](https://arxiv.org/html/2603.09051) and put it near $2,000 |
| [HEI ReBot Lift](https://github.com/lipengdong/hei-rebot-lift) | [¥31,374](https://raw.githubusercontent.com/lipengdong/hei-rebot-lift/main/hardware/HEI_ReBot_Lift_BOM.md), about $4,400 | Sheet metal, four omni wheels | 800 mm lift screw, 1.5 kg arms | Open, full drawings, Chinese suppliers |
| [TidyBot++](https://arxiv.org/html/2412.10447) | About $5,400, base only | 50 × 54 cm, 34 kg | No lift | Open |
| [YOR](https://arxiv.org/html/2602.11150) | $9,207 in parts | Small swerve-wheel base | Shoulder 0.60 to 1.24 m, 1.5 kg | Open |
| [Unitree R1-A7-D](https://www.unitree.com/R1-D) | [$8,790 plus about $541 US shipping, in stock](https://www.roboticscenter.ai/store/product/unitree-r1-a7-d-without-hand) | 52 × 44 cm, 0.68 to 1.60 m, 32 kg | 3 to 5 kg at most, depending on posture | Open interface; hands extra |
| [Weave Isaac 1](https://www.weaverobotics.com/isaac-1) | $7,999 or $449 a month; California first, wider US 2027 | 52 × 56 cm, 0.91 to 1.75 m | 2.03 m high, 0.97 m out | Laundry and tidying; people help remotely |
| [Stretch 4](https://hello-robot.com/stretch-4) | [$29,950](https://hello-robot.com/) | 45 cm round, 46 kg | One arm, 2.5 kg stretched | Open; [not intended for consumers at home](https://docs.hello-robot.com/stretch4-hardware-guide/stretch-4-hardware-guide.md) |
| [Galaxea R1 Lite](https://www.roboticscenter.ai/store/product/galaxea-r1-lite) | Quote, back-ordered | 60 × 60 cm, 96 kg | 3 kg at 0.6 m | No brakes |
| [Reachy 2](https://www.pollen-robotics.com/reachy/) | [About $75,000](https://arxiv.org/html/2503.10070) | 1.36 to 1.66 m, 50 kg | 3 kg | Open |
| [Dexmate Vega](https://www.dexmate.ai/product/vega) | Price not found | 135 kg, 20 hours | Floor to 2.26 m, 5 kg | Heavy for a home |
| [Unitree R1](https://www.unitree.com/R1), legs | From $4,900 | 1.23 m, 27 to 29 kg, about 1 hour | Short arms | Programming only on the EDU version |

- **Not for sale:** [Figure 03](https://www.figure.ai/figure) and [Sunday Memo](https://www.sunday.ai/), which is in a beta that did laundry only. The Mobile ALOHA line ($32,000) [can't reach below 65 cm](https://arxiv.org/html/2401.02117). AgileX sells the [PiPER arms](https://www.roboticscenter.ai/store/product/agilex-piper) that YOR uses. [Berkeley Humanoid Lite](https://arxiv.org/abs/2504.17249) is an open, printed walking robot for research, not chores.
- **Independent checks are thin.** A reviewers' guide of 21 December found [no independently verified record of a retail humanoid doing a range of chores on its own](https://robopulse.net/guides/humanoid-robots-household-chores/). For the R1-A7-D I found shop pages and specification lists only.
- **What outsiders found in XLeRobot.** A university group measured that the original wiring [couldn't carry peak loads, so the computer often shut down during two-arm work](https://arxiv.org/html/2603.09051). It also warns of flexing links and early motor wear. Its version, with an onboard computer, cost about $1,200.
- **US rule.** Since 28 July 2026, foreign-made networked mobile robots over 4.4 lb [can't get new US radio approval; models approved earlier can still be sold](https://physicalaiguide.com/guides/fcc-foreign-robot-covered-list-us-access/).

### Inferences

Teams working apart arrived at nearly the same shape: 50 to 56 cm wide, folding to under 1 m, reaching about 2 m, 1.5 to 4 kg per arm. That agreement says more than any single demo.

### Gaps

One [listing site](https://ui44.com/robots/unitree-r1-a7-d) shows the R1-A7-D at $100,000 and sold out in the maker's shop, which looks like a placeholder but contradicts the reseller. I couldn't confirm its US approval, whether OpenArm's $6,500 covers one arm or two, or a price for G1-D.

## 6. Building it

### Takeaway

Buy the lift, wheels, motors, battery and shafts. Print brackets, covers and grippers. A desk leg is the cheapest lift, but slow and rated to run 10% of the time.

### Cited Findings

- **Desk legs.** YOR lifts both arms with a [$165 standing-desk leg at up to 35 mm/s](https://arxiv.org/html/2602.11150). It locks itself when the power fails, and the authors say such legs are typically tested for 10,000 cycles. One manufacturer rates its frames for [2 minutes on, 18 minutes off](https://standingdeskmanufacturer.com/dual-motor-standing-desk-frame/).
- **Faster lifts.** AhaRobot moved from screws, which were [too slow, to a belt with 1,250 mm of travel](https://arxiv.org/html/2503.10070). Its authors say early robots without a lift couldn't recover dropped objects.
- **Wheels.** A hub motor (motor inside the wheel) costs [$65 and gives 0.96 N·m rated, 2.0 at stall](https://www.waveshare.com/ddsm115.htm). YOR's four steerable wheel modules cost [$2,700](https://arxiv.org/html/2602.11150). Omni wheels, with rollers on the rim, [vibrate, and cross thresholds worse than casters](https://arxiv.org/html/2412.10447).
- **Printers.** The [A1](https://us.store.bambulab.com/products/a1) and [P1S](https://us.store.bambulab.com/products/p1s) both print 256 mm cubes. Bambu's guide wants an [enclosed printer for ABS, ASA, nylon and polycarbonate](https://wiki.bambulab.com/en/general/filament-guide-material-table), so those belong on the P1S. Fibre-filled plastic also needs a hardened nozzle.
- **Heat.** PLA starts to give under load at [57 °C](https://wiki.bambulab.com/en/filament/pla), ASA at [100 °C](https://us.store.bambulab.com/products/asa-filament), carbon-filled nylon at [186 °C](https://us.store.bambulab.com/products/pa6-cf). The nylon loses strength when damp: 151 MPa dry, 95 wet.
- **Creep** (slow sagging under constant load). After one week at 20 °C under a small load, printed PLA behaved [only 56% as stiff as its data sheet says, and was still sagging](https://arxiv.org/pdf/2302.11240v2). One long-term specimen.
- **Walls beat infill.** Four walls instead of two raised the load an arm bore by [67% for 11% more weight](https://arxiv.org/html/2603.09051).

### Inferences

- **Desk leg against chores.** A 0.6 m stroke at 35 mm/s takes 17 seconds. At 10% duty that is about 21 full strokes an hour. Unloading 40 items from a low rack to a high cupboard needs up to 80 strokes, or nearly four hours. At 100 strokes a day, 10,000 cycles last 100 days if one stroke counts as one cycle. So use a desk leg to learn, then a belt with a counterweight or gas spring.
- **A counterweight saves heat.** Lifting 20 kg at 0.25 m/s takes about 50 W without one.
- **Thresholds.** Climbing a square 13 mm step with 10 cm wheels under a 60 kg robot takes roughly 3 N·m per wheel with four driven wheels. The $65 hub motor stalls at 2. Use a stronger motor, a lighter robot or a small ramp. (Corrected: this said larger wheels, but they need more torque, not less. See [note 24](24_doors_driving_lifting_tau.md#3-finding-the-way).)
- **Metal or bought:** column, shafts, wheel hubs, shoulder plate, battery, brakes and anything that holds a hot motor. **Printed:** cable guides, camera mounts, covers, forearm shells, soft gripper fingers. Design printed load paths for half the data-sheet stiffness, and keep PLA away from dishwashers and motors.

**Bill of materials in three steps.** Rows with a source are linked above; the others are estimates.

| Part | About $1,000 (AlohaMini2) | About $4,400 (HEI ReBot Lift) | About $12,000 (YOR base, stronger arms) |
|---|---|---|---|
| Base and lift | $344 | $430 motors, $130 wheels, $60 lift screw, $290 sheet metal | $2,700 wheels, $175 desk leg; $400 belt lift later (estimate) |
| Two arms | $461 | $2,060 | From $6,500 (OpenArm, if that price is for two) |
| Teaching device | $277 leader arms | $360 VR headset | $360 VR headset |
| Computer | In the base price (Raspberry Pi) | $530 Jetson | $530 (estimate) |
| Battery, charger | In the base price | $75 | $350 |
| Frame, wiring, screws, filament | About $120 (estimate) | About $450 (the rest of the list) | About $700 (estimate) |
| Stop button, fuses, spares | $50 (estimate) | $100 (estimate) | $300 (estimate) |
| **Sum** | **About $1,250** (about $970 without leader arms) | **About $4,500** | **About $11,600 to $12,000** |

Yuan prices are converted at 7.2 to the dollar, before shipping and tax.

### Gaps

No creep figure for printed PETG, no measured life for a desk leg on a robot, and no outside build report for HEI ReBot Lift. I didn't price used wheelchair bases.

## 7. Safety in a home

### Takeaway

A slow wheeled robot with its weight at the bottom is the safest body here, but I found no cheap one certified for homes. Tipping is the risk that design can remove first.

### Cited Findings

- **Even the careful maker warns.** Hello Robot's guide says Stretch [can topple onto a person, won't stop at stairs, rolls freely on ramps, and must stay 3 m from ledges; its joints can trap or crush; people and animals nearby need constant supervision](https://docs.hello-robot.com/stretch-4-safety-guide/stretch-4-safety-guide.md).
- **Standards.** ISO 13482 covers personal care robots. Its second edition, for service robots generally, [reached the publication stage in November 2026](https://bds-bg.org/en/project/show/iso:proj:83498). The industrial standard ISO 10218 [leaves consumer robots out, and the one for robots that balance is still a draft](https://physicalaiguide.com/guides/robot-safety-standards-working-near-people/). UL 3300 is [aimed at commercial use](https://www.ul.com/thecodeauthority/knowledgecenter/when-robots-leave-factory-code-authority-safety-checklist-service-robots). New EU machinery rules [apply from 20 January 2027](https://eur-lex.europa.eu/EN/legal-content/summary/machinery-safety-requirements.html) (from this project's first round; the page didn't load today).
- **A low-risk yardstick.** The 2025 industrial standard ends its lower class at a [10 kg arm, 50 N and 250 mm/s](https://www.arxiv.org/pdf/2602.17822), according to a paper on it. YOR caps itself at [0.25 m/s](https://arxiv.org/html/2602.11150).
- **Doors push back.** The US limit for an accessible interior door is [22 N](https://www.access-board.gov/ada/guides/chapter-4-entrances-doors-and-gates/); other doors may need more.

### Inferences

Tipping, with a 3 kg arm holding 2 kg at 0.8 m from the robot's centre and 1.0 m high. "Edge" is the distance from the centre to the nearest tipping line; the body's own centre of mass is at 0.35 m.

| Body without that arm | Edge 0.15 m | Edge 0.22 m |
|---|---|---|
| 15 kg | Already on the point of tipping | Tips at a 14 N pull |
| 30 kg | 23 N | 47 N |
| 45 kg | 45 N | 79 N |

- A light robot can hold the plate but not open the door. **Aim for 30 kg or more, with the battery at the bottom.**
- A round base with three wheels, each 25 cm from the centre, has its edge only 12.5 cm away. Four wheels near the corners of a 50 cm square put it at about 22 cm.
- Without brakes, cutting the power drops the arm. A stop button should halt motion and hold, with a self-locking or braked lift.
- **Rules from the first day:** 0.25 m/s near people, force limits in the motor drivers, a wireless stop, and covers over the lift channel. No unattended runs. Children and pets stay out of the room. Close off stairs, and don't trust software to see them. Use a battery pack with built-in protection, charged in sight. Start with plastic dishes.

### Gaps

I found no injury data for such robots and no clear battery rule for a home-built one. I didn't read the paid standards.

## What this means for Demiurge

**Now (3 months, about $120 to $1,250).**

1. Measure before building: every door, hall, threshold, rack, drum and shelf the robot should serve. Then push a 55 × 55 × 150 cm cardboard box on casters along the routes. Cost: nothing. Prediction to commit: it passes every door on one floor.
2. If one working SO-101 arm is at hand, add a second ([about $122 in parts](https://github.com/TheRobotStudio/SO-ARM100)). Two fixed arms on a table can already sort and practise folding.
3. Build the [AlohaMini2](https://github.com/liyiteng/AlohaMini) base and lift first (about $344), test it alone with a dead weight, then add its arms ($461). Print with four walls. It is light and has three wheels, so ballast it low and keep it off doors. Four measurements decide what follows: lift strokes per hour, the pull that tips it, sideways drift on carpet and thresholds, and how long the shoulder holds 0.5 kg and 1 kg before it overheats.

**Next (12 months, about $4,400).** Build one body of the [HEI ReBot Lift](https://github.com/lipengdong/hei-rebot-lift) kind: four wheels at the corners, 30 kg or more, 0.8 m of lift, two arms with 0.75 m reach. Choose the 2.5 kg reBot version if the budget allows, and add a shoulder spring once the load is known. Expect it to do floor, rack, table and counter work; at the maker's recommended 0.53 m it reaches wall cupboards only with light things at full stretch. Fallback: the [Unitree R1-A7-D](https://www.roboticscenter.ai/store/product/unitree-r1-a7-d-without-hand) at $8,790 plus shipping, if building would take more than about two months. Before paying, get written answers on four points: arm control at joint level, load held for an hour, delivery and approval in the destination country, and the price of grippers.

**Later ($8,000 to $12,000).** Stronger arms on a belt lift with a counterweight, reaching the second shelf. Or a finished product such as Isaac 1 as a yardstick, if it ships where it is needed and outsiders have tested it.

**What not to buy now.**

- A legged humanoid for chores. G1 at $13,500 brings about 2 kg per arm, two hours, and no programming access on the basic version.
- Stretch 4 at $29,950, unless a supported research platform with one arm is exactly what is wanted.
- OpenArm arms before a lift and base have proved themselves.
- Human-like hands. The cleaning company in section 2 uses claws because [humanlike hands apparently aren't durable enough](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/).

**What would change my mind.**

- *Towards legs:* an outside test of NEO or another humanoid doing chores for weeks in several ordinary homes without remote help, or a home where most chores cross stairs.
- *Towards buying:* an independent teardown or hold test of the R1-A7-D.
- *Towards horizontal arms like AhaRobot's:* if the shoulder test shows heat, not learning, limits the work.
- *Towards one arm:* if folding is dropped and the first year is only dishes and sorting.
