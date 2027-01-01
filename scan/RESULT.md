# Result: how good can a phone scan of a home be?

> **Correction, 1 January 2027.** We had put the laser together wrongly: its stations were turned against each other. Measured again with the right laser, the new method has a tape error of 6.0 mm in half of all
> cases (as below) and **23.4 mm** in nine of ten (not 27.0), and it finds **79.7 %** (not 75.5). Apple's mesh: 19.8 mm, 50.2 mm and 68.8 %. The verdict stays: one mark of three. Bonk Scan wasn't measured
> again, so don't rely on that comparison. Everything below is as it was published. [What happened](RESULT-2.md#we-had-put-the-laser-together-wrongly)

31 December 2026. The forecast is [`PREDICTION.md`](PREDICTION.md). Three rooms stayed closed until the method was finished and committed (`3c744a3`), and were then scored once.
All numbers are measured, on public recordings, not in our rooms: a tablet's scan against a laser's.

**The new method is about twice as exact as Bonk Scan was. It passes one of its three marks.** Wall-to-wall distances are off by less than 6 mm in half of all cases. But one in ten is
off by more than 27 mm, and a quarter of what the camera looked at is missing or more than 2 cm off.

| Three closed rooms together | Mark | **New** | Bonk Scan before | Apple's own mesh |
|---|---|---|---|---|
| Tape error, half are below | 10 mm | **6.0 mm, passes** | 13.0 mm | 20.1 mm |
| Tape error, nine of ten are below | 20 mm | **27.0 mm, fails** | 39.6 mm | 51.9 mm |
| Found | 90 % | **75.5 %, fails** | 78.8 % | 63.9 % |
| Surface error, half are below | | **5.7 mm** | 11.6 mm | 14.7 mm |
| Surface within 2 cm | | **82.6 %** | 69.7 % | 61.2 % |

*Tape error*: how wrong is the distance between two flat pieces, such as two walls, or floor and worktop?

## Room by room

| Room | Tape error, half | Nine of ten | Below 20 mm | Found | Drift taken out |
|---|---|---|---|---|---|
| 42446038 | 3.8 mm | 10.3 mm | 97 % | 86 % | up to 8 cm |
| 42897528 | 6.6 mm | 21.2 mm | 89 % | 82 % | up to 2 cm |
| 47429971 | 10.5 mm | **44.1 mm** | 69 % | 58 % | up to **15 cm** |

**One room makes the tape failure.** It is the largest, and there the phone lost its way by 15 cm. Taking that out didn't work fully: parts of the room still disagree. Bonk Scan and Apple's mesh are worse
there too (71 and 74 mm). The other two rooms together would pass both tape marks (4.9 and 15.9 mm), but that isn't the test that we set.

**Found fails in every room.** Within 5 cm the scan has 95, 93 and 75 % of what the camera looked at. So much of it isn't missing but a few centimetres off, or thin, or seen too flat to be trusted.

## Against the forecast

| | Apple | Bonk before | New |
|---|---|---|---|
| Surface error, half | 14.7, said 7 to 16 | 11.6, said 7 to 16 | 5.7, said 5 to 11 |
| Within 2 cm | 61 %, said 60 to 88 | 70 %, said 58 to 88 | 83 %, said 77 to 94 |
| Tape, half | **20.1, said 6 to 18** | 13.0, said 6 to 18 | 6.0, said 4 to 12 |
| Tape, nine of ten | **51.9, said 20 to 50** | 39.6, said 20 to 50 | 27.0, said 12 to 32 |
| Found | **64 %, said 75 to 95** | 79 %, said 70 to 95 | **75.5 %, said 82 to 97** |

11 of 15 values fell inside my ranges. They should have held 13 or 14, so I was too sure of myself. All four misses are on the side of "worse than I thought".

**And I was wrong about the cause.** I expected the depth sensor to be the main problem, and no software to help. The main problem was that the phone loses its way. Software takes most of that out.

## What helped

| Step | Effect |
|---|---|
| Move all pieces of the recording until they agree | Gap between surfaces seen twice: from 11 to 4 mm |
| Correct the depth sensor, which reads 8 mm too near | With Bonk Scan, rooms came out 6 to 23 mm too small. Now the middle error of facing walls is 1 to 3 mm |
| Weigh near and square-on readings more, drop doubtful surface | Less noise, but also less found: Bonk finds 3 points more |

What didn't help: finer cubes, readings from farther away, letting the scale of the depth sensor adjust too (tape error rose to 35 mm and more), and trusting photo details more.

## How it looks

![The old shape, the new shape, the painted copy, and a real photo that was kept out of it](example.jpg)

*A public room from [ARKitScenes](https://github.com/apple/ARKitScenes) (Apple Inc.), one of the open ones. The old shape is drawn from the points that Bonk Scan exports.*

Thin things stay hard. The sensor has only 256 x 192 dots, so a table leg gets ragged. Black, shiny and transparent things have holes, and so do the undersides of tables.

**More photos would help.** The app takes one a second. I thinned a public recording to what the app would have kept: a third of the depth frames, and 25 photos instead of 139. The sizes stayed
nearly as good (tape error 8.3 mm instead of 7.5, half are below). But the picture got softer: it has 77 % of the fine detail of a real photo, with all photos 101 %. So the next version of the app should take about
three a second.

## What this means for the robot

- **Good enough to design a body:** door widths, worktop heights and free floor, if every room is a recording of its own.
- **Not good enough to grasp by.** In our [planner test](../research/scanned_home/RESULT.md) 5 mm of error cost nothing and 20 mm cost a lot. So the robot has to look again
  with its own camera before it touches anything.
- **Every important size gets checked with a tape.**

## What changed after the forecast

All of it before the closed rooms were opened:

- The forecast names one room for building the method. I used three, because the settings that were best for one room weren't best for another.
- A place no longer counts as "looked at" if the phone itself saw something at least 30 cm in front of it, or if it is farther than 3.5 m. The laser has blind spots, and without this rule things counted
  as missing that were hidden.
- Surface error is judged only where the laser has a surface within 2.5 cm to the side. About a quarter of each scan isn't judged, because the laser never saw it.
- "Together" gives every room the same weight.

**Not tested:** an iPhone. The recordings come from an iPad Pro of 2020. A newer phone's sensor may read too near by another amount, which is why the
[guide](README.md#make-a-scan) asks for one distance by tape. All numbers per room are in [`results.json`](results.json).
