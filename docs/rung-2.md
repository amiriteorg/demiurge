# Rung 2: what to measure on one joint

**Draft.** This page comes before the drawing, because it decides the motor. Nothing here has been measured or bought.

## The question

How well can we predict the motion of one real joint that carries a weight, including one it hasn't carried before?

## The motor

A Feetech STS3215-class servo, 12 V, with 1:345 gears. The SO-101 arm has six of them, so what we learn here holds at
rung 4. It costs $19.90 at [DFRobot](https://www.dfrobot.com/product-2962.html), as read around 23 December.

The makers say, and we don't believe it until measured: 30 kg·cm (2.9 N·m) when stopped, 0.222 s for 60° without load,
2.7 A when stopped, 0.088° steps in its position sensor, at most 0.5° of play in the gears.

A motor without gears would show force more cleanly. It costs about twice as much, is weak, and no small arm uses it.

## What, how far, how well

| Quantity | Range | Wanted accuracy | How |
|---|---|---|---|
| Load on the joint | 0 to 1 N·m | 1 % | Weights on a kitchen scale (1 g) at a measured distance (0.5 mm). 0.4 kg at 25 cm gives 1 N·m |
| Angle over time | ±90° | 0.2° | The servo's own sensor, checked at five angles against a printed protractor |
| Current and voltage | 0 to 3 A, 9 to 12.6 V | 2 % | A separate meter, so the servo doesn't mark its own work |
| Play in the gears | 0 to 1° | 0.1° | Push the link lightly both ways with the motor holding |
| Delay from command to motion | 0 to 50 ms | 2 ms | Time stamps on the bus |
| Friction, at rest and moving | | 10 % | Lift and lower the same weight slowly, and compare the current |
| Temperature | 20 to 60 °C | 2 °C | The servo's own sensor; stop above that |

Two servos of the same kind, because one says nothing about how much they differ.

## The runs

1. Fit with two weights: slow lifts, steps, and swings at three speeds.
2. Commit the prediction for a third weight and 20 new motions.
3. Measure those 20. The gate is in [the plan](../PLAN.md#the-ladder).

## Safety

Hard end stops, a current limit, a switch that cuts the power, and a guard round the swinging weight. The owner approves
what is bought, builds it, and is there when it runs.

## What comes out

- Raw logs: time, command, angle, speed, current, voltage, temperature.
- One table of fitted values with their uncertainty: friction at rest and moving, damping, inertia, play, torque per amp,
  delay.

## Cost

Bonkbuild guesses $50 to $110 for the whole rig with one servo. Only the servo, its USB board ($5.00) and the meter ($6.90)
have real prices. The second servo adds $19.90. What the owner already has comes off.
