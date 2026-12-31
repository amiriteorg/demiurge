# Where robots work, where they don't, and what separated them

Researched 31 December 2026. **How each number was obtained** is marked like this:
**[I]** independent of the maker; **[A]** the builders' own test, published in a paper; **[C]** a company's claim
(press release, blog, filing); **[R]** second-hand, through a news report, market analyst or encyclopedia page that I
opened. "Computed" and "Inference" mark my own work. Everything is the real world unless it says simulation.

## 1. The map: how many, doing what, how well, at what cost

### Takeaway

Robots work in large numbers where one job repeats in a place someone has arranged, and where a miss is cheap or a
person is already there to catch it. Moving things, covering a surface, cutting, spraying and looking are solved
commercially. Picking up varied objects is solved only in warehouses and food factories. Fruit, open kitchens, whole
homes and general factory work for humanoids are not.

For scale: 34.2 million consumer robots were sold in 2025, against about 7,000 full-size humanoids
([IFR, the makers' federation](https://ifr.org/ifr-press-releases/news/global-sales-of-professional-service-robots-surge-24-percent)),
or 0.02% (computed).

### Cited Findings

| Area | In real use | How well, measured | Cost, and who pays | Unsolved part |
|---|---|---|---|---|
| **Factories** | 5 million arms at the end of 2025, over 600,000 added that year, 59% of the additions in China [[C, IFR](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally)] | Covered in round one | Covered in round one | Changing the job cheaply |
| **Warehouses: moving** | Amazon's 1 millionth robot in July 2025 [[R](https://en.wikipedia.org/wiki/Kiva_Systems)]; 117,500 professional transport robots sold in 2025 [[C](https://ifr.org/ifr-press-releases/news/global-sales-of-professional-service-robots-surge-24-percent)] | No independent failure rate found | A 1,000-robot Kiva site cost $15–20 million [[R](https://en.wikipedia.org/wiki/Kiva_Systems)] | Mostly solved |
| **Warehouses: handling** | Robin arms: over 200 million parcels, up to 5 million a day. Stretch: 50 million boxes unloaded, 100,000 hours [[C](https://bostondynamics.com/blog/50-million-boxes-unloaded-and-counting/)] | Robin 98% of picks [[A](https://arxiv.org/pdf/2305.10272)]. Shelf stowing 85.9% of 100,000 tries, 4.8% needing clean-up [[A](https://arxiv.org/pdf/2505.04572)] | The warehouse owner | Packed shelves, bags, soft and thin items |
| **Floors, lawns, pools** | 32.7 million home cleaning robots shipped in 2025; wire-free mowers 1.32 million; in-ground pool cleaners 2.75 million [[R, IDC](https://www.idc.com/resource-center/blog/global-home-cleaning-robot-market-2025/)] | No independent failure rate found | About $500 a vacuum (computed: $3.39 billion ÷ 6.77 million, third quarter of 2026 [[R](https://www.itiger.com/news/1196868077)]); the householder | Clutter, stairs, tidying first |
| **Milking** | Lely's 50,000th robot; over 2.5 million cows a day [[C](https://www.lely.com/global/news/lely-celebrates-50000th-astronaut/)] | 50–70 cows a unit. One Estonian farm reported losing over €1 million when robots underperformed and the maker didn't maintain them [[R](https://en.wikipedia.org/wiki/Automatic_milking)] | About €120,000 in 2003; the farmer | Odd cows, which a person fetches |
| **Weeding, spraying** | Over 300,000 farm drones at the end of 2023 [[C](https://ag.dji.com/newsroom/ag-news--en-white-paper-2023)] | Spot sprayer in maize found 94% of weeds, control up to 86% [[A](https://doi.org/10.3390/plants13152164)] | Laser weeder: payback in 1–3 years [[C](https://carbonrobotics.com/)] | Weeds touching the crop |
| **Fruit picking** | No fleet number found | Strawberries: 66.8% picked, 59.6% undamaged, about 5 s each [[A, January 2026](https://europepmc.org/article/AGR/IND609400462)] | The grower, with thin margins | Fruit hidden by leaves; bruising |
| **Surgery** | 12,094 da Vinci systems, over 10,000 procedures a day [[C](https://finviz.com/news/404822/intuitive-announces-third-quarter-earnings)] | 2015 to mid-2025: per 100,000 procedures, 21.8 converted to another method, 2.1 aborted, 3.1 deaths reported. Reporting is voluntary, so these are low estimates [[I](https://doi.org/10.1007/s11701-025-02947-5)] | About $1,960 of instruments a procedure (computed: $1.80 billion ÷ 92 days × 10,000) | Autonomy: a surgeon steers it |
| **Hospitals** | Moxi in over 25 hospitals after five years [[C](https://www.roboticstomorrow.com/news/2026/08/17/diligent-robotics-a-serve-robotics-company-begins-rolling-out-moxi-20/26959/)] | One hospital: 15,829 deliveries in 7,814 hours, so 2 an hour (computed) | $14 an hour working, $2 standing by, $45,000 to start two [[R](https://bridgemi.com/michigan-health-watch/meet-moxi-newest-nurse-assistant-trinity-michigan-medical-team/)] | Touching patients |
| **Care homes** | Japan subsidises them | A subsidy lottery among 200 homes: 1.11 fewer care workers per home in 2021, fading later [[I, preprint](https://doi.org/10.21203/rs.3.rs-9001048/v1)]. An earlier study found the reverse, more flexible staff [[I](https://www.nber.org/papers/w28322)] | The state | Lifting, dressing, washing |
| **Laboratories** | One Chinese site: 605 stations, over 10,000 dispatched tasks [[A](https://doi.org/10.1021/acsnano.6c15286)] | No failure rate given in what I read | Research budgets | Moving a method to another lab [[review](https://doi.org/10.1038/s41570-026-00847-2)] |
| **Kitchens** | Flippy frying robot: 14 units, down from 17 two years before [[R](https://fortune.com/2026/02/26/robot-disruption-fast-food-short-order-cook-flippy-labor-shortage/)] | – | About $385,000 net revenue in 2024 | Everything around the fryer |
| **Food factories** | Chef Robotics: over a dozen customers [[C](https://chefrobotics.ai/)] | 20 million meals by 2024 [[R](https://spectrum.ieee.org/amp/chef-robotics-food-robots-2668727611)] | The factory, short of staff | New foods |
| **Building sites** | Contractors with some robot use rose 45% in a year; layout printing and drywall lead [[R](https://constructiondive.com/news/construction-robotics-adoption-investment-nvidia-gravis-bedrock-field-ai/828294)] | No independent productivity figure found | Contractors | A place that changes daily |
| **Plant inspection** | "Several thousand" legged robots in commercial use [[R](https://spectrum.ieee.org/amp/boston-dynamics-spot-google-deepmind-2676700077)] | Two Spots at a chip plant: 90,000 inspections, 99% of missions done [[C](https://www.ibtimes.com.au/boston-dynamics-spot-globalfoundries-factory-deployment-atlas-trials-1878877)] | Plant owner; avoids stoppages | Acting on what it sees |
| **Drone delivery** | Zipline: 2 million deliveries by January 2026 [[R](https://en.wikipedia.org/wiki/Zipline_(drone_delivery_company))] | Rwanda, 12,733 blood orders: 79 minutes faster than road on average [[I](https://doi.org/10.1016/s2214-109x(22)00048-1)] | Governments and donors. Ghana owed about $15 million, and three bases paused [[R](https://en.wikipedia.org/wiki/Zipline_(drone_delivery_company))] | Who keeps paying |
| **Light shows** | Records of about 11,000 drones at once [[R](https://en.wikipedia.org/wiki/List_of_drone_displays)] | – | Events | Little: position is the whole job |
| **Robotaxis** | Waymo: over 7,000 cars, 925,000 rides a week [[R](https://en.wikipedia.org/wiki/Waymo)]. Pony.ai: 2,768 [[R](https://evwire.com/p/pony-ai-q3-2026-robotaxi-revenue-earnings)] | Section 2 | Riders and investors | Road works, floods, school buses |
| **Driverless trucks** | Aurora: just over 20 built [[C](https://www.aztechcouncil.org/aurora-announces-third-quarter-2026-results/)] | Over 100,000 driverless miles on five trucks by late 2025 [[R](https://en.wikipedia.org/wiki/Aurora_Innovation)] | Freight firms | Scale |
| **Pavement delivery** | Starship: 2,700 robots, 9 million deliveries, 270 sites [[R](https://en.wikipedia.org/wiki/Starship_Technologies)] | About 3,300 deliveries per robot in all (computed) | $5,500 a robot in 2018 | Dense cities |
| **Space** | One rover's log | Perseverance drove itself for 88% of 17.7 km, once 699.9 m without review [[A, NASA](https://doi.org/10.1126/scirobotics.adi3099)] | The state | Handling samples |
| **Underwater** | 205 glider missions, 12 European labs, 2008–2012 | A deep glider had about a 50% chance of finishing 90 days [[I](https://doi.org/10.1175/jtech-d-13-00138.1)] | Research | No way to call for help at depth |
| **Homes, general** | One start-up: "a couple hundred cleanings" | An undercover customer: steered from afar, first visit cut short, things knocked over [[I](https://www.technologyreview.com/2026/11/06/1148090/i-watched-a-humanoid-robot-clean-my-apartment-it-felt-like-a-taste-of-the-future/)] | $30 an hour for one robot, later $60 a weekly visit for two | Nearly everything |
| **Humanoids** | China expects over 50,000 in 2026, under one in five doing real work [[R](https://thenextweb.com/news/china-humanoid-robot-bubble-30-companies-failed)] | Atlas, one week in a test area copying a car plant: 98% of parts placed, 9.5% needing a person, about one every 20 minutes [[C](https://bostondynamics.com/blog/actions-and-agents-for-long-horizon-work/)] | Buyers want research and show: 73.6% of Unitree's humanoid revenue was research and teaching, 9.0% industry [[R](https://en.wikipedia.org/wiki/Unitree_Robotics)] | "Still too slow for real production", says its own maker |

**Kitchens against food factories is the nearest thing to a controlled experiment.** Chef Robotics left restaurants
because a robot there had to handle *every* ingredient: "You're either a full human equivalent, or our customers told
us it wouldn't be useful." On a ready-meal line each worker places one ingredient at a time and about six in a week, so
a robot that knows six fills a whole station
([founder's interview](https://spectrum.ieee.org/amp/chef-robotics-food-robots-2668727611)). Same company, same
scooping. Only the way the work was divided changed.

### Inferences

- Outside factories, the areas with millions of machines share a hidden trait: **the job is defined by coverage or position, not by
  contact**. Floors, lawns, pools, fields, light shows and driving all avoid touching things in a controlled way.
- Independent reliability figures are rare. In the exceptions I found (surgery, driving, blood delivery, gliders) a
  regulator, hospital or user group kept the log.
- "How many tries between people stepping in" says more than a success rate. Atlas's 98% *includes* the helped cases.

### Gaps

No independent failure rate for vacuums, mowers or milking robots. No fleet number for power-line robots, though one had
field experience written up in [2010](https://doi.org/10.1109/carpi.2010.5624454) (title only). The glider data are old.
For humanoids I found only makers' claims.

## 2. Self-driving: the closest thing to general robotics that crossed the line

### Takeaway

It took the leader about 18 years and some $27 billion raised. The safety gain is real, and an independent insurance
institute confirms it, though more modestly than the company says. It was won by *limiting where the car goes and
widening slowly*, not by being general, and it still broke on road works a month ago.

### Cited Findings

- **Time.** The Stanford team behind it won a desert race in 2005; Google's project began in January 2009; cars
  without a driver opened to the public in Phoenix in October 2020 ([Waymo, R](https://en.wikipedia.org/wiki/Waymo)).
  That is nearly 12 years to the first real service. Of over 420 million driverless miles, about 60% came in 2026.
- **Money.** $5.5 billion by 2021, $5.6 billion in 2024, $16 billion in February 2026
  ([R](https://en.wikipedia.org/wiki/Waymo)): $27.1 billion (computed), without Google's early spending.
- **Safety, the company's analysis of public crash data.** 339.1 million miles with no driver, to September 2026:
  crashes with serious injury 0.012 per million miles against 0.23 for people, 95% fewer (range 85% to 99%)
  ([C](https://waymo.com/safety/impact/)). At the human rate about 78 would be expected; about 4 happened (computed).
- **Safety, independent.** The Insurance Institute for Highway Safety, July 2026, for 2021–2024: 68% fewer
  crashes worth reporting to police, 81% fewer with injury
  ([I](https://www.iihs.org/api/datastoredocument/bibliography/2374)). It warns that 48.4% of the Waymo cars in those
  crashes were empty, so fewer people could be hurt. A second independent study of 2,450 incidents says this explains
  about 42% of the apparent gap in severity ([I](https://arxiv.org/abs/2610.42121)).
- **The mix.** Laser scanners, radar and cameras; areas mapped before service opens; a simulator that ran 25,000
  virtual cars; people who advise but don't drive ([R](https://en.wikipedia.org/wiki/Waymo)). About 70 advisers were
  on duty for some 3,000 cars, one per 43 (computed; research note 08 covers these ratios).
- **Where it broke.** Construction zones on motorways: a recall of almost 3,800 cars in June, then a Californian ban
  from motorways in November, after which Waymo stopped motorway driving in every city
  ([news](https://arstechnica.com/cars/2026/11/waymo-suspends-freeway-driving-after-california-construction-zone-complaint/)).
  The human helper is a weak point too: in January a car stopped for a school bus and asked, the adviser wrongly
  said the signals were off, and the car went past ([R, citing the US accident investigators](https://en.wikipedia.org/wiki/Waymo)).
- **Failing together.** About 100 of Baidu's cars stalled at once in Wuhan in March 2026
  ([news](https://www.caixinglobal.com/2026-05-28/china-robotaxi-firms-expand-fleets-despite-regulatory-pause-102448697.html)).
- **The cheap route.** openpilot, a driver aid learned end to end from 10 million minutes of driving, reached version
  1.0 in December 2026 after ten years, on 335 car models and a $999 device
  ([C](https://blog.comma.ai/openpilot1.0/), [C](https://blog.comma.ai/comma-four/)). The driver stays responsible,
  which is why it could be cheap. Its screen shows the system's own confidence.

### Inferences: what transfers to handling objects

| Transfers | Doesn't |
|---|---|
| Write down where it may work, and refuse outside it | Driving succeeds by *avoiding* contact; handling is contact |
| Count exposure (miles, tries) from day one and publish failures against it | A shared unit. "Per million miles" exists; "per million grasps" has no agreed meaning |
| Compare with people doing the same thing in the same place | Rules, lanes and signs that everyone shares |
| Ask for help, and check the helper's answer | One body and one task for 18 years; a hand meets endless objects |
| Widen the area in steps, each with its own evidence | Stopping is usually safe on a street. A half-lifted glass has no safe stop |
| Common-cause failures: one bug stops the whole fleet | Motion that can be computed well. Friction and softness must be felt |

Handling has one large advantage: **a clean miss costs seconds, not a life**. The driving programme had to prove
rare events over hundreds of millions of miles. With no failures in *n* tries, the failure rate is below about 3/*n*
with 95% confidence, so 300 clean tries already show under 1%, for the
conditions tried.

### Gaps

How much of Waymo's driving is learned and how much is written by hand isn't stated in anything I opened, nor is cost
or profit per mile. Fleet and ride counts for December 2026 are second-hand. Tesla's Austin service had 9 reported
crashes in about 500,000 miles with a monitor on board
([Electrek, a critical outlet](https://electrek.co/2026/01/29/teslas-own-robotaxi-data-confirms-crash-rate-3x-worse-than-humans-even-with-monitor/)),
but its comparison with people isn't like for like.

## 3. Vacuums and drones: the cheap successes

### Takeaway

Both rode parts that another industry had already made cheap, both did one job that tolerates errors, and both began
with a method that looks stupid. Neither waited for understanding.

### Cited Findings

- **Roomba.** Joe Jones built the first idea in 1989 from LEGO. Two companies turned down later prototypes. It
  launched in 2002 with a near-random "bump and turn" path and sold 1 million by 2004
  ([R](https://en.wikipedia.org/wiki/Roomba)).
- **Drones.** Chris Anderson, an interested party, wrote in 2012 that phones paid for the sensors: a nine-axis motion
  sensor for about $17, and satellite positioning down from tens of thousands of dollars to $10. His hobby forum had
  26,000 members, and his company had shipped over 10,000 autopilots
  ([Wired](https://www.wired.com/2012/06/ff-drones/)).
- **Then price took over.** Five makers held 73.8% of vacuum shipments in the third quarter of 2026
  ([R](https://www.itiger.com/news/1196868077)). iRobot, which made the category popular, filed for bankruptcy.

### Inferences

- A vacuum that misses a corner comes back tomorrow. **Repetition replaces precision** whenever the job can be redone
  at no cost. This is why random wandering was good enough.
- The parts now falling in price the way phone sensors did are small geared servos with position feedback, about $14
  each in the [SO-101 arm](https://github.com/TheRobotStudio/SO-ARM100). They have no useful sense of touch, so the
  drone story is only half repeated: the arm is cheap, the feeling isn't.

### Gaps

No independent study of *why* either took off; the accounts are the inventors' own.

## 4. Post-mortems

### Takeaway

Three deaths look alike from outside: the job never paid; the job pays but the company lost the price war or outgrew
its market; or the job pays only after more money than anyone would add. Only the first is a lesson about robotics.

### Cited Findings

| Project | What it burnt | Why it stopped |
|---|---|---|
| **Willow Garage** 2006–2014 | One funder; about 50 PR2 robots | Never had a product. Wanted to pay its own way in 2013, staff left. Its free software won ([1](https://spectrum.ieee.org/willow-garage-to-shut-down), [2](https://en.wikipedia.org/wiki/Willow_Garage)) |
| **Rethink** 2008–2018, again 2025 | – | Springy joints were safe and cheap but imprecise. "What customers really want is a low-cost, simple, fast, repeatable robot." Its $26,000 arm lost to Universal Robots' at about $50,000 ([ASME](https://www.asme.org/topics-resources/content/rise-fall-of-rethink-robotics)) |
| **Jibo** to 2019 | About $73 million | $899 for a companion that a cheap smart speaker replaced ([Verge](https://www.theverge.com/circuitbreaker/2019/3/4/18250104/jibo-social-robot-server-shutdown-offline-dead)) |
| **Anki** to 2019 | Over $200 million | Near $100 million of sales, yet a funding round fell through ([Vox](https://www.vox.com/2019/4/29/18522966/anki-robot-cozmo-staff-layoffs-robotics-toys-boris-sofman)) |
| **Everyday Robots** 2016–2023 | Over 200 staff, over 100 robots | Parent's budget cuts ([Wired](https://www.wired.com/story/alphabet-layoffs-hit-trash-sorting-robots/)). Learned grasping rose from 7% to over 70% with seven arms over months; "that wasn't going to cut it" ([its head](https://www.wired.com/story/inside-google-mission-to-give-ai-robot-body/)) |
| **Zume** 2015–2023 | Over $420 million | Pizza robots dropped in 2020, then packaging failed ([R](https://en.wikipedia.org/wiki/Zume)) |
| **Fetch** to 2025 | Bought at a $290 million price for 95%, "nearly 30 times its annual revenue" | Its niche was a few hundred million dollars in an industry of over $4 billion ([trade press](https://www.forkliftaction.com/news/winding-down-of-fetch-robotics-a-cautionary-tale.aspx?n=31906)) |
| **Berkshire Grey** | $164.3 million operating loss on $50.9 million of sales in 2021 | Valued at $2.7 billion, sold for $375 million ([R](https://en.wikipedia.org/wiki/Berkshire_Grey)) |
| **Starsky** to 2020 | About $20 million | First truck on a public motorway with nobody aboard, then an investor withdrew ([trade press](https://www.freightwaves.com/news/exclusive-mass-layoffs-reported-after-starsky-robotics-fails-to-find-buyer-investors)). Its founder blamed resistance to its remote-driver design ([his post](https://news.ycombinator.com/item?id=22629023)) |
| **Argo** to 2022 | Over $3.6 billion | Ford and Volkswagen stopped paying; profit at scale was "a long way off" ([R](https://en.wikipedia.org/wiki/Argo_AI)) |
| **Embark** to 2023 | Worth $5.2 billion on listing | No revenue; 70% of staff cut within 16 months ([news](https://www.sfgate.com/tech/article/embark-trucks-layoffs-may-close-17823487.php)) |
| **Cruise** to 2024 | Billions | An accident, then its owner stopped. Cars asked for help every 2.5–5 miles, by one report; the company said 2–4% of the time ([R](https://en.wikipedia.org/wiki/Cruise_(autonomous_vehicle))) |
| **iRobot** December 2025 | Sold over 30 million robots by 2020 | Sale to Amazon blocked, debt, tariffs, rivals who out-invested it; taken over by its own supplier ([1](https://www.theregister.com/2025/12/15/irobot_chapter_11/), [2](https://spectrum.ieee.org/irobot-bankruptcy-colin-angle-amazon)) |
| **K-Scale** November 2025 | About $4 million; 10 prototypes | Over 100 orders for a roughly $15,000 open humanoid, but the next round failed with $400,000 left ([36Kr](https://eu.36kr.com/en/p/3549649770262407)) |
| **Enchanted Tools** 2026 | About €60 million for 50 robots sold, €1.2 million each (computed) | Its hospital helper still needed staff beside it ([36Kr](https://eu.36kr.com/en/p/4121320595378435)) |
| **Abundant** (apples) 2021 | – | "Unable to develop the market traction" ([trade press](https://www.freshplaza.com/north-america/article/9337247/abundant-robotics-ends-fruit-harvesting-business/)) |
| **At least 29 Chinese firms** 2025–26 | – | Overcapacity, late payers; one had been valued at $500 million ([Yicai](https://www.yicaiglobal.com/news/nearly-30-chinese-robotics-firms-go-under-in-last-two-years-despite-rapid-industry-growth)) |
| *Success:* **Kiva** | $33 million raised | Sold for $775 million in 2012. Its founder had watched Webvan fail. It brought the shelf to the person and left the *picking* to people ([R](https://en.wikipedia.org/wiki/Kiva_Systems)) |
| *Success:* **da Vinci** | Public research from the 1980s, then a $46 million listing | Under 1,000 operations a year in 2002 ([R](https://en.wikipedia.org/wiki/Intuitive_Surgical)). It left the *judgement* to people |

### Inferences

- Kiva and da Vinci each **cut the hard part out and gave it to a person who was already in the room**. Baxter, Jibo,
  Everyday Robots and Enchanted Tools kept the hard part and promised to solve it later.
- iRobot failed in a year when home robot shipments grew 20%. The area won; the company lost.

### Gaps

Willow Garage's total spending. Starsky's own long post refused my automated reading, so I used the trade press and
the founder's forum replies.

## 5. Is there a measurable pattern?

### Takeaway

One question separates best: **does the job still pay if the robot does only part of it?** The usual
suspects (narrow task, controlled place, tolerance for failure) are true of many failures too. But I scored these cases
knowing the outcomes, so this is a rule of thumb, not a finding.

### Cited Findings (evidence in sections 1 to 4; the scores are mine)

Questions: **1** one job; **2** a bounded or arranged place; **3** a miss is cheap, or a person already there catches
it; **4** part-done still pays, because someone else does the rest at no extra trip.

| Group | Cases | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| In use at scale | Kiva, Robin, Stretch, da Vinci, milking, spray drones, Zipline, Starship, Chef | yes | yes | yes | yes |
| | Vacuums | yes | partly | yes | yes |
| | **Waymo** | yes | yes | **no** | **no** |
| The job hasn't paid | Flippy, Zume | yes / no | yes | yes | **no** |
| | Baxter, Everyday Robots, Enchanted Tools | no | yes | yes | **no** |
| | Jibo, K-Scale | no | no | yes / no | **no** |
| | Abundant and fruit picking | yes | **no** | **no** | **no** |
| The job pays, the company died | Fetch, Berkshire Grey, iRobot, Anki | yes | yes | yes | yes |
| | Argo, Embark, Starsky | yes | yes | **no** | **no** |

- Question 4 is "yes" for 10 of the 11 areas in use and "no" for all 8 where the job hasn't paid.
- Question 3 alone fails: a restaurant tolerates errors well, and frying robots still went from 17 units to 14.

### Inferences: testing it against the counterexamples

- **Waymo breaks the pattern.** Half a ride is worthless and errors kill. It got through on money and patience. Argo,
  Embark and Starsky have the same answers and died. So "no" on question 4 means *possible with tens of billions*, and
  irrelevant to a small project.
- **Fetch, iRobot and Anki break it the other way.** All "yes", all dead. The pattern says whether an *area* can work,
  never whether a *company* will. For a project with nothing to sell, that is good news.
- **Fruit picking** has high wages, a clear buyer and one job, and still fails: at 60–67%, a person must walk the same
  row again. Part-done saves almost nothing there. In a parcel sorter, the missed parcel just goes round again.
- **Value per action doesn't separate.** Successes run from a swept floor, worth next to nothing, to an operation. What
  matters is value against the *cost of the miss*.
- Bias to keep in mind: the list was drawn up from famous names, dead firms that nobody wrote about are missing, and
  "cheaper than the alternative" is left out because it nearly restates success.

**A forward test, committed on 31 December 2026.** At the end of 2027: under 100 Flippy units in use; no fruit-picking
robot with 1,000 machines at work; no firm with 1,000 homes where a humanoid tidies without being steered from afar. My
probability that all three hold is 85%. A maker's own count is enough to refute it.

### Gaps

I found no study that scored robot ventures on such factors *before* knowing the outcome. That would be the real test.

## 6. What small teams and single people achieved

### Takeaway

What spread was cheap enough for one person to try, solved the maker's own problem, and let strangers copy and change
it. One or two people started most of it; money from somewhere kept it alive for the next two to ten years.

### Cited Findings (GitHub stars read on 31 December 2026)

| Work | People, money, time | Reach | What made it spread |
|---|---|---|---|
| **ROS**, a common software layer | Two PhD students, first cheque $50,000; at Willow over $4 million, over 100 interns ([origin story](https://spectrum.ieee.org/the-origin-story-of-ros-the-linux-of-robotics)) | "The Linux of robotics" | Students spent 90% of their time re-writing the same code; it was free |
| **ArduPilot** | Two people from 2007; the sponsor left in 2016, a non-profit took over ([history](https://ardupilot.org/copter/docs/common-history-of-ardupilot.html)) | [16,700 stars, 22,000 copies](https://github.com/ArduPilot/ardupilot) | A hobby forum plus cheap boards |
| **PX4 / Pixhawk** | One master's student and 14 others, nine months to win a 2009 contest; then rewritten from nothing ([history](https://auterion.com/the-history-of-pixhawk/)) | Over 600 contributors by 2019 | Open hardware standard and a contest deadline |
| **RepRap** 3D printer | One lecturer from 2005 with a research grant; copied itself in May 2008 ([R](https://en.wikipedia.org/wiki/RepRap)) | At least 100 copies in four months | It printed its own parts. Its own shop closed in 2016, crowded out |
| **OpenCV** | An Intel lab from 1999, later Willow Garage ([R](https://en.wikipedia.org/wiki/OpenCV)) | [92,000 stars](https://github.com/opencv/opencv) | Free for business use |
| **SimpleFOC**, motor control | Five authors ([paper](https://joss.theoj.org/papers/10.21105/joss.04232)) | [3,200 stars](https://github.com/simplefoc/Arduino-FOC) | Runs on boards people own |
| **Solo**, open legged robot | A 2.2 kg four-legged robot, about €4,000 of parts ([paper](https://arxiv.org/abs/1910.00093)) | [1,600 stars](https://github.com/open-dynamic-robot-initiative/open_robot_actuator_hardware) | Printed parts, ordinary drone motors |
| **ALOHA**, two arms | Under $20,000; 80–90% on six tasks from 10 minutes of examples [[A](https://arxiv.org/abs/2304.13705)] | [2,400 stars](https://github.com/tonyzhaozh/aloha) | Showed that cheap arms could do fine work |
| **UMI**, hand-held gripper | $73 of gripper plus a $298 camera; 43 of 60 tries, 71.7%, in unseen places [[A](https://arxiv.org/abs/2402.10329)] | [1,700 stars](https://github.com/real-stanford/universal_manipulation_interface) | Collects examples without a robot |
| **SO-101 and LeRobot** | An open arm: $229.88 of parts for a pair, one to steer and one to follow ([parts list](https://github.com/TheRobotStudio/SO-ARM100)) | [29,800 stars](https://github.com/huggingface/lerobot) in under three years | Price, and one format for sharing data |
| **OpenBot**, **Stanford Pupper** | Two authors, a $50 body and a phone ([paper](https://arxiv.org/abs/2008.10631)); a student club ([course](https://pupper-independent-study.readthedocs.io/en/latest/)) | [4,000 stars](https://github.com/isl-org/OpenBot); taught at six universities | Sensors people carry; a ready course |
| **comma.ai** | Ten years to version 1.0 ([C](https://blog.comma.ai/openpilot1.0/)) | [67,000 stars](https://github.com/commaai/openpilot) | A finished thing that works in your own car |

**A warning from the same people.** comma let strangers play a ball-toss with three small arms in the real world for
six days. Of 136 players using 1,640 slots, 46 ever got a ball over the line, and the rig broke 19 times
([write-up](https://blog.comma.ai/balltoss/)): once per 6.5 hours of play (computed: 1,640 × 4.5 minutes ÷ 19).

### Inferences

- None of these solved robotics. Each removed one cost for everyone else: writing drivers, buying an arm, collecting
  examples. **A trustworthy way to test whether a robot knows its own limits would be the same kind of thing.**
- Hardware kits lose to cheaper copies within a few years (RepRapPro, 3D Robotics). Formats, tests and habits last.

### Gaps

Stars measure interest, not use. Budgets for SimpleFOC, ODrive, the Open Dynamic Robot Initiative and comma.ai not found.

## 7. The best proving ground for a robot that says beforehand whether it will succeed

### Takeaway

**Sorting or putting away mixed small objects on a table, with a "skip this one" option.** In production, Amazon has
already measured that a success forecast is worth money there. Homes, surgery, fruit and driving are the wrong places
to begin.

### Cited Findings

- **Stowing items on shelves** [[A](https://arxiv.org/pdf/2505.04572)]. The robot picks which item goes in which bin
  using a small model, trained and *calibrated* (adjusted so that "70%" comes true about 70% of the time) to forecast
  success. Against a version using fixed success rates, throughput rose from 307.6 to 326 items an hour (695 and
  227 shelf pods, p = 0.008). That is 6.0% (computed; the text says about 7%). The robot succeeded only 85.9% of the
  time, yet stowed 224 an hour against 243 for people, because a clean miss costs seconds.
- **It still lacks the stop button.** 4.8% of tries needed a person to clean up. The authors say an "abort model" is
  being developed, and that the learned forecast must be retrained whenever behaviour changes.
- **Picking parcels** [[A](https://arxiv.org/pdf/2305.10272)]. A forecast trained on 394,000 picks raised success from
  95.02% to 96.20% over about 180,000 picks, 23.7% fewer failures. (One count in its table is off by 1,000.)
- **The trap.** The same paper notes that always saying "yes, it will work" is right over 94% of the time. So they
  judged by ranking, not by whether the stated chance was true. Many failures came from things the forecast didn't see,
  such as worn suction cups.
- **Good robots starve you of failures.** One failure per half-hour gives 16 a shift, too few to learn from, says
  [the Atlas team](https://bostondynamics.com/blog/actions-and-agents-for-long-horizon-work/).
- **General programs sit in the useful range.** In 3,800 real trials over 289 table tasks, eight learned programs
  finished roughly 37–68%, four general AI models without robot training 43 to 81%, and people steering the same arm 95.6%
  ([PhAIL](https://arxiv.org/abs/2612.16633), the benchmark's own authors).

### Inferences

A good proving ground needs five things: success between about 50% and 90%, so there is something to forecast; hundreds
of tries a week; a result that a camera or scale can judge; a skip that costs less than a miss; and a person who takes
the skipped ones anyway.

| Candidate | Something to forecast | Cheap tries | Automatic verdict | Skip pays | Fit |
|---|---|---|---|---|---|
| Table sorting, putting away, kit packing | yes | yes | yes | yes | **best** |
| Returned goods, recycling | yes | yes | partly | yes | good second step |
| Lab tubes and plates | partly | yes | yes | yes, samples are dear | good third step |
| Inspection rounds | little: 99% claimed | slow | yes | little | poor |
| Fruit | yes | in season only | partly (bruises show later) | no, someone returns anyway | poor |
| Home chores | yes | slow | no | yes | later |
| Surgery, driving | rare failures | no | no | yes | no |

**The gap is real.** Robin's forecast needed 394,000 picks of one job by one body. Nobody I read shows a forecast that is right for a *new* object, place or body after a few hundred tries. That is
exactly the last clause of Demiurge's definition of "solved".

### Gaps

I didn't find a production system that publishes how true its stated probabilities are, only how much they helped.

## Verdict for Demiurge

1. **What it gives that the others don't.** A filter for choosing jobs: aim only where doing part of the job still pays
   and someone already there does the rest. It also points to the one place where forecasting success has already been
   shown to pay.
2. **Best proof in the real world.** For machines among people: 68% fewer police-reportable crashes over Waymo's
   driverless miles of 2021–2024, tested by an
   [independent insurance institute](https://www.iihs.org/api/datastoredocument/bibliography/2374). For handling, and
   closest to our aim: a calibrated success forecast raised a production robot's rate by about 6%
   ([922 shelf pods, the makers' own controlled test](https://arxiv.org/pdf/2505.04572)). The four-question pattern
   itself has no proof; I fitted it to known outcomes.
3. **Where it breaks.** Waymo contradicts the pattern, and Fetch and iRobot show that a good area doesn't save a
   company. On forecasting, Robin's authors found that "always yes" scores over 94%, and that worn parts nobody
   measured caused many failures.
4. **What it costs.** (a) Leaders: about $27 billion raised and 18 years for Waymo; over 200 people and about seven years for
   Everyday Robots, which was closed. (b) Small teams: $50,000 to start ROS; 15 students and nine months for the first
   Pixhawk; $371 for a UMI gripper with its camera; about $230 of parts for a pair of SO-101 arms.
5. **What a small team could do that large labs neglect.** Publish, for a cheap arm anyone can build, every forecast
   *before* each try and every result after it, including breakdowns, on objects the system hasn't seen. Companies
   publish the gain, not the honesty of the numbers. I found no shared test of this kind for a low-cost arm in my
   reading; other notes in this round may know of one.
6. **The smallest experiment.** Under $400 and two weeks. One SO-101 pair (about $230), a camera, 40 household objects,
   three bins. Collect 150 tries with 20 objects. Then freeze everything and make 300 tries with the 20 *unseen* objects,
   writing down the chance of success before each. Shuffle the order; let a camera judge the result and a person
   check it. Plan for a breakdown about every six hours.
   Compare with (i) the running average so far, (ii) the running average for each object, and (iii) a person's guess
   from the same photo. Score with the Brier score (the average squared gap between forecast and outcome). Then skip
   the least promising quarter and see how the rest do.
   *What the size can show (computed):* if the kept 225 succeed 80% of the time and the skipped 75 only 40%, that gap
   is over six standard errors; a gap of 15 points is a little over two.
   **Drop the approach if** the forecast's Brier score isn't better than both running averages, or if skipping the
   worst quarter lifts the success of the rest by less than 5 points. If the overall success is above 90% or below
   30%, the test says nothing: change the objects, not the rule.
7. **Borrow.** Take the filter and the proving ground, not a business: put table sorting with a "skip" option on the
   "one arm" and "many tasks" rungs. Confidence is medium: high that the area is right, medium that the pattern holds
   beyond the cases that produced it.
