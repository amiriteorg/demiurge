# Will it hold, and how much does it bend?

31 December 2026. Hand calculations by [`structure.py`](structure.py). Nothing here was measured or simulated. Parts of the stiffness are guesses, and the script marks them.

## How far the hand sinks

3 kg put into the hand, 60 cm from the shoulder. Pass mark: 10 mm.

| | Sinks |
|---|---|
| **First design** (two plates with a printed core) | **7.0 mm**, of it 4.2 from the upper arm twisting |
| **Now** (aluminium tube 60 × 40 × 2 mm, same weight) | **2.9 mm** |
| The same at 1.6 m height | 3.2 mm |
| Arm straight to the side at 1.6 m | 3.9 mm |
| All guessed stiffnesses only half as good | 4.8 mm |

My first estimate in [CONCEPTS.md](CONCEPTS.md) said about 1 mm. It forgot that a bent arm twists its own upper part. The [forecast](FORECAST.md) said 2.5 mm (1.2 to 6),
and the first design missed that range. So the links became tubes. The simulated shape and weight stayed the same.

Not in these numbers: play in the worm gear. Each 0.1 mm of play between its teeth is 0.9 mm at the hand. The maker allows 0.04 to 0.14 mm.

## What breaks first

5 kg in one hand, the arm stretched to 95 cm, times 1.5 for jolts. That is more than we ask of it.

| Part | Load | It may have | Factor |
|---|---|---|---|
| **Worm wheel** AG1.5-30R1, standing still | 17 N·m | 20.8 ([maker](https://khkgears.us/media/dzccwecq/catalog-2025-worm-gears.pdf), slow turning) | **1.2** |
| **Shoulder bearing** 61808 | 3,550 N | 4,200 (shop listing) | **1.2** |
| Elbow bearing 61806 | 1,810 N | 2,900 (from memory) | 1.6 |
| Rail blocks, tilting sideways | 53 N·m each | 120 (from memory) | 2.3 |
| Belt, arm and 5 kg, balancer broken | 162 N | 600 (from memory) | 3.7 |
| Upper arm tube | 21 MPa | 240 | 11.5 |
| Column | 8 MPa | 240 | 29 |

With 3 kg at 60 cm, which is what we do ask, the shoulder bearing has a factor of 3.9 and the turning worm wheel 1.9.

**The brake at the lift** holds arm and 3 kg eight times over while the balancer works, and 1.4 times over if the balancer's cable breaks.

## Does the worm gear really lock?

- With a friction of 0.10 or more between its teeth, yes. With 0.05 it can be pushed back. Grease, wear and shaking push it that way.
- This is the thing to test first on a bench. If it slips, the wrist needs a small brake.
- It also wastes work: only about 36 % of the motor's work arrives. The motor then uses 37 % of its rating to lift 3 kg.

## Shaking

Two tall columns with heavy arms at the top swing slowly: about **8 times a second forward, 9 sideways** if the top beam's corners are stiff, and only 5 if they are loose.
The robot must move gently when its arms are high, or wait a moment before it grips.

## Carrying it

| Module | kg |
|---|---|
| Base without battery and steel plate, with the vault | **19.5** |
| Battery | 9.5 (guess) |
| One column with rail, belt and its printed wall, two of these | 7.1 |
| One arm with its slide, two of these | 6.0 |
| Steel plate | 3.2 |
| Top beam with camera, light | 1.0 |
| **Everything** | **59.6** |

Both limits hold (20 and 60 kg), but narrowly, and a good part of the weights is estimated. A heavier battery alone could break the second one: packs of this size on sale weigh 6 to 16 kg.

## Battery

48 V and 20 Ah give about 870 Wh that can be used. **Every power figure is a guess**: computer 30 W, sensors 15, motors awake 25, driving 25, arms 30, losses 15. Together 140 W, so
**about 6 hours**. If the guess is wrong by a factor of two, 3 hours, and that would miss the mark of 4.

## The covers

They carry nothing. A wall is printed 0.8 mm thick with ribs, so a kick can dent it, and seven pieces per side can be replaced one by one. They add mass to the columns, which
swing about 1 % slower. The belt, the balancer's cable and the wires run inside, through a slit 8 mm wide beside each rail. How they are led there isn't drawn yet.

Both plates of the base now have a pocket of 48 × 100 mm in front of each column, because the slide dips into the base when a hand goes to the floor. The first drawings lacked it.
What the pockets cost in stiffness isn't computed.

## Not checked

Screws and rivets, the bent plates of the wheel forks, fatigue, the seats that hold the bearings, heat in the motors, and any part by finite elements.
