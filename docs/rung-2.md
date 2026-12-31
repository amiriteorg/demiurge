# Rung 2: what to measure on one joint

**Draft.** This page comes before the drawing, because it decides the motor. Nothing here has been measured or bought.

## The question

How well can we predict the motion of one real joint that carries a weight, including one it hasn't carried before?

## The motor

A Feetech STS3215 servo with 1:345 gears, **the 12 V version**. It costs $19.90 at
[DFRobot](https://www.dfrobot.com/product-2962.html), read on 31 December.

**The version matters.** The SO-101 arm has six STS3215, but its [parts list](https://github.com/TheRobotStudio/SO-ARM100)
uses the 7.4 V version unless you choose 12 V, and the two have different motors. The fitted numbers hold at rung 4 only if
that arm is the 12 V one. So we choose 12 V for both: it is stronger, and the USB board needs 9 to 12.6 V. If the owner
already has a 7.4 V arm, this rig uses 7.4 V servos instead.

The seller says, and we don't believe it until measured: 30 kg·cm (2.9 N·m) when stopped, 10 kg·cm (1.0 N·m) rated, 0.088°
steps in its position sensor, at most 0.5° of play in the gears, 1 Ω and 2.7 A when stopped. The last two don't fit
together: 12 V over 1 Ω is 12 A. The open project
[BAM](https://github.com/Rhoban/bam) has published fits of this very servo, and they give about 4 Ω. So the 1 Ω is probably
wrong, and we measure it.

A motor without gears would show force more cleanly. It costs about twice as much, is weak, and the SO-101 doesn't use one.

## What, how far, how well

| Quantity | Range | Wanted accuracy | How |
|---|---|---|---|
| Load on the joint | 0 to 1 N·m held, at most 0.5 N·m from the weight when swinging | 1 % | Weights on a kitchen scale (1 g) at a measured distance (0.5 mm), and the link's own weight. 0.2 kg at 25 cm gives 0.5 N·m |
| Angle over time | ±90° | 0.2° | The servo's own sensor, checked at five angles against a printed protractor |
| Supply voltage and power | 9 to 12.6 V, 0 to 3 A | 2 % | A separate meter in the supply line |
| Motor torque | 0 to 1 N·m | 5 % | The servo's own current and duty readings, calibrated against known weights. See below |
| Play in the gears | 0 to 1° | 0.1° | A dial gauge at 25 cm, where 0.1° is 0.44 mm; the servo's sensor is too coarse. Push lightly both ways with the motor holding, and check that it doesn't push back |
| Delay from command to motion | 0 to 50 ms | 2 ms | Time stamps on the bus |
| Friction, at rest and moving | | 10 % | Lift and lower the same weight slowly, and compare the calibrated torque |
| Temperature | 20 to 60 °C | 2 °C | The servo's own sensor; stop above that |

Two servos of the same kind, because one says nothing about how much they differ.

**The meter doesn't show the motor's current.** The servo switches its motor on and off quickly, so while it holds a weight
the supply gives much less current than the motor carries. The servo reports a current of its own, in steps of 6.5 mA, but
we found no clear statement of which of the two it is. So the first experiment is to hold five known weights and see what
that reading follows. If it follows nothing useful, a sensor has to go into the motor's lead, which means opening a servo.

## The runs

1. Hold five known weights, to calibrate the servo's readings.
2. Fit with two weights: slow lifts, steps, and swings at three speeds.
3. Commit the prediction for a third weight, heavier than both, and 20 new motions.
4. Measure those 20. The gate is in [the plan](../PLAN.md#the-ladder).

## Safety

Hard end stops, a current limit, a switch that cuts the power, and a guard round the swinging weight. The owner approves
what is bought, builds it, and is there when it runs.

## What comes out

- Raw logs: time, command, angle, speed, the servo's current and duty, supply voltage and current, temperature.
- One table of fitted values with their uncertainty: friction at rest and moving, damping, inertia, play, torque per amp,
  delay.

## Cost

Bonkbuild guesses $50 to $110 for the whole rig with one servo. Only the servo, its USB board ($5.00) and the meter ($6.90)
have real prices. The second servo adds $19.90. What the owner already has comes off. A dial gauge isn't in the guess.
