# Second result: sharper depth, more photo details, and a mistake in our ruler

1 January 2027. The forecast is [`PREDICTION-2.md`](PREDICTION-2.md). Five rooms stayed closed until the method was finished and committed (`b2d3a48`), and it then ran once on each. All
numbers are measured, on public recordings of a tablet against a laser.

**The new method is a little better than the first one, and it still passes one of three marks.** Distances between walls and surfaces are off by less than 7.2 mm in half of all cases.
One in ten is off by 25 mm or more.

| Five closed rooms together | Mark | First method | **New** | Apple's own mesh |
|---|---|---|---|---|
| Tape error, half are below | 10 mm | 8.4 mm | **7.2 mm, passes** | 20.1 mm |
| Tape error, nine of ten are below | 20 mm | 26.6 mm | **24.9 mm, fails** | 50.8 mm |
| Found | 90 % | 82.7 % | **85.3 %, fails** | 63.5 % |
| Surface error, half are below | | 6.7 mm | **6.1 mm** | 15.5 mm |
| Surface within 2 cm | | 82.3 % | **82.6 %** | 59.4 % |

## We had put the laser together wrongly

**What happened.** The laser stood in up to four places per visit. Apple stores all of them in one common frame already, with a small file beside each that says where the scanner stood. We
applied that file again, so the stations were turned against each other. This was so in **both** of our tests, also in the numbers that we published on 31 December.

**How we noticed.** In the fifth room every method scored terribly, Apple's mesh too. A picture of the laser points showed the same wall three times.

**How we know which way is right.** It doesn't depend on any scan of ours. In the fifth room, two stations share 58 to 81 % of their points to within 3 cm as
stored, and only 3 to 13 % with the file applied again. In all nine rooms, 59 to 100 % of a station's points lie on another one as stored. [`laser.py`](laser.py) now checks that and stops if the stations don't lie on each other.

**What it changes.** In the five rooms the surfaces are the same files as before. Only the ruler was replaced, after we had seen the wrong results. For the first test we made the surfaces again, with the code
of that time (`3c744a3`). One of its rooms had only one laser station, and there the numbers came out as before. The marks and the forecast stay as they were.

| | New method, wrong ruler | New method, right ruler | First test, as published | First test, right ruler |
|---|---|---|---|---|
| Tape error, half | 7.6 mm | 7.2 mm | 6.0 mm | 6.0 mm |
| Tape error, nine of ten | 29.7 mm | 24.9 mm | 27.0 mm | 23.4 mm |
| Found | 68.3 % | 85.3 % | 75.5 % | 79.7 % |
| Surface within 2 cm | 77.2 % | 82.6 % | 82.6 % | 83.3 % |

No verdict changes: one mark of three, both times. Settings such as the 8 mm of the depth sensor were chosen with the wrong ruler. We didn't choose them again.

## Room by room

| Room | Tape error, half | Nine of ten | Found | First method: half, nine of ten, found |
|---|---|---|---|---|
| 42445441 | 4.8 mm | 11.9 mm | 90 % | 7.3 mm, 17.7 mm, 86 % |
| 47332901 | 7.2 mm | 16.3 mm | 85 % | 7.5 mm, 17.9 mm, 83 % |
| 47895350 | 8.9 mm | 27.6 mm | 80 % | 11.4 mm, 38.2 mm, 76 % |
| 42446529 | 8.4 mm | 30.4 mm | 86 % | 8.6 mm, 31.9 mm, 84 % |
| 42897559 | 8.6 mm | 38.2 mm | 86 % | 8.0 mm, 38.4 mm, 83 % |

Two rooms pass both tape marks. Within 5 cm the scans have 93 to 97 % of everything that the camera looked at. So what fails isn't missing. It is a few centimetres off.

## Against the forecast

| | First method | New |
|---|---|---|
| Surface error, half | 6.7, said 4.5 to 8 | 6.1, said 4.2 to 7.5 |
| Within 2 cm | 82 %, said 72 to 89 | 83 %, said 76 to 91 |
| Tape, half | 8.4, said 5 to 12 | 7.2, said 4.5 to 10 |
| Tape, nine of ten | 26.6, said 18 to 55 | 24.9, said 15 to 45 |
| Found | 83 %, said 62 to 87 | 85 %, said 68 to 90 |

All ten values fell inside my ranges, where nine would have been enough, so the ranges were a bit wide. With the wrong ruler, the values of the new method were inside too, two of them only just. New beat old in all three numbers that I had named.
The gain is small: 1 to 3 points or millimetres. For the same work, scanning calmly brings more.

## Made after this result: pictures vote

In a real scan with an iPhone, the phone looked at bare wall three times and lost its place by up to 13 cm within seconds. That built pieces of a second wall. [`poses.py`](poses.py) can't bend such a quick
slip back. So now every picture is held against all others that saw the same places at another time, and the ones that most others contradict by more than 1.5 cm are left out. [`fit.py`](fit.py)

On the five rooms, which are no longer closed: tape error in nine of ten **22.3 mm** instead of 24.9, surface within 2 cm 84.1 % instead of 82.6, half the same, found 83.8 % instead of 85.3. It leaves out 7 to 32 % of the
pictures there, and 5.5 % in the calmer iPhone scan. The limit of 1.5 cm was chosen before we looked at a laser. A milder one of 2.5 cm, tried in three rooms, was a little better in two and clearly worse in one.

**So it costs a little of what is found, and helps the sizes.** That has to be shown again on rooms that are still closed.

## Made after this result: people and pets are cut out

People who are in the room during a scan used to end up half melted in the copy. Now [`people.py`](people.py) finds them in every photo and takes them out before anything is built.

These five rooms show nobody, so here the step must change nothing. But it can take a bedspread or a face on a poster for a person. The forecast stands in [the commit before the run](https://github.com/amiriteorg/demiurge/commit/c9aa15dc8011248b75180d23ed74539090d670e5).
Five rooms together, complete runs of the finished program:

| | With voting only | And people cut out | Change, forecast |
|---|---|---|---|
| Tape error, half | 7.2 mm | 7.1 mm | 0.1, said at most 0.3 |
| Tape error, nine of ten | 22.3 mm | 23.0 mm | 0.7, said at most 1.5 |
| Found | 83.8 % | 84.1 % | 0.3 points, said at most 0.5 |

**So it does no harm on the whole.** In one room, 42446529, the nine-of-ten error rose from 24 to 30 mm, in the others it changed by less than 1 mm. That may come from the step or from the fresh run, because the copies with voting only had kept
the camera's places of an earlier run. We didn't separate the two.

How well it finds real people, we only know from a made-up room and from looking at one private scan: most were gone, a few shreds of clothing stayed, and where somebody sat, the chair has gaps.

## What we don't know

- The two models may have learned from other rooms of the same collection. Our rooms come from its validation part, so not from these, as far as its makers say.
- The comparison with Bonk Scan in [`RESULT.md`](RESULT.md) was made with the wrong ruler and wasn't repeated.
- The depth sensor's own error came out between 7 and 14 mm in these rooms, and the laser agrees with the 14. So it may differ from tablet to tablet. One distance by tape settles it for yours: [guide](README.md#make-a-scan).
- The cap of 400 photos per recording came after the forecast, and before any room was scored. One room was started twice, because a time limit had stopped the first run.

All numbers: [`results-2.json`](results-2.json).
