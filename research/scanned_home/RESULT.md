# Result: how wrong may a planner be about where a thing is?

31 December 2026. **Simulated only**, with [somebody else's robot and flat](https://github.com/york1to/mmpga) (commit a76ec81). The
[forecast](PREDICTION.md) was committed before the first run with errors.

**Short answer.** With the hand 10 mm off, the jaws still pick 88 % of the things at the first try. At 20 mm it is half. Trying again with another
grip repairs most of it. The suction cup is far more sensitive.

| | Jaws, 34 things | Forecast | Cloth, 45 | Forecast | Cup, 8 | Forecast |
|---|---|---|---|---|---|---|
| 5 mm off | **99 %** (92 to 100) | 75 to 97 | 96 % | 90 to 100 | 88 % | 60 to 100 |
| 10 mm off | **88 %** (78 to 94) | 45 to 82 | 92 % | 80 to 99 | 44 % | 35 to 90 |
| 20 mm off | **54 %** (43 to 66) | 12 to 50 | 90 % | 55 to 92 | 31 % | 10 to 65 |
| 30 mm off | **31 %** (21 to 43) | 3 to 30 | 81 % | 30 to 80 | 19 % | 0 to 45 |
| Pads at 0.5 | **94 %** (81 to 98) | 60 to 97 | | | | |
| Pads at 0.3 | **88 %** (73 to 95) | 10 to 65 | | | | |

Share picked at the first try and still held two seconds later, with 95 % ranges for the jaws. Two directions of error for each thing. With
retries the jaws reach 100, 97, 88 and 82 %.

## Was the forecast right?

**No, not for the jaws.** 8 of 14 results lie inside ranges that should have held about 13. The jaws did better than the range in five of
six cases. The cup and the cloth fitted, but the cup's ranges were very wide.

Two likely reasons, not tested: jaws that open to 16 cm close around a thing that isn't in the middle, and they press with at least 12 N,
which at friction 0.3 still carries 0.7 kg. Most things here weigh less.

## What it decides

The forecast said: if the jaws still manage 80 % at 10 mm, planning on a camera's positions is good enough to try at rung 4 as it is. They manage 88 %.
**So we try it.** A second look from close up stays in reserve, and trying again with another grip comes first.

## Checks

- **Half the time step**, first 40 things: the jaws' shares move by 0 to 3 points. Of all 360 tries, 8 end differently. Cloth and cup move by one or two
  tries, which in their small groups is up to 13 points.
- Without errors, 87 of 124 things are picked at the first try. Only those are counted here, so the shares start at 100 %.

## What this doesn't show

- Only the position was wrong. Shape, weight and the way a thing lies were exact.
- Cloth is rigid in this model and fixed to the hand once held, so its numbers say little about cloth.
- The robot is strong and its jaws open wide. Our arm's jaws are smaller, and the arm itself is off by millimetres.
- Nothing here was measured.

To repeat it: [`position_error.py`](position_error.py) makes [`plain.csv`](plain.csv), [`errors.csv`](errors.csv) and [`half.csv`](half.csv), and
[`table.py`](table.py) prints the shares. 27 minutes on 4 processors for the first two.
