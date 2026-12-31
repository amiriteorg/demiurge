# Rung 1: one slide, by hand

**Ready to print and measure. Nothing has been measured yet.** The pass mark is in [the plan](../PLAN.md#rung-1-in-detail).

## The question

If we have only seen a block slide from one height, can we say how far it slides from twice that height, and how sure we are?

## Print

| File | Size | Material |
|---|---|---|
| [`ramp.stl`](../rungs/1-slide/ramp.stl) | 236 × 195 × 70 mm | PLA, roughly 200 g (estimate) |
| [`block.stl`](../rungs/1-slide/block.stl) | 40 × 30 × 20 mm | PLA |

Print the ramp **lying on its side, as the file opens**, so that the layers run along the slide. 0.2 mm layers, three walls, 15 % infill,
no supports. It fits a 256 mm bed. We haven't sliced or printed it, so look at the preview first.

The files come from [`parts.py`](../rungs/1-slide/parts.py), where every size can be changed.

## Set up

1. Tape the ramp to a level table with 1.2 m free in front of it. Check the table with a phone's level.
2. Lay **one strip of plain paper**, about 6 cm wide and 1.4 m long, over the ramp and along the table, and tape both ends. Then the
   block feels the same surface all the way.
3. Tie 30 cm of sewing thread through the hole at the back of the block. The block's front edge has to stand at one of the marks on the
   ramp's side, 80 or 160 mm above the table. For each mark make a knot that catches behind the slot at the top.
4. To let go, lift the knot out of the slot. Don't touch the block.
5. Lay a tape measure beside the paper, with zero at the end of the ramp.

## Practise: ten slides from the 80 mm mark

After each slide note the distance from the end of the ramp to the block's front edge, to 1 mm, and whether the block turned. Keep
them in order, because paper wears. Send the ten numbers. **Don't try the 160 mm mark yet.**

## Then the test

1. From the ten numbers we work out the friction and the scatter, and commit a range for the 160 mm mark.
2. Twenty slides from there, ten a day on two days. The rung's first half passes if at least 16 land inside.

Beside the engine stand three rivals: the average, the nearest earlier trial, and the formula *height ÷ friction*.

**That formula should be clearly wrong here.** It knows only heights. In the bend the block is pressed harder against the paper, and that
costs distance. For friction 0.25 the formula says 44 cm from the 160 mm mark, and with the bend it's 30 cm (computed). So this ramp can
tell a model that knows the shape from one that doesn't.

Rough expectation before any slide, from friction between 0.2 and 0.35: 6 to 20 cm from the low mark, and 14 to 44 cm from the high one.

Films and photos stay on the owner's machines. Only the numbers come here.
