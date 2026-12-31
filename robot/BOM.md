# Parts and money

31 December 2026. The list is [`bom.csv`](bom.csv), added up by [`bom.py`](bom.py). **Nothing was ordered.** Prices are before shipping, tax and customs.

**About $6,800. The pass mark was $6,000, so the design misses it by about 13 %.** The covers and the light are $113 of that.

| Group | $ |
|---|---|
| 20 smart motors, 2 small ones for the jaws | 2,464 |
| Lifts: rails, balancers, brakes, belts, columns | 849 |
| Arms and hands without motors | 842 |
| Battery, wiring, safety | 770 |
| Base: wheels, cut plates, steel | 575 |
| Computer | 549 |
| Camera, laser scanner, small sensors | 438 |
| Screws, glue, filament | 208 |
| Covers, light, paint | 113 |

## How sure are the prices?

| | $ |
|---|---|
| Read on the shop's own page today | 3,986 |
| Only seen in a search result | 534 |
| **Our guess** | **2,288** |

The biggest guesses are the cut plates ($450, web shops give a price only for an uploaded drawing) and the battery ($300, the cheapest one we saw was $200).

## Where to save

- **Computer.** It went from $249 to $399 [in July](https://cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101). A computer you own, reached by Wi-Fi, could think for the robot. A small board on it would do.
- **Jaw screws.** $89 each in the one shop we could read. Search results show them from $18.
- **Start with one arm.** That leaves out about $1,700 (motors 820, half of the lift and arm parts).

## Bought, cut or printed

- **Bought:** motors, gears, bearings, rails, balancers, brakes, electronics.
- **Cut by a web shop from sheet or tube:** 15 kinds of part, see [`cad/`](cad/).
- **Printed:** 9 kinds, 14 of the pieces are the two walls. All fit a printer of 256 mm. The walls alone take about 40 hours of printing (a guess).
- **Turned or milled:** none planned. **Two doubts:** the bearing seats need a tighter fit than a laser cuts, so they must be glued. And the worm's shaft and wheel must be joined to a motor. If gluing
  isn't good enough, a machine shop has to make a few rings. Then requirement 16 fails.

The [CAD files](cad/) show first shapes. Motor bolt patterns, bends and tolerances are missing. They can't be ordered as they are.
