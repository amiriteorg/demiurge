# Forecast: how good can a phone scan of a home be?

Written 2026-12-31, before any scan was compared with a laser. Never edited afterwards. Results go into `RESULT.md`.

**The question.** A robot body will be designed for a scanned home, and later its moves will be planned in it. Our planner test says that 5 mm of error costs nothing and 20 mm costs a lot. How far off is a phone scan, and how much better can we make it from the same recording?

**The data.** Apple's public ARKitScenes: rooms scanned with a tablet that has the same kind of depth sensor as an iPhone Pro, and with a laser scanner that is good to a millimetre or two. One room for building the method (42445021, an office). Three rooms, two of them with a kitchen, stay closed until the method is finished (42446038, 42897528, 47429971).

**Compared, on the same recordings:**
- *Apple*: the mesh that ARKit makes by itself. Simple scan apps give this.
- *Bonk now*: Bonk Scan's own fusion, commit `526bcfd`.
- *New*: the method in this folder.

**Measured:**
- *Surface error*: distance from the scan's surface to the laser's surface, after laying one rigidly over the other.
- *Tape error*: take two flat patches that face the same or opposite ways, at least 50 cm apart (wall to wall, floor to worktop). How wrong is their distance in the scan? This is what matters for a robot's design.
- *Found*: share of the laser's surface that the camera looked at and that the scan has within 2 cm.

**Pass marks (proposed), for the three closed rooms together:** tape error at most 10 mm in half of all cases and at most 20 mm in nine of ten. Found: at least 90 %.

| | Apple | Bonk now | New |
|---|---|---|---|
| Surface error, half are below | 11 mm (7 to 16) | 11 mm (7 to 16) | 7 mm (5 to 11) |
| Surface within 2 cm | 75 % (60 to 88) | 73 % (58 to 88) | 87 % (77 to 94) |
| Tape error, half are below | 11 mm (6 to 18) | 11 mm (6 to 18) | 7 mm (4 to 12) |
| Tape error, nine of ten are below | 32 mm (20 to 50) | 32 mm (20 to 50) | 20 mm (12 to 32) |
| Found | 88 % (75 to 95) | 85 % (70 to 95) | 91 % (82 to 97) |

The first number is my guess, the range is where I expect the result nine times out of ten. I expect most of what remains to come from the depth sensor itself, which measures some surfaces a few millimetres too near or too far, and not from the way the pictures are put together. If that is so, no software makes this scan good to 5 mm, and the last centimetre must come from the robot looking for itself.
