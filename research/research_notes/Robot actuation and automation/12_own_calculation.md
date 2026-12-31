# 12. Own calculation: what a gear ratio really trades

Written 31 December 2026. **Everything here is computed**, none of it measured. Program: `research/joint_sizing.py`; data: `research/data/cubemars_actuators.csv` (25 geared motors, one maker's figures, read 23 December 2026).

## The identity

Hold a torque T with a motor of constant Km and rotor inertia J behind a ratio N. The heat is P = (T/(N·Km))². The rotor as felt from outside is I = N²·J. Multiply them:

**P · I = (J/Km²) · T²**

The ratio N cancels. So gearing down turns heat into felt weight, and gearing up turns felt weight into heat, and no ratio makes the product smaller. Only two things do:

- a motor with lower J/Km² (its mechanical time constant), or
- **less torque to hold**, and that counts squared. Halving T cuts the product to a quarter.

## What it does not contain

Gear friction, shock strength, play, number of parts, mass, and top speed. The real case for a low ratio rests on these, not on inertia alone. It also ignores the gear's own inertia: for the AK10-9 an independent test found 0.0132 kg·m² at the output where the rotor alone gives 0.0081; for the AK80-9 0.0092 against 0.0091 (notes 02, section 2).

## Results

```
One maker's geared motors, holding 10 N·m still (cold copper, ideal gear). COMPUTED from maker's figures.

actuator         ratio     kg   heat W  felt inertia  heat x felt  J/Km2 ms
AK60-6 V1.1          6   0.37   120.61        0.0009        0.106      1.06
AK60-6 V3.0          6   0.38   116.01        0.0009        0.102      1.02
AK80-6               6   0.48    51.79        0.0022        0.113      1.13
AKA60-6              6   0.46   116.01        0.0012        0.139      1.39
AKE40-6              6   0.14   409.61        0.0007        0.278      2.78
AK80-8               8   0.57    26.53        0.0079        0.209      2.09
AKE50-8              8   0.19   164.22        0.0010        0.162      1.62
AKE60-8              8   0.26    63.28        0.0041        0.262      2.62
AKE80-8              8   0.57    13.42        0.0094        0.126      1.26
AKE90-8              8   1.40     3.44        0.0216        0.074      0.74
AK10-9 V2.0          9   0.96     9.50        0.0081        0.077      0.77
AK10-9 V3.0          9   0.94    12.09        0.0081        0.098      0.98
AK70-9 V3.0          9   0.54    23.15        0.0070        0.162      1.62
AK80-9 V3.0          9   0.49    21.66        0.0091        0.196      1.96
AK40-10             10   0.18   309.97        0.0010        0.302      3.02
AK40-10 V3.0        10   0.19   309.97        0.0010        0.302      3.02
AK45-10             10   0.26   135.72        0.0016        0.214      2.14
AK45-10 V3.0        10   0.26   135.72        0.0016        0.214      2.14
AK70-10             10   0.62    29.83        0.0075        0.225      2.25
AKH70-16 V1.0       16   0.88     4.03        0.0300        0.121      1.21
AK45-36             36   0.34     9.75        0.0236        0.230      2.30
AK45-36 V3.0        36   0.35     9.75        0.0236        0.230      2.30
AK60-39 V3.0        39   0.75     2.77        0.0464        0.128      1.28
AKH70-48 V1.0       48   1.40     0.45        0.2696        0.121      1.21
AK80-64             64   0.85     0.38        0.2312        0.087      0.87

up to 10:1: 19 units, J/Km2 median 1.62 ms, range 0.74 to 3.02; back-drive torque, share of rated: 11 designs, median 5.7 %, range 2.8 to 9.4 %
16:1 to 64:1: 6 units, J/Km2 median 1.25 ms, range 0.87 to 2.30; back-drive torque, share of rated: 5 designs, median 5.8 %, range 3.0 to 10.0 %

Lightest joint that holds its load on at most 20 W of hot copper, less if the motor is too small to shed that. J/Km2 = 1 ms (ESTIMATE).

shoulder, 2 kg at 0.6 m: hold 20.6 N·m, peak 40.0 N·m, 3.0 rad/s
   planetary, 1 stage     10:1  motor  0.86 + gear 1.03 = 1.89 kg   heat  19.7 W   felt 0.030 kg·m2   friction 1.17 N·m
   planetary, 2 stages    50:1  motor  0.17 + gear 0.69 = 0.86 kg   heat  15.5 W   felt 0.038 kg·m2   friction 1.19 N·m
   strain wave           160:1  motor  0.07 + gear 0.41 = 0.48 kg   heat   8.4 W   felt 0.071 kg·m2   friction 1.34 N·m
the same with a spring for the arm and half the load: hold 5.9 N·m, peak 25.3 N·m, 3.0 rad/s
   planetary, 1 stage     10:1  motor  0.23 + gear 0.34 = 0.57 kg   heat  18.6 W   felt 0.003 kg·m2   friction 0.39 N·m
   planetary, 2 stages    50:1  motor  0.06 + gear 0.23 = 0.29 kg   heat   8.0 W   felt 0.006 kg·m2   friction 0.40 N·m
   strain wave           160:1  motor  0.03 + gear 0.14 = 0.16 kg   heat   4.3 W   felt 0.011 kg·m2   friction 0.44 N·m
knee of a 35 kg walker (hold = 1/2.5 of peak, ESTIMATE): hold 20.8 N·m, peak 52.0 N·m, 9.6 rad/s
   planetary, 1 stage     10:1  motor  0.87 + gear 1.04 = 1.91 kg   heat  20.0 W   felt 0.030 kg·m2   friction 1.19 N·m
   planetary, 2 stages    50:1  motor  0.17 + gear 0.69 = 0.87 kg   heat  15.6 W   felt 0.039 kg·m2   friction 1.21 N·m
   strain wave            52:1  motor  0.17 + gear 0.42 = 0.59 kg   heat  15.3 W   felt 0.040 kg·m2   friction 1.35 N·m
```

## Reading it

- **Across 25 units from 6:1 to 64:1, heat differs by about a factor of 1,000 and felt inertia by about 400, but their product only by about 4.** What is left over follows motor quality and size, not ratio. The median J/Km² is 1.6 ms up to 10:1 and 1.2 ms from 16:1 to 64:1, so low-ratio units don't use better motors. Only six units are in the second group.
- **For the same heat and the same felt inertia, the single-stage low-ratio joint is about twice as heavy** as a two-stage planetary (1.9 against 0.9 kg for the shoulder). It buys toughness, speed and fewer parts with motor mass.
- **A spring that carries the arm and half the load is the strongest lever found.** Holding torque falls from 20.6 to 5.9 N·m (3.5 times), so heat times felt inertia falls about 12 times, for any gear.
- **Friction doesn't clearly follow the ratio either.** By the maker's own figures the torque needed to turn the joint from outside is 2.8 to 9.4 % of rated torque up to 10:1 (median 5.7 %) and 3.0 to 10.0 % from 16:1 to 64:1 (median 5.8 %). A strain wave gear needs up to 11 to 15 %, typically half that (notes 03). For the shoulder that is 1.2 N·m against 1.3 typical and 2.7 at most, or 2 to 4.5 N hidden at 0.6 m unless a sensor sits behind the gear.
- The strain wave joint is lightest here, but only motor and gear are counted. Complete joints with housing, bearings and sensors are much closer.

## Correction

A first version of this note assumed 2 % friction for every planetary gear and the maximum of 13 % for strain wave, and concluded a six-fold difference. The maker's own figures don't support that. The author of the report noticed it.

## Weak points

- The friction figures are the maker's. Two were tested independently: the AK10-9 needed about 0.4 N·m from rest against 0.8 claimed, and the AK80-9 less than 0.5 against 0.51 claimed (notes 02). None above 10:1 was.

- Gear mass comes from one rated-torque-per-kilogram figure per type. The planetary figure is from industrial servo gearheads; gears built into robot actuators are lighter. A real AK80-64 (64:1, 48 N·m rated) weighs 0.85 kg complete, a real RS04 (9:1, 40 N·m rated) 1.42 kg.
- J/Km² = 1 ms, the 500 rad/s speed limit and the knee's holding torque are estimates. The heat a small motor can shed is scaled from two measured ones.
- Whether "Phase Resistance" means terminal or per-phase is unclear for the AKE40-6 and AKE50-8. Per-phase would make their heat up to twice as high.
