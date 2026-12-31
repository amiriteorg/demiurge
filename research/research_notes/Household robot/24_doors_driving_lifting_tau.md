# Doors, driving, lifting more than 2 kg, and what Tau Robotics shows

Research note, 31 December 2026. The owner set three requirements: no stairs, but the robot has to open doors, find its way, and lift
more than 2 kg. They also pointed to Tau Robotics. "Maker" means the maker's own figure. "Computed" means our sums, from
[`body_sizing.py`](../../body_sizing.py) and [`arm_torque.py`](../../arm_torque.py). Nothing here was measured by us.

**Short answer.** All three can be done on wheels. The body gets heavier (about 45 kg), the arms get the 2.5 kg version and a spring at
the shoulder. The price goes from about $4,400 to about $5,800. The sales figure "2.5 kg" is a lift of minutes, so the spring is
what makes it a working load, and one motor on a bench can test that first.

## 1. Tau Robotics: people already pay for this

### Findings

- Tau sells home cleaning by humanoids in the San Francisco Bay Area and Los Angeles, [by invitation](https://www.tau-robotics.com/). Two
  robots come for one to three hours. The standard price is [$50 per robot and hour](https://www.tau-robotics.com/service-terms); it
  began at $30 on 30 July 2026.
- **A person drives each one.** The terms of 24 November say: ["The robot is not autonomous. A person is controlling
  it."](https://www.tau-robotics.com/service-terms) A founder says it can [vacuum and mop without
  help](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/). Nobody outside has confirmed that.
- The robots are [modified Unitree G1](https://humanoid.guide/tau-robotics-humanoids-clean-homes-for-30-an-hour-with-help/) with two printed
  claws. Human-like hands [weren't durable enough](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/).
- One customer's hour with two robots: dining room, living room, kitchen and a toilet, [about 80 % of one
  floor](https://read.corematter.com/p/tau-robotics-humanoid-house-cleaning-review-san-francisco). Vacuuming, mopping and wiping went "almost as well as
  a human". Toys, a pillow and socks were hard. Two people take about 2.5 hours for the whole home, for $200 to $220.
- Another reporter saw [about four minutes for one towel](https://humanoid.guide/tau-robotics-humanoids-clean-homes-for-30-an-hour-with-help/) and
  just over one for trousers, a smooth glass that was hard to grip, and heard of a broken dish (MarketWatch, read second-hand).
- **Legs are where it fails.** It climbed eight outside steps ["as if it were
  drunk"](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/) and had to be carried up the last indoor ones. The battery
  lasts [about an hour](https://read.corematter.com/p/tau-robotics-humanoid-house-cleaning-review-san-francisco).
- One visit ended early because the operator's equipment overheated. Without the link, the robot can't work.
- Every visit is recorded, and Tau [may sell the recordings](https://www.tau-robotics.com/service-terms).
- The founder, Alexander Koch, also designed the [$250 printed arm](https://github.com/AlexanderKoch-Koch/low_cost_robot) with a leader arm that came
  before today's cheap arms such as ours.

### What we take from it (our judgement)

1. **The hand isn't the missing part.** Two claws and about 2 kg per arm clean a kitchen today when a person decides. What is missing is
   the deciding, and touch.
2. **Steering first makes a body useful on its first day.** Each job then goes over to the robot when its odds are good enough.
3. **The number to beat is 60 minutes of steering per hour of work.** That is what Tau's terms and the October visit describe. We will
   report ours the same way.
4. No stairs removes the part that costs them most.
5. Our recordings stay at home.

## 2. Doors

### Findings

- Force at the handle, one kitchen, a luggage scale: [dishwasher 49 N, oven 47, freezer 29, fridge 26](https://arxiv.org/abs/2611.32967).
- A US accessible inside door may need [22 N at most](https://www.access-board.gov/ada/). Most homes don't have to meet that.
- [20 unseen doors](https://arxiv.org/abs/2504.09358) in several buildings: 90 % opened, and about half without feeling. The robot felt "push or pull"
  through its own motor current, without a force sensor (makers).
- With [under an hour of practice per door or drawer](https://arxiv.org/abs/2401.14403), success went from 50 to 95 % (makers).
- Five known doors: [97 %. Similar ones it hadn't seen: 81 %](https://arxiv.org/abs/2608.20251) (makers).

### Computed

- We design for 60 N at 1 m height. A body with wheels 22 cm from its middle then needs at least 32 kg to stay down, or
  **48 kg with a margin of 1.5**. A dishwasher at 49 N needs 22 or 34 kg.
- **The arm holds on, and the wheels pull.** 60 N needs a floor grip of only 0.14.
- **The lift brings the shoulder level with the handle.** If the shoulder is 30 cm above it, the pull adds 18 N·m; level, almost none.

### Gaps

- Doors that close by themselves and open towards the robot are the hard case. We found no success rate for them alone.
- The real doors. A luggage scale at each handle, the clear width and the height of the threshold settle all of this.

## 3. Finding the way

### Findings

- In six homes it had never seen, a robot built from separate parts found the named thing [90 % of the time. One trained end to end managed
  23 %](https://arxiv.org/abs/2212.00922), after 77 % in simulation (makers).

### What we take from it

Driving around is the most borrowed part of the robot: a laser scanner low down, a depth camera for what it can't see (table tops,
glass), and ready-made mapping software. We test it, we don't invent it. Doors and moved chairs are ours.

### Computed

- A square 13 mm threshold takes about 3.5 N·m from each of four 152 mm wheels, at 61 kg with arms and load. A printed ramp 10 cm long
  brings that to 1.5.
- **Bigger wheels don't lower the torque.** It rises, from 2.9 N·m at 100 mm to 3.9 at 200 mm; what falls is the grip they need. Note 22
  suggested larger wheels as a cure, which is wrong for the motor. The ramp is the cure.

## 4. Lifting more than 2 kg

We read "more than 2 kg" as **3 kg in one hand at 60 cm**, and 10 kg in both hands held close, such as a basket of wet laundry. That is our
reading, not the owner's number.

### A payload on a data sheet is a lift of minutes

[`arm_torque.py`](../../arm_torque.py) reads the maker's own model of the reBot arms, with every part's mass, and works out the shoulder.

| Arm, load | Shoulder, stretched out | Shoulder, at 70 % of its reach | Motor: rated, peak |
|---|---|---|---|
| B601-DM, 1.5 kg | 27.0 N·m | 17 | [9, 27](https://www.seeedstudio.com/DM4340P-Actuator-p-6663.html) |
| B601-RS, empty | 15.0 | 8 to 9 | [11, 36](https://www.seeedstudio.com/Robostride-06-Actuator-p-6668.html) |
| B601-RS, 2.5 kg | 33.5 | 21 to 22 | 11, 36 |
| B601-RS, 3 kg | 37.2 | 24 to 25 | 11, 36 |

**The maker's test agrees.** The DM arm at 1.5 kg needs exactly its motor's peak when stretched out, and there it
[overheated after 3 minutes, and after 18 at 70 % of its reach](https://github.com/Seeed-Projects/reBot-DevArm/blob/main/hardware/reBot_B601_DM/performance_testing/Performance_Testing.md).
The RS arm sits at the same multiples of its rating, so we expect about the same times. That is inferred; we found no heat test of it.

### A spring changes that

For 3 kg at 60 cm the shoulder needs 30 N·m: 12 for the arm, 18 for the load. A spring that carries the arm and half the load leaves
the motor **9 N·m, up or down, whether the hand is full or empty**. Heat falls to about 9 %.

| Shoulder motor | Without a spring | With it |
|---|---|---|
| RS06, the one in that arm ($210) | 2.7 times its rating | 0.8 times |
| [RS04](https://www.seeedstudio.com/Robostride-04-Actuator-p-6775.html) ($255), 28.5 N·m without a time limit | 1.04 times | 0.3 times |

- The elbow has the same problem: 15 to 18 N·m for 3 kg, against 11 rated. It needs its own spring, or short lifts.
- 10 kg in two hands, 30 cm out, takes 23 N·m per shoulder without a spring.
- The spring has to follow the arm's angle, and it pushes the arm up when the power goes. Both belong in the test.

### What can be bought

| Arms | In one hand (maker) | Reach | Price for two |
|---|---|---|---|
| [reBot B601-RS](https://www.seeedstudio.com/reBot-Arm-B601-RS-Bundle-p-6898.html) | 2.5 kg, best within 70 % of the reach | 75 cm | About $3,500 (from search results: $1,700 to $1,800 each, without power supply) |
| [OpenArm 2.0](https://github.com/enactic/openarm) | 4.1 kg for one minute, gripper included | 61 cm | $6,500 |
| Whole robot: [Unitree R1-A7-D](https://www.roboticscenter.ai/store/product/unitree-r1-a7-d-without-hand) | 3 to 5 kg, depending on posture | About 56 cm without hand | $8,790 without hands |

The base and lift come from the [HEI ReBot Lift](https://github.com/lipengdong/hei-rebot-lift). Its [parts
list](https://raw.githubusercontent.com/lipengdong/hei-rebot-lift/main/hardware/HEI_ReBot_Lift_BOM.md) is ¥31,374, of which ¥14,800 are two DM arms. What
remains is ¥16,574, about $2,300, with computer and headset. With two RS arms that makes **about $5,800**, before springs, ballast and shipping.

From its published model: the wheels stand 45 cm apart, so it is about 58 cm across, which leaves 8 cm on each side of a 75 cm door. The
lift travels 70 cm. It needs ballast to reach 45 kg; we found no weight for it on a scale.

## 5. A US rule about foreign robots

Since 28 July 2026, new models of foreign-made robots that move by themselves [can't get the FCC approval needed for sale in the
US](https://www.fcc.gov/covered-list-faqs-robots-inverters). Models approved before that date may still be sold and used. The rule covers mobile robots
over 4.4 lb with a sensor, a network link and control software. Fixed arms for industry are left out by name, and it doesn't mention
motors for robots.

So it can touch the Unitree body, and less likely arms bought on their own. We haven't confirmed whether the R1-A7-D was approved in time.
It matters only for a buyer in the US.

## What would change this

- The shoulder test: if the RS06 with a spring can't hold 3 kg at 60 cm for an hour below its temperature limit, use the RS04.
- The real doors: more than 60 N at a handle, or less than 70 cm of clear width.
- What the owner wants lifted. Above about 5 kg in one hand, none of the arms in the table is enough.
