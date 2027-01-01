# What came out

1 January 2027. Three tests: one in the computer, two on a real front that others photographed and laser scanned. **The surveyor itself has never been built.**

## Against the marks

| | Mark (*proposed*) | Result | |
|---|---|---|---|
| 1 | Up to 3 m: 5 mm | 2.0 mm, **simulated** | passes on paper |
| 2 | 10 to 30 m: 10 mm | 4.7 mm, **simulated** | passes on paper |
| 3 | Lean over 20 m: 10 mm | **11.4 mm, simulated** | **fails** |
| 4 | 10 to 30 m, from 40 m away: 15 mm | 6.2 mm with a 50 mm lens, **simulated** | passes on paper |
| 5 | Its own 90 % range holds 85 to 95 % | 89 %, **simulated**; 83 to 89 % in the harder checks | passes, barely |
| 6 | One front in 30 minutes | About 15 minutes, **a guess** | not tested |
| 7 | Set it down, press once | The design does that | not tested |
| 8 | 10,000 kr. | 9,400 kr., of which 910 are guesses | passes. The 50 mm lens isn't in it |
| 9 | Nothing but bought and printed parts | Five printed parts, all inside 256 mm | passes in the drawing |
| 10 | 3 kg without the stand | 1.5 kg, **computed** | passes on paper |
| 11 | DXF and IFC, read by another program | DXF: FreeCAD 26.3 reads every line. IFC: valid, but **FreeCAD's importer crashed** before it read the file | DXF passes, **IFC isn't proven** |
| 12 | One splat in the same coordinates | One `.ply`. Its blobs lie on our wall, half within 5 mm | passes, **but it is still blurry** |
| 13 | Laser class 2 | The bought meter is class 2 | passes |

"95 %" means that 95 of 100 distances are off by less.

## Test 1: in the computer

An assumed house, 24 m wide and 20 m high, seen from 12 m. Each round had its forecast first.

| Round | What it tried | Up to 3 m | 10 to 30 m | Lean | Forecast |
|---|---|---|---|---|---|
| [1](PREDICTION.md) | A turning head with a laser, five places | 2.0 | 10.0 | 14.0 | lean outside |
| [2](PREDICTION-2.md) | A pole with a laser | 2.0 | 7.3 | 23.5 | lean outside |
| | The same photos, no laser, one 20 m measured by hand | 2.0 | 6.6 | 21.4 | **so the laser came off** |
| [3](PREDICTION-3.md) | A light stand, and a map of the lens | 1.7 | 4.9 | 10.3 | held |
| [4](PREDICTION-4.md) | Turned half round at every second stop, level read once per stop | 2.1 | 5.5 | **91.4** | **lean far outside** |
| [5](PREDICTION-5.md) | **The design:** the same, level read at every photo | **2.0** | **4.7** | **11.4** | held |

All in mm, 95 %. What moves the last line:

| | Up to 3 m | 10 to 30 m | Lean |
|---|---|---|---|
| No map of the lens | 2.3 | 6.4 | 13.3 |
| The stand sways twice as much | 2.1 | 4.7 | 15.1 |
| One way only, 32 photos | 3.0 | 6.7 | 14.3 |
| A stop every 3 m | 3.3 | 8.8 | 15.7 |
| Half of the front is hidden by trees and cars | 2.7 | 6.1 | 12.5 |
| Courtyard, 8 m away | 2.0 | 5.3 | 10.3 |
| Courtyard, 5 m away | 2.6 | 6.7 | 10.6 |
| 40 m away, 17 mm lens | 3.0 | 6.8 | 23.1 |
| 40 m away, 50 mm lens | 1.4 | 6.2 | 19.4 |

With everything doubled, and on three other houses, it stayed at 2.0 to 2.4, 4.7 to 5.7 and 10.6 to 11.8 mm.

**Lean is the weak spot, and we stopped tuning it.** The level sensor is the limit. A plumb line that hangs in the picture is a cheap second opinion, and the better one for a wall that matters.

## Test 2: a real front, photos against a laser

[ETH3D](https://www.eth3d.net/datasets) "facade": 76 photos of a four-storey brick building, 24 MP, and a laser scan. We used the photos alone and then compared. **Measured, by others.**
[The forecast](PREDICTION.md) came first.

| | Forecast, 90 % range | Came out |
|---|---|---|
| Half of our points are closer to the scanned surface than | 2 to 8 mm | **4.1 mm** |
| Nine of ten | 8 to 30 mm | **12.1 mm** |
| Distances up to 3 m, 95 % | 6 to 25 mm | **11.3 mm** |
| Distances of 10 to 30 m, 95 % | 10 to 40 mm | **23.0 mm** |
| Size, from five made-up laser shots | less than 0.1 % | **0.023 %** |

All five are inside. 68 of the 76 photos could be placed.

**This is four to five times worse than the 2.0 and 4.7 mm of the simulation, and it doesn't prove marks 1 to 4.** Some of it isn't the method: the walk wasn't ours, the photos were taken from further away
(half from more than 17 m), the lens was refocused, and the comparison itself has about a pixel of noise, which is 4 mm. How much each part adds, we don't know.

*After seeing this:* a lens model with 12 numbers instead of 9 brings 10 to 30 m from 23.0 to 15.1 mm, and the half-way point to the surface from 4.1 to 3.0 mm. What the 9 numbers leave over is 0.14 px in this lens. The
simulation assumed 0.25, so it was strict there.

## Test 3: the lines

![The true-scale picture of the front, with the windows that the software drew](front.jpg)

*Photos: [ETH3D](https://www.eth3d.net/), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). This picture and the files in `sample/` are made from them and have the same licence. Yellow: a person must look at it.*

The same building. The software makes a picture of the wall at true scale, finds the windows, and draws two sides and a top. Then we looked where the wall steps back in the laser scan.
**Measured, by others.** [The forecast](PREDICTION-6.md) came first.

| | Forecast, 90 % range | First try | Second try |
|---|---|---|---|
| Windows found | 60 to 95 % | **12 of 14, 86 %** | 11 of 14 |
| Half of the sides are off by less than | 4 to 20 mm | **8.0 mm** | 5.1 mm |
| Nine of ten | 15 to 80 mm | **11.7 mm, better than the range** | 11.2 mm |
| Width of a window, half are off by less than | 5 to 25 mm | **8.5 mm** | 5.6 mm |

- **The first try counts.** The second was made after we saw the first one's errors, so it proves less.
- The first try assumed that the wall is flat. It isn't: at the top it bulges by almost 4 cm. In the second try the picture follows the bulge.
- **We set up the window finder on this same picture,** without looking at the laser. On another house it will find fewer until it has been tried on more.
- Both tries draw windows too narrow, by 7 to 10 mm on average. We don't know why.
- The two that are missing are in the basement, at the edge of the picture.
- **We didn't check the tops against the laser.** In the first try two were unclear, and the software said so itself. In the second try one top is about 40 cm too high, above a closed shutter, and the software **didn't** notice. So
  look at every window before you use the lines.

**The shape of the wall:** compared at 279 spots, half of ours are within **1.9 mm** of the laser's and nine of ten within 6.2 mm. Calling the wall flat would be off by 8.3 and 31 mm.

**The files** are in [`sample/`](sample/), with the windows of the first try. 43 lines went out as DXF, DWG and IFC. FreeCAD found the same 43 lines with the same total length in the DXF. The DWG came back unchanged, but the same library wrote and read it. **Nobody has opened any of
them in Revit.**

**The splat:** made with [Brush](https://github.com/ArthurBrussee/brush) 0.3 from the same photos, 1,600 px wide, on a Mac. There was no forecast for it. The blobs on the wall lie within 5 mm of our wall, half of them, and mostly
a little behind it, so it fits the lines. It is a proof, not a pretty one: we stopped after 3,500 steps of the usual 30,000, with 79,000 blobs. Against nine photos that it never saw it reaches 20 dB, at 3,000 steps. Good ones are well above 25, as a rule of thumb. Some viewers will show it lying on its back,
because the file says that y points up. In ours, z does.

## What we don't know

- **Everything about the real tool.** How much the stand sways after two seconds (we assumed 0.025°), how much the level sensor bends (0.01°), and how well a lens can be mapped at home.
- Plaster. This front is brick, which is easy to match. A white wall without marks has little to hold on to.
- Glass balconies, scaffolding, ivy, and narrow yards with many corners.

## Run it again

```sh
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python surveyor/simulate.py     # test 1, half a minute. --first to --fourth for the rounds, --check for the harder check
```

Tests 2 and 3 need `facade_dslr_jpg` and `facade_dslr_scan_eval` from [ETH3D](https://www.eth3d.net/datasets), unpacked into `WORK/eth3d/<archive name>/`. Then, in
[`front/`](front/), with [these packages](front/requirements.txt): `details.py WORK`, `solve.py WORK`, `laser.py WORK`, `pairs.py WORK 0`, `place.py WORK 0` for test 2. For test 3, first try: `picture.py WORK 0 flat`,
`windows.py WORK flat`, `lines_against_laser.py WORK flat`. Second try: the same with `0` in place of `0 flat` and `flat`. `write_lines.py WORK 0 flat` writes the files and needs
[LibreDWG](https://www.gnu.org/software/libredwg/) in `$LIBREDWG`. The splat: `splat.py WORK 0`, then Brush on `WORK/splat/set`, then `splat_check.py`.
