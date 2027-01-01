# Scan a home

A phone recording goes in, a measured copy of the rooms comes out. It is made for one job: to design a robot for a home, and later to let the robot
[rehearse its moves in the copy](../research/research_notes/Household%20robot/25_planning_in_a_scanned_home.md).

**How good is it?** On five public rooms that it had never seen, compared with a laser:

| | Mark | Our scan | Apple's own mesh |
|---|---|---|---|
| Error of a distance between two walls or surfaces, half are below | 10 mm | **7 mm** | 20 mm |
| The same, nine of ten are below | 20 mm | **25 mm, fails** | 51 mm |
| Found, of what the camera looked at | 90 % | **85 %, fails** | 64 % |

Three of the five rooms fail the second mark, and two pass it. So measure what matters with a tape as well. [All results](RESULT-2.md), and [the first test](RESULT.md)

![The old shape, the new shape, the painted copy, and a real photo that was kept out of it](example.jpg)

*A public room from [ARKitScenes](https://github.com/apple/ARKitScenes) (Apple Inc.).*

It continues [Bonk Scan](../archive/README.md), with [a better phone app](app/README.md) and a new way to turn the recording into rooms. Everything runs on your
own computer. Nothing is uploaded. The first run downloads three free models (1.6 GB) from Hugging Face.

## Make a scan

You need an iPhone Pro or iPad Pro with a depth sensor, and [the Bonk Scan app](app/README.md), version 0.3.

1. **Turn on all lights and open all inner doors.** Close curtains if the sun comes in. A mirror always looks like a hole into another room.
   Best is nobody in the room: people and pets are cut out of the copy, but what they hid stays a gap.
2. **Measure one distance with a tape,** wall to wall, 3 m or more. Write it down. It is the only check that doesn't come from the phone.
3. **Move calmly,** 1 to 2 m from what you scan. A full turn takes 20 seconds or more, a step takes a second. When the app says "Slower", stop for a moment. Of everything here
   this matters most: fast recordings had worse sizes and blurred photos. Dark stripes in the picture are still missing, amber needs another calm pass.
   On a bare wall, keep an edge or a thing in view, or the phone loses its place.
4. **Each room twice.** First once around along the walls, looking into the room. Then again the other way, looking at the walls. End where you began, until the app says "Back at the
   start": closed loops take the drift out.
5. **Go close, about 60 cm, to what the robot will use:** worktops, sink, dishwasher and washing machine (open and closed), shelves, door handles, door frames.
6. **Get the floor,** also under the table and in the corners. It decides where the robot can go.
7. **One recording per room or two,** at most 5 minutes each. Stand still in every doorway for a moment, so that the rooms can be joined. If the phone gets hot, it takes
   fewer photos: pause until it is cool.
8. **Finish, then "Send to Mac".** That is one `.scan` file, about 200 MB a minute, by AirDrop. Old recordings stay on the phone until you delete them: in the Files app, On My iPhone,
   Bonk Scan, Captures.

**A scan of a home is private.** It goes into no repository, onto no server, and to no scan company.

## Make the copy

```sh
cd scan
uv run --python 3.12 --with-requirements requirements.txt python scan.py my-room.scan out/
uv run --python 3.12 --with-requirements requirements.txt python measure.py out/ --width 0.53 --turn 0.735
```

The first command takes about 3 seconds per photo on a Mac with an M3 Pro, so a quarter of an hour for a room of two minutes. Longer recordings take half an hour to an hour. `--model small` is much faster and nearly as good. `--plain` uses no
learned model. Recordings of the older app (`.bonkcap`, with its `.photos` beside it) work too.

| File | What it is |
|---|---|
| `surface.ply` | The surface, for measuring. Only what trusted readings show. A gap means: unknown |
| `home.obj`, `.mtl`, `.png` | For looking at. Painted with the photos, and places that the sensor doubts are filled in. Opens in Preview and Blender |
| `sizes.json` | Clear distances between walls, heights of worktops, tables and shelves, ceiling, narrowest passages |
| `plan.png` | The floor from above. Bright cyan: the robot can turn there. Dark cyan: floor that it covers while it drives there. Grey: floor that it can't get to. White: something is in the way. Black: not seen |
| `poses.npz`, `report.json` | Where the phone was, and how much was corrected |

## How it works

1. **Sharpen the depth.** The sensor has only 256 x 192 dots. For every photo, [a model](https://huggingface.co/depth-anything/prompt-depth-anything-vitl-hf) that runs on your computer looks at the photo and the sensor's
   depth together and draws a finer depth picture. Its shapes are right, its distances are about 2 cm off, so each picture is moved back onto the sensor's readings. [`sharpen.py`](sharpen.py)
2. **Cut out people and pets.** [A second model](https://huggingface.co/Roboflow/rf-detr-seg-medium) finds them in every photo. They are taken out of the photos and the depth pictures before anything is
   built. All photos that show the same place vote, so a bedspread or a face on a poster stays. `--keep-people` leaves everybody in, and so does `--plain`. [`people.py`](people.py)
3. **Take the drift out.** The phone knows its way well for a second and worse over minutes. So the recording is cut into pieces of 1.5 seconds, and all pieces move until
   the surfaces and photo details that they share agree. [A third model](https://huggingface.co/zju-community/efficientloftr) finds those details, also on plain walls. [`match.py`](match.py), [`poses.py`](poses.py)
4. **Correct the depth sensor.** The one we could test reads about 8 mm too near. Yours may differ: if the distance that you measured with a tape is 1 cm longer than in `sizes.json`, add half of
   that, 5 mm, and run it again with `--sensor 13`. Then it stays at exactly that.
5. **Let the pictures vote.** In front of a bare wall the phone can slip by 10 cm within a second. Pictures that most others contradict are left out. [`fit.py`](fit.py)
6. **Merge the depth pictures.** Near, square-on, calm and sharpened readings count more. A surface that few frames saw, or that many looked straight through, is dropped. [`fuse.py`](fuse.py)
7. **Paint.** Every spot takes its fine detail from the one photo that saw it best, and its colour from all of them, so there are no seams. [`texture.py`](texture.py)
8. **Measure.** [`measure.py`](measure.py)

## What we learned from other tools

| Tool | What it does | Here |
|---|---|---|
| Polycam | Asks for [a distance of 1 to 2 m, slow steps, and the corners between floor and wall](https://learn.poly.cam/hc/en-us/articles/34295265957140-Improving-Scan-Accuracy-Best-Practices-for-Interior-Spaces) | The same advice, above |
| Polycam | Says to [walk in a loop and come back to the start](https://learn.poly.cam/hc/en-us/articles/36655587097620-How-to-Use-Space-Mode-with-LiDAR-enabled-devices) | The same, and step 3 uses every place that was seen twice |
| Polycam | [Fills gaps with an estimate](https://learn.poly.cam/hc/en-us/articles/50434745985556-How-Accurate-Are-Polycam-Scans) | Only in the copy for looking at. The one for measuring keeps its gaps |
| RTAB-Map | [Changes the path that the phone reports whenever it recognises a place](https://www.github.com/introlab/rtabmap/discussions/1184) | All places at once, after the recording |

In [a comparison of five phone apps](https://isprs-archives.copernicus.org/articles/XLVIII-2-W8-2024/431/2024/), those that recognise places were the best for medium-sized areas. Polycam states
[about 13 mm](https://learn.poly.cam/hc/en-us/articles/50434745985556-How-Accurate-Are-Polycam-Scans) for ordinary rooms. We didn't test Polycam, so this is no comparison. Its help pages refuse automatic readers, so what we say about them comes from a search
engine's summary.

## Files

[`PREDICTION.md`](PREDICTION.md) and [`PREDICTION-2.md`](PREDICTION-2.md): the forecasts, written first. [`RESULT.md`](RESULT.md) and [`RESULT-2.md`](RESULT-2.md): what came out. [`app/`](app/README.md): the phone app.
[`laser.py`](laser.py) and [`evaluate.py`](evaluate.py): the comparison with the laser.
[`load.py`](load.py): reads recordings. [`test_scan.py`](test_scan.py): made-up rooms with known sizes.
