<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/Horizontal-Reverse.svg">
  <img src="brand/Horizontal-Accent.svg" alt="Demiurge" width="320">
</picture>

# Demiurge

Robotics from first principles, from the digital to the physical.

A robot that works in simulation has proved nothing yet. Demiurge predicts what a real thing will do, does it, measures how
wrong the prediction was, and only then builds the next bigger thing: one slide, one joint, one touch, one arm, and on from
there.

The work it is for: household chores. Dishes, laundry, sorting and cleaning, in rooms built for people. In the end that takes a body on
wheels that opens doors, finds its way and lifts more than 2 kg. It won't climb stairs.

**Status: rung 0, the arithmetic, has passed.** Two physics engines, our own and MuJoCo, [agree with the exact
formulas](rungs/0-ruler/RESULT-3.md). It took three rounds. Nothing has been measured in the real world yet. That starts with
[rung 1](docs/rung-1.md), whose parts are ready to print.

- [PLAN.md](PLAN.md): what we do, in which order, and when a step has passed.
- [Cut the load, then choose gears](research/reports/Robot%20actuation%20and%20automation.md): which motors and gears, automation,
  materials, cost and manufacturing.
- [Rent the driver, build the touch](research/reports/Ways%20to%20tackle%20robotics.md): fifteen ways to make a robot capable, how
  well each is proven, and where robots really work.
- [Start with the cutlery, end on wheels](research/reports/Household%20robot.md): which chore comes first, what body it needs, and what
  to buy.
- [`robot/`](robot/): the body we would build, with the tests it passed and failed in simulation.
- [`scan/`](scan/): makes a measured copy of a home from a phone recording, checked against a laser.
- [`surveyor/`](surveyor/): a camera on a light stand that measures house fronts and draws them for CAD. On paper, tried on public photos.
- [`engine/`](engine/): our physics engine. [`rungs/`](rungs/): every prediction and what came out.

The sources of the reports are in the [notes](research/research_notes/).

What came before is in the [archive](archive/README.md): Bonk, Bonkbuild and Genos.
