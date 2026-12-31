# Parts and money

31 December 2026, second round. The list is [`bom.csv`](bom.csv), added up by [`bom.py`](bom.py). **Nothing was ordered.** Prices are before shipping, tax and customs.

**About $6,230. The mark is $6,000, so the design still fails it, by $234.** The first round came to $6,809.

| Group | First round, $ | Now, $ |
|---|---|---|
| 16 smart motors, 4 servos, 2 small ones for the jaws | 2,464 | 2,103 |
| Lifts: rails, balancers, brakes, belts, columns | 849 | 849 |
| Battery, wiring, two emergency stops | 770 | 837 |
| Arms and hands without motors | 842 | 834 |
| Base: wheels, cut plates | 575 | 549 |
| Camera, laser scanner, small sensors | 438 | 405 |
| Computer | 549 | 259 |
| Screws, glue, filament | 208 | 226 |
| Suction | | 97 |
| Light, speaker, paint, brush strips | 113 | 75 |

## How sure are the prices?

| | First round, $ | Now, $ |
|---|---|---|
| Read on the shop's own page | 3,986 | 3,080 |
| Only seen in a search result | 534 | 1,687 |
| **Our guess** | 2,288 | **1,467** |

The biggest guess is the cut plates: $450, because web shops give a price only for an uploaded drawing. **The columns may be too cheap in this list.** We guess $60 for each
tube. One shop asks $218 for one that is close, which would add $316.

## What made it cheaper

| | Saves, $ | What it takes away |
|---|---|---|
| Small computer instead of the strong one | 290 | **It moves the robot, but can't understand pictures.** Another computer on the network has to. The strong one costs $270 more |
| Four small servos turn the wheels, not four motors | 235 | Reserve. To turn from standing takes 74 % of what they may give all day |
| Contactor, fuses and a resistor instead of the maker's power board | 100 | We must wire it ourselves |
| Weaker shoulder motors | 130 | The hand pushes sideways with 10 N all day, before 13 |
| No steel plate in the base | 45 | Some firmness. It tips at 110 N, before 114 |

The battery got $170 dearer. It is now one that a shop really sells, with a weight on the page.

**The lift stays as it is,** although it uses only 31 % of its motor with 3 kg. With 10 kg in two hands it uses 60 %, and its motor is already the cheapest of the four kinds.

## What $6,000 would take

$234 are missing. Each of these would do it, or nearly. **I took none of them.**

- **A battery from an online marketplace,** $239 with charger. Saves about $280. Its seller says 6.5 kg, but the cells alone should weigh about 7.5 (our sum). I don't trust that page.
- **Servos in the wrists** in place of four of the six motors. Saves about $240. Then the hands can't feel how hard they push.
- **Simpler worms and cheaper jaw screws.** Saves about $80 and up to $140, together a little too little. The worm is already [the weakest assumption](README.md#the-weakest-assumption), and
  the cheap screws were only seen in search results.

To start with one arm leaves out about $1,600.

## Bought, cut or printed

- **Bought:** motors, gears, bearings, rails, balancers, brakes, pump, electronics.
- **Cut by a web shop from sheet or tube:** 16 kinds of part, see [`cad/`](cad/).
- **Printed:** 13 kinds. 14 of the pieces are the ducts beside the columns. All fit a printer of 256 mm.
- **Turned or milled:** none planned. **Three doubts:** the bearing seats need a tighter fit than a laser cuts, so they must be glued. The worm's shaft and wheel must be joined to a
  motor. The skate wheels must be joined to the drive motors, and that part isn't drawn. If gluing isn't good enough, a machine shop has to make a few rings. Then requirement 16 fails.

The [CAD files](cad/) show first shapes. Motor bolt patterns, bends and tolerances are missing. They can't be ordered as they are.
