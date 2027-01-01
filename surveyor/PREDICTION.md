# Forecast

Written on 1 January 2027, before either test was run. Not to be edited afterwards.

**Known when this was written.** One paper found [5.8 mm](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2025.1517379/pdf) between photo models of
fronts and a laser scanner, where the model hadn't bent. The public photos below were downloaded but not opened.

## The idea under test

A camera measures directions better than any cheap turning head: one pixel of a 24-megapixel camera with a 17 mm lens is 0.013°, and a detail can be found to about half a
pixel. It can't measure size. A laser meter can, to 1.5 mm. So solve both together, and let the head turn as badly as it likes.

## Test 1, simulated: the instrument in front of the assumed house

[`simulate.py`](simulate.py): 5 places with the tripod, photos on the walk between them, 12 laser shots at each place. Faults that the solver doesn't know about are included: a
lens error that the model can't describe, a laser that reads a little long or short, a laser that doesn't point quite where we think.

| 95 % of errors are below | Guess | 90 % range |
|---|---|---|
| Distances up to 3 m, from 12 m | 3 mm | 2 to 5 |
| Distances of 10 to 30 m, from 12 m | 6 mm | 4 to 10 |
| Lean over 20 m, from 12 m | 6 mm | 4 to 10 |
| Distances of 10 to 30 m, from 40 m | 15 mm | 8 to 30 |
| **Simplest rival:** the same photos and one distance by tape. 10 to 30 m, from 12 m | 15 mm | 8 to 30 |

## Test 2, measured by others: a real front

The ["facade" set of ETH3D](https://www.eth3d.net/datasets): photos from a 24-megapixel camera, and the same building from a laser scanner. We use the photos only, and ignore the
camera positions and lens data that come with them. Five made-up laser shots, taken from the scan with 1.5 mm of noise and a common fault of 1 mm, give the size. Then we lay
our model on the scan, turned and moved but **not resized**.

| | Guess | 90 % range |
|---|---|---|
| Half of our points are closer to the scanned surface than | 4 mm | 2 to 8 |
| Nine of ten | 15 mm | 8 to 30 |
| Distances up to 3 m, 95 % are off by less than | 12 mm | 6 to 25 |
| Distances of 10 to 30 m, 95 % | 20 mm | 10 to 40 |
| Error in size | 0.03 % | below 0.1 % |

It isn't our instrument: another camera, further away, no walk planned by us. **So it can't pass marks 1 to 4.** It can break the idea, if the model bends or the size is wrong.

## What would stop the design

- Test 2 is worse than 40 mm at 10 to 30 m, with no fault of ours that explains it.
- Test 1 is no better than its simplest rival. Then the laser is a toy, and a tape will do.
