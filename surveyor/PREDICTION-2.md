# Second forecast: a pole instead of a turning head

Written on 1 January 2027, after the first simulated round and before the second. Test 2, the real front, hasn't given a result yet. Not to be edited afterwards.

## What the first round said

| 95 % of errors are below (**simulated**) | Forecast | Came out | Mark |
|---|---|---|---|
| Up to 3 m, from 12 m | 2 to 5 mm | 2.0 mm | 5 mm, passes |
| 10 to 30 m, from 12 m | 4 to 10 mm | 10.0 mm | 10 mm, on the line |
| Lean over 20 m | 4 to 10 mm | **14.0 mm, outside** | 10 mm, **fails** |
| 10 to 30 m, from 40 m, best lens | 8 to 30 mm | 16.7 mm | 15 mm, **fails** |
| Rival: same photos, one distance by tape | 8 to 30 mm | 10.8 mm | |

**The laser was hardly better than a tape.** I switched off one error after the other. Alone, each gives over 10 to 30 m:

| The beam moved against the camera by 0.3 mrad | Lens error that the solver can't describe | Noise in the photos | Noise, zero and scale of the laser |
|---|---|---|---|
| **9.0 mm** | 4.7 mm | 2.0 mm | below 1 mm each |

## What changes

1. **The solver finds the beam's direction itself,** as two more unknowns. Nobody has to calibrate it, and heat may bend the bracket.
2. **No tripod places and no turning head.** A pole with small feet is set down every 1.5 m. At each stop the camera nods through its tilts, with a photo and a laser shot at each. One motor,
   not two, and no bearing that has to be good.
3. **There low, back high.** One way with the camera at 1.8 m, back at 2.8 m.
4. **Two faces, like an old theodolite.** At the first and the last stop, the person turns the pole half round and the camera swings over the top, so it sees the front again upside down. That
   turns the sign of the level's error and of the beam's, so both can be told apart from a house that leans.

The pole sways, so its laser shots get twice the noise, and its level 0.05° at each stop, not 0.015°.

## Forecast, simulated

| 95 % of errors are below | Guess | 90 % range |
|---|---|---|
| Up to 3 m, from 12 m | 2 mm | 1.5 to 4 |
| 10 to 30 m, from 12 m | 6 mm | 4 to 9 |
| Lean over 20 m, from 12 m | 10 mm | 6 to 16 |
| 10 to 30 m, from 40 m, best lens | 12 mm | 7 to 20 |
| The turning head with the beam found by the solver, 10 to 30 m, from 12 m | 6 mm | 4 to 9 |
| Rival: same photos as the pole, and one distance of 20 m with a hand-held laser meter, good to 2 mm | 7 mm | 5 to 11 |

**The rule for choosing:** if the pole is as good as the turning head within 2 mm, the pole wins, because it is simpler. If the rival is as good as the pole within 2 mm, the laser
comes off the pole, and the person measures one distance by hand.
