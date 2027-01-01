# Third forecast: no laser on the head

Written on 1 January 2027, after the second simulated round and before the third. Test 2, the real front, still hasn't given a result. Not to be edited afterwards.

## What the second round said

| 95 % of errors are below (**simulated**) | Forecast | Came out | Mark |
|---|---|---|---|
| Pole, up to 3 m, from 12 m | 1.5 to 4 mm | 2.0 mm | 5 mm, passes |
| Pole, 10 to 30 m, from 12 m | 4 to 9 mm | 7.3 mm | 10 mm, passes |
| Pole, lean over 20 m | 6 to 16 mm | **23.5 mm, outside** | 10 mm, **fails** |
| Pole, 10 to 30 m, from 40 m, best lens | 7 to 20 mm | 11.5 mm, with 40 m of walk | 15 mm, passes |
| Turning head, beam found by the solver, 10 to 30 m | 4 to 9 mm | 4.8 mm, lean 9.5 mm | passes |
| Rival: the pole's photos and one distance of 20 m by hand | 5 to 11 mm | 6.6 mm | |

- **The laser comes off.** The rival is as good as the pole, so the rule in the [second forecast](PREDICTION-2.md) says so. One distance of 20 m, measured by hand, gives the same size.
- **The pole hasn't beaten the turning head.** It was to be within 2 mm, and it is 2.5 mm worse. Lean is much worse.

Two causes. **Lean:** the pole sways by 0.05° while the level is read, and the half turns are too few to separate the level's own error. **Distance:** the lens error that 9 numbers
can't describe. Without it, 8.4 mm would be 3.9.

## What changes

1. **A light stand, not a pole.** Three wide legs, 2.8 m high, 250 kr. We assume 0.025° at each stop, half of the pole. *To be measured first.*
2. **A half turn at every third stop,** not only at the ends.
3. **A lens map.** The leftover error is the same in every photo, so it is measured once, from a few hundred photos, and taken out. We assume that it shrinks to half. Others have
   [done the same with more numbers in the lens model](https://arxiv.org/abs/1912.02908). *To be measured.*
4. **A ruler of 20 m made from two printed blocks and a hand-held laser meter.** Each block has a marker that the software knows. One block carries the meter, the other a plate to hit.

## Forecast, simulated

| 95 % of errors are below | Guess | 90 % range |
|---|---|---|
| Up to 3 m, from 12 m | 1.8 mm | 1.3 to 3 |
| 10 to 30 m, from 12 m | 5 mm | 3.5 to 7.5 |
| Lean over 20 m, from 12 m | 9 mm | 6 to 13 |
| 10 to 30 m, without the lens map | 7 mm | 5 to 10 |
| 10 to 30 m, from 40 m, 50 mm lens, 40 m of walk | 9 mm | 6 to 15 |

The rule for choosing stays: within 2 mm of the turning head, so at most 6.8 mm over 10 to 30 m and 11.5 mm of lean. Otherwise the turning head is the design.
