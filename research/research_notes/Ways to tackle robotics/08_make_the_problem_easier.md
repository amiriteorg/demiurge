# Make the problem easier: change the surroundings, or share the work with a person

Two ways that leave the robot as it is. **(A)** Change the place, the object or the process, so an ordinary machine is good enough. **(B)** Let a person do the hard part, nearby or from far away.

**Short answer.** Changing the process has bought the largest gains we found: 3 to 18 times the output per worker. Changing only the surroundings of the same robot bought about 5 to 43 percentage points of success. One moment of human judgement can turn 0 of 15 into 13 of 15. Neither is general robotics by itself. Both become honest tools once the aids and the help are **counted and then taken away**.

**Labels.** *Independent*: tested by someone other than the maker. *Own test*: tested by the people who built it. *Company claim*: a press statement, filing or marketing page. *Computed*: our own sum. *Inference*: our own reasoning. All results are from the real world unless marked *simulation*. Links to doi.org were read as abstracts, except the towel paper.

---

## 1. What did changing the surroundings buy in history?

### Takeaway

The famous successes didn't imitate the worker. They changed the job so the hard part vanished, and the gain was several-fold. But the change had to run through the whole chain, and at least one celebrated case (the barcode) paid back slowly.

### Cited Findings

| Change | Before | After | Gain | Kind of evidence |
|---|---|---|---|---|
| Shipping container, UK and Europe, 1965 to 1970/71 | 1.7 tons per hour of dock labour | 30 | about 18 times (computed) | [McKinsey 1972, compiled by economists](https://www.nottingham.ac.uk/gep/documents/papers/2013/2013-02.pdf) |
| Loading the first container ship, 1956 | $5.86 per ton loose | $0.158 per ton | about 37 times (computed) | [Economists' history](https://www.nottingham.ac.uk/gep/documents/conferences/2011/korea-conf-november/daniel-bernhofen.pdf) |
| Electric washing, 38 lb load | about 4 hours | 41 minutes | about 6 times (computed) | [Study of 12 farm households in 1945 and 1946, one woman reported in detail](https://www.jeremygreenwood.net/papers/engines.pdf) |
| Shelves come to the picker (Kiva) | 200 to 400 items per hour with conveyors | 600, over 700 at one customer | 1.5 to 3 times | [Company claim, via IEEE Spectrum](https://spectrum.ieee.org/amp/three-engineers-hundreds-of-robots-one-warehouse-2650250959) |
| The same at Amazon | 100 items per hour | at least 300 | 3 times | [Press report, via a trade magazine](https://www.mmh.com/article/amazons_big_bet_on_kiva_systems_needs_a_big_payoff) |
| Barcode scanners in US food shops, 1970s | | | 4.5% more output per worker in the first years | [Independent, census data](https://doi.org/10.3386/w17825) |
| Milking robots, farms milking three or more times a day | about 15 full-time hired workers | about 3 | up to 5 times, but the farms chose for themselves and differ in size | [Farm survey, about 660 replies](https://ageconsearch.umn.edu/record/348932/files/Automatic%20Milking%20Systems.pdf) |
| Redesign for easy assembly | | | median 48% fewer parts in 17 cases | [Vendor's own selection](https://www.dfma.com/resources/studies.asp) |

- The container needed "complementary changes in cranes, ships, ports, trucks, trains and storage facilities". The metal box alone was not the invention ([same source](https://www.nottingham.ac.uk/gep/documents/papers/2013/2013-02.pdf)). Time in port fell from three weeks to 18 hours ([shipping company's figures](https://www.nottingham.ac.uk/gep/documents/conferences/2011/korea-conf-november/daniel-bernhofen.pdf)).
- The early barcode gain was small next to its fixed cost, which held back adoption ([same study](https://doi.org/10.3386/w17825)).
- Kiva's robots found their way with printed codes stuck on the floor **1 metre apart**. A 10,000 m² site cost $4 to $6 million, and moving a whole site meant laying new stickers. When asked why people still did the picking, a founder said that robot arms couldn't match human hands on so many shapes ([IEEE Spectrum](https://spectrum.ieee.org/amp/three-engineers-hundreds-of-robots-one-warehouse-2650250959)).
- Smarter software still paid **after** the process had changed. A better planning method cut driving per item by 62% and the number of robots needed by 31%, worth about half a billion dollars ([Amazon's own paper](https://courses.ie.bilkent.edu.tr/ie479/wp-content/uploads/sites/16/2024/11/Algorithm-for-Robotic-Picking-in-Amazon-Fulfillment-CentersEnables-Humans-and-Robots-to-Work-Together-Effectively.pdf)). These sites also held 40% more stock.
- The IBM Proprinter, a printer from the 1980s, was designed for simple straight-down assembly. The result needed [no tools, only a pair of hands](https://hackaday.com/2021/02/03/retrotechtacular-design-for-assembly-1980s-style). A redesign for robots can make the robot unnecessary.
- A milking robot costs about €120,000 per unit (2003 price) and serves 50 to 70 cows. It can afford to be slow, about 7.5 cows per hour, because the cows come by themselves, day and night ([Wikipedia, secondary](https://en.wikipedia.org/wiki/Automatic_milking)).
- Automated salad lines save more than 7 percentage points of sales in labour ([company claim, earnings call](https://www.aol.com/articles/sweetgreen-sg-q4-2025-earnings-235258720.html)). In the same call the chain reported sales in comparable shops down 11.5%, and it had sold the unit that makes the machines. A better kitchen did not rescue the business.

### Inferences

- All large gains share one move: **the uncertain step is removed, not solved.** The washing machine never learned to scrub. Kiva never learned to walk an aisle with obstacles.
- The gain comes from the whole chain. One robot in an unchanged kitchen shouldn't expect "container" numbers.

### Gaps

- No opened source gives assembly times for the Proprinter or labour savings for dishwashers, vending machines or automatic lifts.
- AutoStore's figures are maker's or secondary claims: [up to 400% more storage density](https://en.wikipedia.org/wiki/AutoStore), and [50% labour savings](https://www.autostoresystem.com/) in an analysis on its own site of a made-up "composite" customer. We found no independent comparison.

---

## 2. Same robot, with and without help from its surroundings: how many points?

### Takeaway

The cleanest comparisons come from greenhouses, not labs: +20 to +43 percentage points for the same robot in simplified plants. In robot learning, the same effect shows up in reverse: uncontrolled light, colour and clutter cost a third to four fifths of the success. **We found no published test of one robot with and without markers, trays or fixtures**, which is surprising for something so cheap.

### Cited Findings

**Real robots, same machine, two settings**

| Task | Hard setting | Easy setting | Difference (computed) | Source |
|---|---|---|---|---|
| Picking sweet peppers, soft-finger gripper | 6% | 26% after simplifying the plants | +20 points | [Own test, 2017](https://doi.org/10.1002/rob.21709) |
| The same, lip-shaped gripper | 2% | 33% | +31 points | [same](https://doi.org/10.1002/rob.21709) |
| Picking sweet peppers, later robot, 262 fruits, 4 weeks | 18% in the usual crop | 61% in the best-suited crop | +43 points | [Own test, 2020](https://doi.org/10.1002/rob.21937) |
| Tying a shoelace, learned program | 40% with the shoe turned up to 45° | 70% with shoe and laces laid out | +30 points | [Own test, 2024](https://arxiv.org/abs/2410.13126) |
| Hanging a shirt, learned program | 70% crumpled | 75% laid out | +5 points | [same](https://arxiv.org/abs/2410.13126) |

- **An old result deserves a second look.** In 2008 researchers tied red towels to handles, as people do for service dogs, and let the user point with a laser. The robot opened drawers in 18 of 20 tries, closed one in 9 of 10, and worked a door handle and pushed the door open in 8 of 10. It learned the towel's colour from **one photo** and used a gripper with one moving joint. Where a drawer had no handle, a suction cup held the towel ([own test](https://doi.org/10.1109/biorob.2008.4762910)). There was no comparison without towels, and one drawer was opened slightly beforehand because it needed more force than the robot had.
- For contrast, a learned system in 2024 opened real, unprepared doors and drawers with 50% success at first, and 95% after up to an hour of practice **per object**. It was tried on 20 objects in four buildings, with hardware of about $20,000 ([own test](https://arxiv.org/abs/2401.14403)).

**What an uncontrolled setting costs**

- On a real arm, changing only the object's **colour** cut success by 82.6%. Changing its size did no harm. Coloured light also hurt ([own test, 4 tasks](https://arxiv.org/abs/2402.08191)).
- Clutter cut success by up to 34% across several modern programs, and the downward trend repeated on a real arm. Adding training examples with clutter raised success by 18%, but didn't remove all the damage ([own test, 2025](https://arxiv.org/abs/2511.22780)).
- In homes, strong shadows made one program fail. After the team switched on a ceiling light, "there were no more failures" ([own observation, no count](https://arxiv.org/abs/2311.16098)).

**Tidy place or smarter robot? The one direct comparison we found** (*simulation*, 20 tasks, [same benchmark](https://arxiv.org/abs/2402.08191))

| Training | Tested in | Success |
|---|---|---|
| Constant scene | Constant scene | 34.5% |
| Constant scene | Everything varied | 6.4% |
| Everything varied | Everything varied | 27.5% |

Teaching the robot about variety won back 21 of the 28 lost points. Keeping the scene constant was still worth 7 more, for free.

### Inferences

- An aid helps most when it removes the step where that robot fails. It did little for the shirt and much for the shoelace. So **find the failing step first, then choose the aid**.
- Light, colour contrast and clutter are the cheapest levers, because they change what the robot sees without touching any object it has to handle.
- The greenhouse numbers carry extra weight, because the hard setting was the normal one, not one invented to look hard. They also warn us: even the best-suited crop left 39% failures.

### Gaps

- No with-and-without test for printed markers, trays, handles or fixtures with success rates (free sources plus one targeted web search).
- Most of these figures are the builders' own, often with few tries per setting.

---

## 3. A home or workshop laid out for robots: what is the minimal set, and what does it cost?

### Takeaway

For driving robots, the building is now the known bottleneck, and in Korea connecting to **one lift** costs about ₩10 million. For arms in a home, no standard and no measured "robot-friendly kitchen" turned up. A minimal set for a table or workshop costs very little.

### Cited Findings

- **Korea.** Lift makers use different ways of communicating, so linking a delivery robot costs about ₩10 million per lift. When the ministry asked 12 robot firms for wishes, a common standard for lifts and automatic doors came first ([news report on the ministry's list](https://nocutnews.co.kr/news/6597232)). One company built an arm that presses the button instead.
- A private "robot-friendly building" certificate exists since 2022. It has four areas and 25 groups of criteria: building design, network and systems, operation, and robot services. Naver's headquarters was the first to get it, at the top grade ([news report](https://mobile.newsis.com/view/NISX20220411_0001828393)).
- **Japan.** The government backs "robot-friendly" work in food factories, including easier containers and standard crates. One potato-salad line went from seven people per shift to three with three robots. Each robot fills 250 packs per hour, has **no camera**, and feels the surface by touch ([demonstration, company claims](https://www.watch.impress.co.jp/docs/news/1399031.html)). A more general two-armed worker cost about ¥8 million, while customers wanted ¥6 million.
- **A product that changed the furniture.** Kachaka docks under its own shelves on wheels and brings them to you, so it needs no arm. Its maker sells the business version for [under ¥1 million](https://kachaka.life/).
- **What goes wrong in ordinary buildings.** A study of telepresence robots on a university campus blamed mostly furniture design, lack of clearance, missing hazard signs and poor interior layout ([own case study](https://www.nature.com/articles/s41598-022-06902-4)).

### Inferences

**A minimal set for a small lab or workshop.** Our own proposal. The prices are rough estimates, not looked up.

| Change | Removes which failure | Rough cost |
|---|---|---|
| One bright, diffuse lamp above, curtains shut | Shadows, changing colours | $20 to $50 |
| Plain mat in a contrasting colour | Object lost against the background | $10 |
| Printed markers at the corners of the work area | Robot doesn't know where it is | $0 to $5 |
| Trays or printed pockets with a fixed place for each thing | Unknown position and rotation | $0 to $20 |
| Cloth loop or towel on handles | Precise grasp of a thin handle | $5 to $10 |
| Clear the table except for the task | Wrong object, collisions | $0 |

Together that is less than one cheap servo arm. The lift figure shows the opposite end: once a building has to change, thousands of dollars per connection are normal.

### Gaps

- No measured success rate for any home laid out for robots, and no cost study of such a home.
- The Japanese ministry's own reports were not reachable, so savings from standard containers remain unverified. We didn't find widths, slopes or threshold heights from the Korean criteria.

---

## 4. When does a single-purpose machine beat a general one?

### Takeaway

When the same thing arrives in the same way, many times a day. The special machine then removes the hard part mechanically. A general robot has a case only where the variety is large and each task is rare.

### Cited Findings

- A 2026 review concludes that autonomy "works where the environment is controlled or forgiving, and struggles where it is not". Warehouse picking works because the place can be built around the robot ([Epoch AI](https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026)). The same review repeats a maker's claim of 850 napkins folded in 24 hours at 99.4% success with no help, and another maker's drop from 95% on T-shirts to 75% on jeans.
- Practitioners say a robot cell gets **less reliable and more expensive** with each extra task. They advise two simple robots over one with a tool changer ([trade magazine, expert opinion](https://www.assemblymag.com/articles/82786-design-for-robotic-assembly)).
- Homes already work this way: dishwashers, laundry machines and vacuum robots each do one job well ([Dobb·E paper](https://arxiv.org/abs/2311.16098)).

### Inferences

A rough rule, and a guess: choose the special machine if one task fills more than about half of its day, the object is nearly always the same, and nobody needs it to change jobs. Otherwise ask whether a general arm **with** a special fixture does it. That pairing gets most of the reliability and keeps the arm reusable, because the fixture is the cheap part.

### Gaps

- No measured break-even, in tasks per day, between special and general machines in a home.

---

## 5. Remote operation as a product at the end of 2026

### Takeaway

Published ratios run from 1 person per robot (surgery, home cleaning) to 1 per 43 (robotaxis) and a claimed 1 per 50 (shop shelves). **Ratios say little without the number of requests per hour, and companies mostly refuse to publish that.** A controlled test in December 2026 found that one person can't watch even three robot arms properly when they need help often.

### Cited Findings

| Service | People per robot | How often help is needed | Kind of evidence |
|---|---|---|---|
| Waymo robotaxis, Feb 2026 | about 70 on duty for 3,000 cars, so 1 : 43 (computed) | Not disclosed | [Company figures, press](https://futurism.com/advanced-transport/waymo-remote-operators) |
| Cruise robotaxis, 2023 | 1 : 15 to 20 | Every 4 to 5 miles, 2 to 4% of the time, over 98% answered within 3 s | [Company, via CNBC](https://www.cnbc.com/2023/11/06/cruise-confirms-robotaxis-rely-on-human-assistance-every-4-to-5-miles.html) |
| Baemin pavement robots, Seoul, Dec 2026 | 1 : more than 20, up from 2 or 3 | 0.8% of the distance | [Company, via Korea Times](https://www.koreatimes.co.kr/business/companies/20261202/baemin-delivery-robots-complete-992-of-journeys-without-human-help) |
| Telexistence shelf robots, over 300 shops in Japan | 1 : about 50, from Manila | about 4% of the time | [Worker's account, 2025](https://restofworld.org/2025/philippines-offshoring-automation-tech-jobs/) |
| Tau home cleaning, San Francisco, Nov 2026 | about 1 : 1 for most tasks | Nearly all, except vacuuming and mopping | [Reporter's own test](https://technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future) |
| Weave laundry folder | Not disclosed | "5 to 10 second" corrections, plus full help with trousers and pillow cases | [Company claim](https://newatlas.com/robotics/weave-robotics-isaac-robot-fold-laundry-teleoperation) |
| Remote surgery, China | 1 : 1, with a full team at the bedside | All of it | [Independent trial, 72 patients](https://doi.org/10.1136/bmj-2024-083588) |

- **Money.** The Manila operators earn $250 to $315 a month ([Rest of World](https://restofworld.org/2025/philippines-offshoring-automation-tech-jobs/)). At 50 robots each that is about $5 to $6 per robot per month per shift (computed). Tau charges $60 per weekly visit with two robots, or $100 once, below what the reporter expected for the technology, because it wants the data. 1X announced its NEO at $20,000 or about [$500 a month](https://roadtovr.com/?p=173146), with people in VR headsets for hard chores.
- **Delay.** In the surgery trial the mean round trip was 20 to 48 ms over 1,000 to 2,800 km, and success was no worse than locally. At the other end, Tau blames signal delay for its robot's drunken steps on the stairs. When the **operator's** equipment overheated, the visit ended early.
- **The controlled test.** 24 people supervised 1, 3, 6 or 9 robot arms ([own test, Dec 2026](https://arxiv.org/abs/2612.02316)):

| Robots per person | Requests that got help | Wait before help | Useful corrections per minute |
|---|---|---|---|
| 1 | 95.7% | 6.6 s | 0.80 |
| 3 | 53.0% | 17.7 s | 0.95 |
| 6 | 23.4% | 22.0 s | 1.03 |
| 9 | 15.6% | 21.1 s | 1.05 |

The small rise in the last column was not statistically certain.

- **Helpers make mistakes too.** A Waymo car asked, "Is this a school bus with active signals?" The remote helper answered no, and the car passed the bus while its stop arms were out ([US safety board, via trade press](https://www.schoolbusfleet.com/news/senate-report-autonomous-car-companies-hiding-reliance-on-remote-operators)).
- All seven self-driving companies asked by a US senator refused to say how often helpers step in ([same report](https://www.schoolbusfleet.com/news/senate-report-autonomous-car-companies-hiding-reliance-on-remote-operators)).
- A person steering an arm from afar finished 95.6% of everyday table tasks, against 81.1% for the best program in the same study ([third party, 2026](https://arxiv.org/abs/2612.16633)).

### Inferences

- **In that test one person gave about one correction per minute, however many robots there were.** So the upper limit is roughly 60 divided by the requests per robot-hour, and good cover probably needs about half that load. [Round one](../../reports/Robot%20actuation%20and%20automation.md) found the best bin-picking program needing help about every four minutes, or 15 times an hour. That allows at most 4 robots per person, and more likely 2.
- **Check ratios by multiplying.** Cruise fits: 15 to 20 cars times 2 to 4% keeps 0.3 to 0.8 of a person busy. Telexistence doesn't: 50 robots times 4% of the time would need two people. So the 4% probably counts tries, not time, or the "50" is nominal.
- **Idle robots flatter a ratio.** Baemin's 7,000 km a month, over 20 robots working 14 hours a day, is about 0.8 km per robot-hour. Much of the time the robots are probably waiting.
- Baemin gained tenfold partly by changing the **process**: operators no longer watch screens but receive single tasks ([DigitalToday](https://www.digitaltoday.co.kr/en/view/133535/baemin-delivery-robot-dilly-monthly-driving-distance-tops-7000-km)). So the two ways in this note combine.

### Gaps

- No independent measurement of any commercial ratio. No operator-to-robot ratio with a date for warehouse exceptions. Plus One Robotics describes remote "crew chiefs" [without a number](https://dcvelocity.com/articles/56021-human-workers-take-on-new-roles-in-a-world-of-warehouse-robots).
- We couldn't open the senator's report itself. A search summary mentioned a worst-case delay of 500 ms at one company, which we didn't verify.
- We found no owner reports on NEO's share of remote work.

---

## 6. Shared control: the person points, the machine does the rest

### Takeaway

The gain is enormous when the person's own channel is poor, as with paralysis or remote viewing, and small or absent when a skilled person already does the job well. The best independent trial of a guided power tool, a knee-surgery robot, found **no benefit** for patients.

### Cited Findings

**Large gains**

- Two people with paralysed arms and legs steered a robot arm through brain signals. With direct control the first finished **0 of 15** tries, with the computer completing the grasp 13 of 15. The second went from grasping in 0 of 15 to 13 of 15, though only about 8 of those were carried to the end ([own test, 2015](https://arxiv.org/abs/1503.05451)).
- In 2025 a paralysed participant hit targets 3.9 times as often with an AI helper, and could do a pick-and-place task that was impossible without it ([own test](https://www.nature.com/articles/s42256-025-01090-y)).
- A man with quadriplegia used a mobile robot at home for seven days. On three tasks, automatic alignment of the gripper saved 1 second, 7 min 45 s (70%) and 3 min 55 s (46%). He said he still felt in control ([own test, one person](https://arxiv.org/abs/2312.15071)).
- Pointing alone is powerful: with a laser pointer, a robot found the intended object in 99.4% of tests, and in 90% of trials it drove there and picked the object up from the floor ([own test, 2008](https://doi.org/10.1145/1349822.1349854)).

**Moderate or uncertain**

- Robot feeding at home, six meals: 89% of bites picked up and 93% delivered, with **three helper interventions per meal** on average ([own test, 2025](https://arxiv.org/abs/2506.14968)).
- A wheelchair arm "could" cut caregiving time by 41%. That figure comes from an economic model around a study of 31 people, not from measured hours ([own study, 2011](https://doi.org/10.1109/icorr.2011.5975397)).
- Back exoskeletons, 24 weeks, 20 warehouse workers, randomised: less back-muscle activity, and the effect lasted. Three users stopped wearing theirs ([field trial, 2025](https://doi.org/10.1016/j.apergo.2025.104469)). Over 18 months in car plants, arm-support suits "may" reduce medical visits (65 users, 133 controls, [field study](https://doi.org/10.1097/jom.0000000000002438)). We found no trial that showed fewer injuries.

**No gain**

- **The strongest evidence against:** 339 patients, ten hospitals, 33 surgeons, patients and assessors not told which method was used. A robot arm that guides the surgeon's cuts gave a knee score of 49.2, against 50.2 without it. It cost more and brought no meaningful benefit after a year ([independent trial, Lancet, August 2026](https://doi.org/10.1016/s0140-6736(26)00986-4)).

**Letting the robot decide when to ask**

- KnowNo sets a robot planner's threshold for asking from calibration data. It kept the promised success rate and asked 10 to 24% less than simpler methods ([own test](https://arxiv.org/abs/2307.01928)).

### Inferences

- Shared control pays where it splits the work along a natural seam: **people are good at "which one?", machines at "exactly there".** One click hands over the first and keeps the second.
- KnowNo is the bridge to Demiurge's goal. A robot that says how likely it is to succeed also knows when to ask. The third number in the plan (predicted against actual success) sets the fourth (human help per hour).
- The surgery trial is a warning about proxies. A measured gain in precision or muscle activity isn't yet a gain in outcome.

### Gaps

- Not researched for lack of space: guided saws and routers, tremor-cancelling tools, measured output of robots working beside people. We only found descriptions or models, no field measurements worth quoting.

---

## 7. Does remote help shrink as data grow?

### Takeaway

On a **fixed** task, yes, and sometimes fast. In a business that keeps widening its territory, the best public record goes up and down, because each expansion brings new failures. We found no published curve of interventions per hour for any arm in commercial use.

### Cited Findings

- **Fixed task, lab.** Two operators supervised twelve arms. After two rounds of corrections, about 200 to 240 recoveries per round for the refrigerator task, success rose from 20 to 80%, and output from 10 to 42 per hour. Two other tasks went from 30 to 90% and from 35 to 95% ([own test, 2026](https://arxiv.org/abs/2607.09776)). An earlier system also needed a smaller share of help with every round ([own test, 2022](https://arxiv.org/abs/2211.08416)).
- **Fixed area, business.** Baemin's remote interventions per delivery fell to about one eighth in roughly two years, inside a small district with pre-recorded maps. The company published the start and end points, not the curve ([Korea Times](https://www.koreatimes.co.kr/business/companies/20261202/baemin-delivery-robots-complete-992-of-journeys-without-human-help)).
- **Growing area, business.** Waymo's test cars with a safety driver in California, computed from the state's raw files ([mileage](https://www.dmv.ca.gov/portal/file/2024-autonomous-mileage-reports-csv/) and [takeovers](https://www.dmv.ca.gov/portal/file/2024-autonomous-vehicle-disengagement-reports-csv/), the same address pattern for each year):

| Report year | Miles | Takeovers | Miles per takeover |
|---|---|---|---|
| 2020 | 628,838 | 21 | 29,945 |
| 2021 | 2,325,843 | 292 | 7,965 |
| 2022 | 2,900,144 | 170 | 17,060 |
| 2023 | 3,669,962 | 212 | 17,311 |
| 2024 | 2,389,565 | 244 | 9,793 |

- In 2022, 166 of those 170 takeovers happened on ordinary streets. In 2024, 144 of 244 (59%) were on freeways, interstates or highways (computed from the same files).
- Cruise reported far better numbers, 95,901 miles per takeover in 2022 by the same sum. It still needed remote help every 4 to 5 miles in 2023, and lost its driverless permits that year ([CNBC](https://www.cnbc.com/2023/11/06/cruise-confirms-robotaxis-rely-on-human-assistance-every-4-to-5-miles.html)).

### Inferences

- Learning lowers the help needed **per kind of situation**. Expansion adds kinds. The visible rate is the race between the two. A flat curve can hide real progress, and a falling one can hide a task that stands still.
- So a fair record needs both axes: help per hour **and** how many kinds of places and objects were covered.
- Takeovers by safety drivers are not remote help. The state itself says the reports [aren't designed for comparing companies](https://www.dmv.ca.gov/portal/news-and-media/over-4-million-test-miles-logged-by-autonomous-vehicle-permit-holders-in-california/). Cruise shows how misleading one friendly number can be.

### Gaps

- A search summary gave Waymo 19,234 miles per takeover for 2025. The page and the state's file weren't reachable, so it is unverified.
- Serve Robotics is said to have cut supervisor interventions by a third with a new model in December 2026 ([secondary report](https://gcn.com/delivery-robot-completes-percent-route-alone/23790/)). We couldn't open the original.

---

## Do these ways help general robotics, or dodge it?

The goal says: a place it has never seen, no tuning for that place, and an honest forecast. By that measure (all inference):

| Use | Verdict |
|---|---|
| A person prepares each new place for the robot | **Dodges.** That is tuning for the place, done with trays instead of code |
| Aids that are already everywhere: barcodes, lever handles, lifts, ceiling lights | **Fair.** They are part of the world |
| The **robot** clears the table, turns on the lamp or fetches a tray before starting | **Helps.** Changing the scene is then a skill, and a good one |
| Aids used to find out which unknown causes the failures, then removed one by one | **Helps most.** It turns "it failed" into a cause |
| Remote person, hidden from the score | **Dodges**, and it is common practice |
| Remote person, every second logged, called only when the robot's own forecast is low | **Helps.** It tests the forecast and pays for its own data |

---

## Verdict for Demiurge

1. **What it gives that the others don't.** Large, immediate gains without a better robot, and a way to find the cause of a failure by taking one aid away at a time. Remote help also puts a price on what the robot can't do: minutes of a person's time.

2. **Best proof in the real world.** For the surroundings: the same kind of harvesting robot in a commercial greenhouse, 18% in the usual crop and 61% in a well-suited one, 262 fruits over four weeks, tested by its [makers](https://doi.org/10.1002/rob.21937). For sharing: remote surgery was no worse than local surgery in an [independent randomised trial](https://doi.org/10.1136/bmj-2024-083588) of 72 patients, though that is one full-time expert per robot. For changing the whole process: dock labour went from [1.7 to 30 tons per hour](https://www.nottingham.ac.uk/gep/documents/papers/2013/2013-02.pdf).

3. **Where it breaks.** With three robots needing frequent help, one person reached only [53% of the requests](https://arxiv.org/abs/2612.02316), and with nine only 15.6%. A guided surgical robot brought [no benefit in 339 patients](https://doi.org/10.1016/s0140-6736(26)00986-4). And aids don't travel: colour changes alone cut one learned program's success by [82.6%](https://arxiv.org/abs/2402.08191).

4. **What it costs.**
   - *Leaders:* $4 to $6 million for a 10,000 m² Kiva site, about ₩10 million to link one lift, about 70 people on duty for 3,000 robotaxis.
   - *Small team:* under $150 for light, mat, markers, trays and loops (our estimate). Remote help costs a person's attention, one robot per person at first. Computing needs are close to nothing.

5. **What a small team could do that large labs neglect.** Two things. First, publish the missing test: one robot, one task, aids removed one at a time, forecasts committed beforehand. We found no such test for markers, trays or fixtures. Second, publish a complete log of human help per hour, with the reasons. Seven large companies refused to give even the rate.

6. **The smallest experiment.** Fits rung 4, needs the planned small arm (about $122 in parts, from round one) plus under $150.
   - One known object, one program, never changed. Five settings: **(a)** bare table and room light, **(b)** plus lamp and mat, **(c)** plus markers, **(d)** plus a tray that fixes position and rotation, **(e)** the bare table of (a), but a person clicks once on the object in the camera picture.
   - 40 tries each, 200 in all, in mixed order over at least three days. Forty per setting is what it takes to tell 50% from 80% reliably (computed, 80% chance of detecting it).
   - Before starting, commit the expected success for every setting. Log each human second.
   - **What would make us drop it:** the full set (d) beats the bare table by fewer than 20 points, or the single click (e) does as well as (d). In the first case the robot's failures aren't about the surroundings. In the second, skip the preparation and invest in asking.
   - **What would make us extend it:** a large jump at one step names the unknown to work on next, for example (b) says "seeing", (d) says "rotation".

7. **Borrow.** Use aids and human help from the first day as measuring tools, always counted and with a plan to remove them, but don't make them the goal: they raise the score, not the generality. Sureness: high that they work and that they are cheap, medium that removing them step by step teaches us as much as we hope, because nobody seems to have published it.
