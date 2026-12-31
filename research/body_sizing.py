"""What a home robot's body needs to open doors, drive, and lift more than 2 kg. All computed, nothing measured.

    python3 research/body_sizing.py

Every assumption is a named number at the top, so it can be changed when a real one is known.
"""

import math

G = 9.81

LOAD = 3.0  # kg in one hand: "more than 2 kg", with margin
REACH = 0.60  # m from the shoulder to the hand while it carries
ARM = 4.9  # kg that the shoulder carries, from the published model of the reBot B601-RS
ARM_CENTRE = 0.313  # m, the same arm stretched out over 0.754 m

BODY = 45.0  # kg without the arms' load
EDGE = 0.22  # m from the middle to the line over which it tips: wheels at the corners of a 55 cm body
MARGIN = 1.5

MOTORS = {"RS06 (in that arm)": 11.0, "RS04 (bigger, no time limit)": 28.5}  # N·m
PULLS = [  # N at the handle, height in m
    ("Room door that closes itself, US limit", 22, 1.0),
    ("Fridge", 25.5, 1.1),
    ("Freezer", 28.9, 0.6),
    ("Oven", 47.1, 0.8),
    ("Dishwasher", 49.0, 0.8),
    ("What we design for", 60, 1.0),
]


def shoulder():
    centre = ARM_CENTRE * REACH / 0.754  # a bent arm carries its weight closer in
    arm, load = G * ARM * centre, G * LOAD * REACH
    print(f"Shoulder, {LOAD:.0f} kg at {REACH:.2f} m: the arm itself {arm:.1f} N·m, the load {load:.1f}, together {arm + load:.1f}")
    spring = arm + load / 2
    print(f"  with a spring of {spring:.1f} N·m, which carries the arm and half the load: {load / 2:.1f} full, {-load / 2:.1f} empty")
    for name, limit in MOTORS.items():
        without, sprung = (arm + load) / limit, load / 2 / limit
        most = (limit + spring - arm) / (G * REACH)
        print(f"  {name}, {limit:.1f} N·m: {without:.2f} of its limit without the spring, {sprung:.2f} with it. With it, up to {most:.1f} kg")
    print(f"  heat goes with torque squared, so the spring leaves {(load / 2 / (arm + load)) ** 2:.0%} of it")
    close = G * (ARM * 0.18 + 5.0 * 0.30)
    print(f"Basket of 10 kg in two hands, 0.30 m out: {close:.1f} N·m on each shoulder without a spring")


def doors():
    print(f"\nPulling a door. Tipping edge {EDGE} m from the middle, two arms reaching out over it")
    arms = 2 * ARM * G * max(ARM_CENTRE - EDGE, 0)
    for name, pull, height in PULLS:
        least = (pull * height + arms) / (G * EDGE)
        grip = pull / (BODY * G)
        print(f"  {name:40} {pull:5.1f} N at {height:.1f} m: at least {least:4.1f} kg, {least * MARGIN:4.1f} with margin. Needs floor grip {grip:.2f}")
    print("  If the shoulder is 0.30 m above the handle, 60 N adds " f"{60 * 0.30:.0f} N·m to it. Level with the handle it adds none")


def carrying():
    tip = G * (2 * LOAD * (REACH - EDGE) + 2 * ARM * (ARM_CENTRE - EDGE))
    brake = 1.0 * (BODY * 0.40 + 2 * LOAD * 1.1)
    print(f"\nCarrying {2 * LOAD:.0f} kg in two hands {REACH:.2f} m out: at least {tip / (G * EDGE):.1f} kg, or {(tip + brake) / (G * EDGE):.1f} when it brakes at 1 m/s²")


def step(mass, radius, height=0.013):
    """Torque per wheel to climb a square step from rest. Front wheels on the step, back wheels pushing, all four driven."""
    weight = mass * G / 4
    lever = math.sqrt(radius**2 - (radius - height) ** 2)
    return weight * lever / (1 + (radius - height) / radius)


def driving():
    total = BODY + 2 * ARM + 2 * LOAD
    print(f"\nThreshold, 13 mm and square, {total:.0f} kg with arms and load, four driven wheels")
    for radius in (0.050, 0.076, 0.100):
        torque = step(total, radius)
        print(f"  wheel of {2000 * radius:3.0f} mm: {torque:.1f} N·m each, needs grip {torque / radius / (total * G / 4):.2f}")
    slope = math.atan(13 / 100)
    print(f"  over a printed ramp 100 mm long: {total * G * math.sin(slope) / 4 * 0.076:.1f} N·m each with 152 mm wheels")
    lifted = 2 * ARM + 2 * LOAD + 5.0
    print(f"Lift: {lifted:.0f} kg (arms, load, 5 kg of carriage) at 0.1 m/s takes {lifted * G * 0.1:.0f} W and {lifted * G:.0f} N")


if __name__ == "__main__":
    shoulder()
    doors()
    carrying()
    driving()
