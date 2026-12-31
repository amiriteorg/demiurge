# Will it hold, and how much does it bend?

31 December 2026, second round. Hand calculations by [`structure.py`](structure.py). Nothing here was measured or simulated. Parts of the stiffness are guesses, and the script marks them.

## How far the hand sinks

3 kg put into the hand, 60 cm from the shoulder. Pass mark: 10 mm.

| | First round | Now |
|---|---|---|
| Straight ahead, 0.7 m high | 2.9 mm | **3.4 mm** |
| The same at 1.6 m | 3.2 mm | 3.8 mm |
| Arm straight to the side at 1.6 m | 3.9 mm | 4.6 mm |
| Arm stretched to 95 cm at 1.6 m | | 6.5 mm |
| All guessed stiffnesses only half as good | 4.8 mm | 5.6 mm |

The parts of the arm have other lengths now, and the shoulder stands further from its column. The very first design, with plates instead of tubes, let the hand sink 7.0 mm.

Not in these numbers: play in the worm gear. Each 0.1 mm of play between its teeth is 0.9 mm at the hand. The maker allows 0.04 to 0.14 mm.

## What breaks first

5 kg in one hand, the arm stretched to 95 cm, times 1.5 for jolts. That is more than we ask of it.

| Part | Load | It may have | Factor |
|---|---|---|---|
| **Worm wheel** AG1.5-30R1, standing still | 17 N·m | 20.8 ([maker](https://khkgears.us/media/dzccwecq/catalog-2025-worm-gears.pdf), slow turning) | **1.2** |
| **Shoulder bearing** 61808 | 3,540 N | 4,200 (shop listing) | **1.2** |
| **Elbow bearing** 61806 | 2,150 N | 2,900 (from memory) | **1.4**, before 1.6 |
| Rail blocks, tilting sideways | 58 N·m each | 120 (from memory) | 2.1 |
| Belt, arm and 5 kg, balancer broken | 160 N | 600 (from memory) | 3.7 |
| Upper arm tube | 21 MPa | 240 | 11.6 |
| Column | 8 MPa | 240 | 29 |

With 3 kg at 60 cm, which is what we do ask, the shoulder bearing has a factor of 3.9 and the turning worm wheel 1.9.

**The brake at the lift** holds arm and 3 kg nine times over while the balancer works, and 1.4 times over if the balancer's cable breaks.

## Does the worm gear really lock?

- With a friction of 0.10 or more between its teeth, yes. With 0.05 it can be pushed back. Grease, wear and shaking push it that way.
- This is the thing to test first on a bench. If it slips, the wrist needs a small brake.
- It also wastes work: only about 36 % of the motor's work arrives. The motor then uses 37 % of its rating to lift 3 kg.

## What the suction cup holds

One silicone cup of 12 mm sits in the tip of one finger of the right hand. Its lip folds inwards, so we count 10 mm (a guess).

| Vacuum | Pull | Hanging, margin 2 | On an upright face, margin 2 |
|---|---|---|---|
| 54 kPa, the pump's best | 4.3 N | 217 g | 108 g |
| **50 kPa, what we count with** | **3.9 N** | **200 g** | **100 g** |
| 25 kPa, a leaky surface | 2.0 N | 100 g | 50 g |

- **It is for paper, cards and small packs,** not for plates. The upright column assumes a friction of 0.5.
- A thing must be taken near its middle, at most 5 mm aside at full load. One cup can't resist tilting.
- Cloth and open mesh leak. Nobody has tested how much.
- The hose holds about 21 ml. The pump empties it in 0.1 to 0.2 seconds.
- **The path:** pump, valves and sensor sit in a lined box in the base. The hose runs up inside the pillar, along the arm, and past the wrist in a loose loop. The loop isn't drawn.
- The two valves are made for pressure. Whether they seal a vacuum must be tested.

## Shaking

Two tall columns with heavy arms at the top swing slowly: about **8 times a second forward, 9 sideways** if the top beam's corners are stiff, and only 5 if they are loose.
The robot must move gently when its arms are high, or wait a moment before it grips.

## Carrying it

| Module | First round, kg | Now, kg |
|---|---|---|
| Base without battery, with balancers, wheels and pump | 19.5 | **19.3** |
| Battery | 9.5 (guess) | 9.5 (from the shop's page) |
| One column with rail, belt and duct, two of these | 7.1 | 6.6 |
| One arm with its slide, two of these | 6.0 | 5.9 |
| Steel plate | 3.2 | none |
| Beam and lintel with camera and light | 1.0 | 1.4 |
| **Everything** | 59.6 | **55.1** |

**4.9 kg are free under the mark of 60.** About 10 kg of the weights are still pure guesses, for example wiring, hands and wheel forks. They could be wrong by almost half before the mark falls.
The base alone has only 0.7 kg to spare.

## Battery

48 V and 20 Ah give about 870 Wh that can be used. **Every power figure is a guess**: computer 20 W, sensors 15, motors awake 25, driving 25, arms 30, vacuum pump 3, losses 15.
Together 133 W, so **about 6.5 hours**. If the guess is wrong by a factor of two, 3.3 hours, and that would miss the mark of 4.

The battery is 143 mm high, and so is its place in the base. There is nothing to spare.

## The covers

They carry nothing. A duct is printed 0.8 mm thick with ribs, so a kick can dent it, and seven pieces per side can be replaced one by one. The belt, the balancer's cable, the wires and
the hose run inside, through a slit 8 mm wide beside each rail. A brush strip closes the slit. How they are led there isn't drawn yet.

Both plates of the base have a pocket in front of each column, because the slide dips into the base when a hand goes to the floor. What the pockets cost in stiffness isn't computed.

## Not checked

Screws and rivets, the bent plates of the wheel forks, how a skate wheel is joined to its motor, fatigue, the seats that hold the bearings, heat in the motors, and any part by finite elements.
