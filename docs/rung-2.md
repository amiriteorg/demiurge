# Rung 2: what to measure on one joint

**Draft, with the approved changes worked in.** This page comes before the drawing, because it decides the motor. Nothing here has
been measured or bought.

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

**Then a second kind of joint.** A 345:1 servo says little about the joints a stronger robot needs. So the same rig later takes a
RobStride EL05 with 9:1 gears ([$80](https://www.seeedstudio.com/Robostride-05-Edulite-Actuator-p-6667.html), rated 1.8 N·m). An
[independent test](https://github.com/orribbie/ActuBench) of one exists with its raw data, up to 0.44 N·m, so we can check our rig
against it. A 36:1 unit such as the [AK45-36, $185.90](https://www.cubemars.com/product/ak45-36-v3-0-kv80-robotic-actuator.html), comes
when a stronger arm is in sight.

## The rehearsal, with the arm that exists

The wrist-roll joint of the SO-101 can swing a weight before any rig is bought: forearm clamped level, a printed 25 cm bar bolted to
the gripper, at most 0.5 N·m. It shows whether our logging, fitting and scoring work. It can't pass this rung, because the arm's
printed parts bend and its torque readings aren't calibrated. Burning out that servo costs the arm, so a spare is there first.

## What, how far, how well

| Quantity | Range | Wanted accuracy | How |
|---|---|---|---|
| Load on the joint | 0 to 1 N·m held, at most 0.5 N·m from the weight when swinging | 1 % | Weights on a kitchen scale (1 g) at a measured distance (0.5 mm), and the link's own weight. 0.2 kg at 25 cm gives 0.5 N·m |
| Angle over time | ±90° | 0.2° | The servo's own sensor, checked at five angles against a printed protractor |
| Supply voltage and power | 9 to 12.6 V, 0 to 3 A | 2 % | A separate meter in the supply line |
| Motor torque | 0 to 1 N·m | 5 % | The servo's own current and duty readings, calibrated against known weights. See below |
| Play in the gears | 0 to 1° | 0.1° | A dial gauge at 25 cm, where 0.1° is 0.44 mm; the servo's sensor is too coarse. Push lightly both ways with the motor holding, and check that it doesn't push back |
| Delay from command to motion | 0 to 50 ms | 2 ms | A phone film at 240 frames a second that shows a lamp and the link, over 20 repeats. The USB adapter can hold data back 16 ms, so its time stamps don't count |
| Friction, at rest and moving | | 10 % | Lift and lower the same weight slowly, and compare the calibrated torque |
| Temperature | 20 to 60 °C | 2 °C | The servo's own sensor; stop above that |

Two servos of the same kind, because one says nothing about how much they differ.

**The meter doesn't show the motor's current.** The servo switches its motor on and off quickly, so while it holds a weight
the supply gives much less current than the motor carries. The servo reports a current of its own, in steps of 6.5 mA, but
we found no clear statement of which of the two it is. So the first experiment is to hold five known weights and see what
that reading follows. If it follows nothing useful, a sensor has to go into the motor's lead, which means opening a servo.

## The runs

0. **Commit the published model first.** [BAM](https://github.com/Rhoban/bam) gives fitted numbers for this servo. Its prediction is the
   one to beat.
1. Hold five known weights, to calibrate the servo's readings. Come to each from above and from below: the gap between the two is
   friction. Below about 0.2 N·m the gears may hold the weight alone.
2. Fit with two weights: slow lifts, steps, and swings at three speeds.
3. Commit the prediction for a third weight, heavier than both, and 20 new motions. Commit another for a weight **between** the two.
   With both we can tell a bad model from one that was stretched too far.
4. Measure those 20. The gate is in [the plan](../PLAN.md#the-ladder). Free drops, if there are any, are scored apart.
5. **Repeat hot**, after an hour of work. In one published fit a warm joint was off by 2.6° where the cold one was off by 0.6°.
6. **With a spring or counterweight** that takes half the load, hold the same weight again. A quarter of the heat should remain. The
   spring can be taken off.
7. **The late joint.** The joint follows a moving target while its information is held back on purpose, by up to half a second. If
   simply moving slower does as well, we drop prediction there. If our model can't look 250 ms ahead, this rung has failed.

Beside every range stand the average, a formula and the nearest earlier motion.

## The shoulder test

This comes after rung 2 has passed and before anyone buys a body. It asks one question: **can a bought shoulder motor hold 3 kg at 60 cm
for a working day?**

By our sums that takes 30 N·m with the arm's own weight, and the motor is rated for 11. With a spring that carries the arm and half
the load, 9 are left. The sums are in [`body_sizing.py`](../research/body_sizing.py).

1. A RobStride RS06 ([$210](https://www.seeedstudio.com/Robostride-06-Actuator-p-6668.html)) turns a 60 cm bar. A fixed weight on it stands for the
   arm's own 12 N·m, and up to 3 kg hang at the end.
2. Commit a forecast of the motor's temperature over an hour, for no spring, a spring and half the load.
3. Hold, then lift and lower every 20 seconds, for an hour each. **It passes if the motor stays below 80 °C with the spring** (*proposed*).
4. If it fails, the same bar goes on an RS04 ($255), which is made for 28.5 N·m without a time limit.
5. Cut the power with the bar full and with it empty. A spring that throws an empty arm upwards isn't safe in a home.

This is ten times the torque of rung 2. The bar gets a cage and two hard stops, and nobody stands in its plane.

## Safety

- Hard end stops, a current limit, a switch that cuts the power, and a guard round the swinging weight.
- **A watchdog:** no command for a tenth of a second (*proposed*), and the joint stops and holds.
- **A fault stays a fault** until a person clears it.
- **A resting place for the weight**, because it drops when the power goes.
- Limits on torque, position and temperature are set in the servo itself, so that they survive a crash of our program.

The owner approves what is bought, builds it, and is there when it runs.

## What comes out

- Raw logs: time, command, angle, speed, the servo's current and duty, supply voltage and current, temperature.
- One table of fitted values with their uncertainty: friction at rest and moving, damping, inertia, play, torque per amp,
  delay.

## Cost

Bonkbuild guesses $50 to $110 for the whole rig with one servo. Only the servo, its USB board ($5.00) and the meter ($6.90)
have real prices. The second servo adds $19.90. What the owner already has comes off. A dial gauge isn't in the guess. The second kind of joint adds $80, plus a power supply and an adapter that we haven't
priced.
