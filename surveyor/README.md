# A surveyor for house fronts

![The head: a camera that nods between two white pillars, under a cyan lintel, on a light stand](head.png)

A camera on a light stand, and a laser meter. You walk along the front with it, and get what a *landmåler* delivers: lines in a `.dwg`, and a splat of the same front.

**It exists only on paper.** Nothing was built, and nothing was ordered. The camera method was tried on a real front that others photographed and laser scanned.

| | Mark (*proposed*) | Result |
|---|---|---|
| Width of a window, up to 3 m | 5 mm | 2 mm, **simulated** |
| Distances of 10 to 30 m | 10 mm | 5 mm, **simulated** |
| Lean, top against bottom of 20 m | 10 mm | **11 mm, simulated. Fails** |
| 10 to 30 m, from 40 m away | 15 mm | 6 mm, **simulated**, with a longer lens |
| Price | 10,000 kr. | **9,400 kr.** ([list](bom.csv)) |

95 of 100 errors are below these numbers. On the real front, with photos that weren't taken our way, distances up to 3 m came out at **11 mm** and 10 to 30 m at **23 mm**, **measured**. So don't trust the
simulated numbers before our own first test. [All results](RESULT.md)

## The idea

**The camera is the instrument.** A surveyor's total station turns a laser to one point after another, and needs precise motors for it. A photo measures thousands of directions at once. What a camera can't know is
size and which way is down, so it gets help:

- **Directions: photos.** Every detail is in many of them, taken from different places, and that fixes where it is.
- **Size: one distance of 20 m,** measured with a bought laser meter between two printed blocks at the foot of the wall.
- **Down: a level sensor on the camera,** read at every photo. At every second stop the stand faces the other way and the camera looks over the top, upside down. That cancels the sensor's error.

A laser on the head was our first design. The simulation showed that one good distance by hand does the same, so it came off.

## Use it

![The walk, from above and from the side](walk.svg)

1. **Put the two blocks at the foot of the wall,** about 20 m apart. Set the meter into one and measure to the other. Type the number into the phone.
2. **Set the stand down about 12 m from the front,** at one end. In a courtyard, 5 to 8 m is fine. The mark on the stand points at the house. Hang a bag of 4 kg on it.
3. **Press once on the phone.** The camera waits two seconds, nods, and takes two or three photos. The phone says when it's done.
4. **Walk 1.5 m, turn the stand half round, press again.** Go on to the other end.
5. **Push the stand up to 2.8 m and come back the same way.**

That is 32 stops and 64 photos for a front of 24 m, about 15 minutes, **a guess**. An overcast day is best: shadows that move confuse the software.

- **Never leave the stand alone.** By our sum it tips at a wind of 6 m/s without the bag, and 9 m/s with it.
- **From 40 m,** use a 50 mm lens and walk 40 m. It isn't in the price.
- **If the lean matters,** hang a plumb line where the photos see it.

## What you get

| The surveyor's layer | What is in it | Can we make it today? |
|---|---|---|
| `K21-H--z` | Windows and doors: two sides, exactly upright, and a top | **Yes, tried** |
| | The bar across the window | Not yet |
| `K21-M--0` to `-5` | The front seen from above, once per storey | Only the flat parts of the wall |
| `K29----z` | Cuts from top to bottom | Only between the windows. No cornices or sills |
| `V53----1`, `A371---`, `Terrænkote` | Pipes, dormers, ground heights | Not yet. Draw them by hand on top of the picture |

Windows have **no bottom line,** just like in a surveyor's file, and for the same reason: from the ground, the sill hides it. What the software isn't sure of goes into a layer of its own, `K21-H--z-tjek`, for you to look at.

| File | For |
|---|---|
| `front-3d.dwg`, `front-flat.dwg`, also as `.dxf` | Revit: *Insert, Link CAD*, unit millimetre |
| `wall.png` | The front as one flat picture at true scale, 5 mm per pixel. Tetragon can lay it under a drawing |
| `front.ply` | The splat, in metres, from the same corner as the lines |
| `front.ifc` | Other BIM programs. Not proven |

![The flat file: windows, cuts and the front from above](sample/front-flat.png)

*[The sample](sample/), drawn from public photos. The yellow tops need a person's eye.*

**Revit** should take the lines. Nobody has tried yet, so open the sample first. It doesn't show splats by itself: [V-Ray](https://documentation.chaos.com/space/VREVIT/161251596) or
[LCC for Revit](https://aecmag.com/news/ai-tool-transforms-gaussian-splats-into-revit-models-lcc-for-revit/) can. **Tetragon** has no import for `.dwg` or `.dxf` today. It can take the picture and single
measurements with their ±.

## Build it

| Part | What it does |
|---|---|
| Used Sony a6400 or a6100 with a 17 mm lens | The photos. Focus and aperture are set once and locked with tape |
| [Five printed parts](cad/) | Frame, cradle, lintel, two blocks. All fit a 256 mm printer |
| One servo, a bearing | Nods the camera |
| Level sensor SCL3300, on the cradle | Which way is down |
| ESP32 board, power bank | Runs it, and shows a page on the phone |
| Wired remote with two optocouplers | Presses the shutter |
| Leica DISTO D2 | The 20 m, and checks |
| Light stand, 2.9 m | Carries it |

The head weighs about 1.5 kg, **computed**. Nothing touches while the camera swings from 20° down to straight over the top, **checked in the drawing**.

**Still to be written:** the small program in the head and its phone page, and the step that reads the blocks and the level out of the photos. What works today starts with the photos and ends with the lines.

## Do this first

**Before you buy anything:** take a front for which you already have a surveyor's `.dwg`. Photograph it with any camera that has a fixed lens: 1.5 m between the photos, there and back, camera once low and once high, the same
focus all the time. Then lay our lines over the surveyor's. That costs nothing, and it is a better test than all of the above.

If that is good: the camera and lens, then the stand, and measure how much the stand sways. We assumed 0.025°, and the lean depends on it.

## What it isn't for

Cadastral surveys, and the floor areas that are registered for owner-occupied flats, need a [licensed surveyor](https://www.retsinformation.dk/eli/lta/2023/614/pdf). It can't see roofs from the ground. Rooms are for
[`scan/`](../scan/).

## Files

[`REQUIREMENTS.md`](REQUIREMENTS.md): the marks. [`PREDICTION.md`](PREDICTION.md) to [`-6`](PREDICTION-6.md): the forecasts, each written before its test. [`RESULT.md`](RESULT.md): what came out.
[`simulate.py`](simulate.py): the simulation. [`cad.py`](cad.py): the head. [`front/`](front/): from photos to lines. [`bom.py`](bom.py) adds up the list.
