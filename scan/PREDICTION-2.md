# Second forecast: sharper depth, more photo details

Written 2027-01-01, before any of the five new rooms was scored. Never edited afterwards. Results go into `RESULT-2.md`. The first forecast is [`PREDICTION.md`](PREDICTION.md);
what the words and pass marks mean is written there.

**What is new** since commit `8afa83e` (called *yesterday* below):
- A model that runs on this computer (Prompt Depth Anything) draws a finer depth picture for every photo. It is moved back onto the sensor's distances.
- A second one (Efficient LoFTR) finds the details that two photos share, also on plain walls. They pull on the drift across the line of sight, not along it.
- Moments when the phone moved fast count less.

**Rooms.** Developed on six: the three open ones and the three that were closed last time. The test is on five new ones: the first five of a blind draw (`random.Random(2027)`) from Apple's validation
set, among visits with a laser, photos and boxes that we had never used: 42897559, 47332901, 42446529, 42445441, 47895350. I know how many pictures each has, and nothing else.

**Pass marks** as before, for all closed rooms together: tape error at most 10 mm in half of all cases and at most 20 mm in nine of ten. Found at least 90 %.

| | Yesterday | New |
|---|---|---|
| Surface error, half are below | 6.0 mm (4.5 to 8) | 5.5 mm (4.2 to 7.5) |
| Surface within 2 cm | 81 % (72 to 89) | 84 % (76 to 91) |
| Tape error, half are below | 7.5 mm (5 to 12) | 6.5 mm (4.5 to 10) |
| Tape error, nine of ten are below | 31 mm (18 to 55) | 25 mm (15 to 45) |
| Found | 76 % (62 to 87) | 80 % (68 to 90) |

The ranges are where I expect the result nine times out of ten. Is new better than yesterday? For *found* I say 90 %, for the tape error of nine in ten 75 %, for the half 65 %. I expect to fail the
second and third mark again. In fast recordings the gain may be zero or less: in the open rooms the sharper depth helped most where the tablet was held calmly, which is what the new app asks for.
