# Scan a home

A phone recording goes in, a measured copy of the rooms comes out. It is made for one job: to design a robot for a home, and later to let the robot
[rehearse its moves in the copy](../research/research_notes/Household%20robot/25_planning_in_a_scanned_home.md).

**How good is it?** On three public rooms that it had never seen, compared with a laser:

| | Mark | New | Bonk Scan before |
|---|---|---|---|
| Error of a distance between two walls or surfaces, half are below | 10 mm | **6 mm** | 13 mm |
| The same, nine of ten are below | 20 mm | **27 mm, fails** | 40 mm |
| Found, of what the camera looked at | 90 % | **76 %, fails** | 79 % |

The first failure comes from one large room, where the phone lost its way by 15 cm. So scan one room at a time. [All results](RESULT.md)

![The old shape, the new shape, the painted copy, and a real photo that was kept out of it](example.jpg)

*A public room from [ARKitScenes](https://github.com/apple/ARKitScenes) (Apple Inc.).*

It continues [Bonk Scan](../archive/README.md): the phone app stays the same, and this replaces what happens to the recording afterwards. Everything runs on your
own computer. Nothing is uploaded.

## Make a scan

You need an iPhone Pro or iPad Pro with a depth sensor, and the Bonk Scan app.

1. **Turn on all lights and open all inner doors.** Close curtains if the sun comes in. A mirror always looks like a hole into another room.
2. **Measure one distance with a tape,** wall to wall, 3 m or more. Write it down. It is the only check that doesn't come from the phone.
3. **Walk slowly,** about one step a second, 1 to 2 m from what you scan. When the app says "Slow down", stop for a moment.
4. **Each room twice.** First once around along the walls, looking into the room. Then again the other way, looking at the walls. End where you began: closed loops
   take the drift out.
5. **Go close, about 60 cm, to what the robot will use:** worktops, sink, dishwasher and washing machine (open and closed), shelves, door handles, door frames.
6. **Get the floor,** also under the table and in the corners. It decides where the robot can go.
7. **One recording per room or two,** at most 5 minutes each. Stand still in every doorway for a moment, so that the rooms can be joined. If the phone gets hot, it stops
   taking photos: pause until it is cool.
8. **Get the recordings off the phone.** In the Files app: On My iPhone, Bonk Scan, Captures. Send the newest `.bonkcap` **and** the `.photos` with the same name to the Mac
   by AirDrop. The app keeps only the eight newest recordings and deletes older ones by itself.

**A scan of a home is private.** It goes into no repository, onto no server, and to no scan company.

## Make the copy

```sh
cd scan
uv run --python 3.12 --with-requirements requirements.txt python scan.py my-scan.bonkcap out/
uv run --python 3.12 --with-requirements requirements.txt python measure.py out/ --width 0.53 --turn 0.735
```

| File | What it is |
|---|---|
| `surface.ply` | The surface, for measuring. Only what trusted readings show. A gap means: unknown |
| `home.obj`, `.mtl`, `.png` | For looking at. Painted with the photos, and places that the sensor doubts are filled in. Opens in Preview and Blender |
| `sizes.json` | Clear distances between walls, heights of worktops, tables and shelves, ceiling, narrowest passages |
| `plan.png` | The floor from above. Bright cyan: the robot can turn there. Dark cyan: floor that it covers while it drives there. Grey: floor that it can't get to. White: something is in the way. Black: not seen |
| `poses.npz`, `report.json` | Where the phone was, and how much was corrected |

## How it works

1. **Take the drift out.** The phone knows its way well for a second and worse over minutes. So the recording is cut into pieces of 1.5 seconds, and all pieces move until
   the surfaces and photo details that they share agree. [`poses.py`](poses.py)
2. **Correct the depth sensor.** The one we could test reads about 8 mm too near. Yours may differ: if the distance that you measured with a tape is 1 cm longer than in `sizes.json`, add half of
   that, 5 mm, and run it again with `--sensor 13`.
3. **Merge the depth pictures.** Near and square-on readings count more. A surface that few frames saw, or that many looked straight through, is dropped. [`fuse.py`](fuse.py)
4. **Paint.** Every spot takes its fine detail from the one photo that saw it best, and its colour from all of them, so there are no seams. [`texture.py`](texture.py)
5. **Measure.** [`measure.py`](measure.py)

## What we learned from other tools

| Tool | What it does | Here |
|---|---|---|
| Polycam | Asks for [a distance of 1 to 2 m, slow steps, and the corners between floor and wall](https://learn.poly.cam/hc/en-us/articles/34295265957140-Improving-Scan-Accuracy-Best-Practices-for-Interior-Spaces) | The same advice, above |
| Polycam | Says to [walk in a loop and come back to the start](https://learn.poly.cam/hc/en-us/articles/36655587097620-How-to-Use-Space-Mode-with-LiDAR-enabled-devices) | The same, and step 1 uses every place that was seen twice |
| Polycam | [Fills gaps with an estimate](https://learn.poly.cam/hc/en-us/articles/50434745985556-How-Accurate-Are-Polycam-Scans) | Only in the copy for looking at. The one for measuring keeps its gaps |
| RTAB-Map | [Changes the path that the phone reports whenever it recognises a place](https://www.github.com/introlab/rtabmap/discussions/1184) | All places at once, after the recording |

In [a comparison of five phone apps](https://isprs-archives.copernicus.org/articles/XLVIII-2-W8-2024/431/2024/), those that recognise places were the best for medium-sized areas. Polycam states
[about 13 mm](https://learn.poly.cam/hc/en-us/articles/50434745985556-How-Accurate-Are-Polycam-Scans) for ordinary rooms. We didn't test Polycam, so this is no comparison. Its help pages refuse automatic readers, so what we say about them comes from a search
engine's summary.

## Files

[`PREDICTION.md`](PREDICTION.md): the forecast, written first. [`RESULT.md`](RESULT.md): what came out. [`evaluate.py`](evaluate.py): the comparison with the laser.
[`load.py`](load.py): reads recordings. [`test_scan.py`](test_scan.py): made-up rooms with known sizes.
