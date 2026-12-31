"""Three kinds of arm and lift for a household robot, compared from first principles before one is chosen. All computed, nothing measured.

    python3 robot/concepts.py

(a) an arm like a person's: shoulder, elbow and wrist bend up and down, without and with springs
(b) a flat arm (SCARA): shoulder and elbow turn about upright axes, and each arm rides on its own lift
(c) an arm that slides out like a drawer (telescope, as on Hello Robot's Stretch), on its own lift

Metres, kilograms, newtons. Every guess is a named number at the top. Needs only the standard library.
"""

from math import acos, cos, pi, radians, sin, sqrt

G = 9.81
LOAD, REACH = 3.0, 0.60  # kg in one hand, m from the shoulder: requirement 5
USE = 0.90  # a motor is picked so that it stays below this share of its rating

# RobStride's own manuals (github.com/RobStride/Product_Information, 2026): N·m turning without a time limit, N·m standing still without
# a time limit, N·m for a second, kg. Prices in $: see bom.csv
MOTORS = {
    "EL05": (1.8, 1.1, 6, 0.242, 80),
    "RS00": (5, 3.6, 14, 0.310, 125),
    "RS02": (6, 6, 17, 0.405, 145),
    "RS06": (11, 8, 36, 0.621, 210),
    "RS03": (20, 13, 60, 0.880, 225),
    "RS04": (35, 28.5, 120, 1.420, 255),
}

UPPER, FORE = 0.40, 0.35  # m, shoulder to elbow and elbow to wrist, for (a) and (b)
GRIP = 0.195  # m from the wrist's bending axis to the middle of the grip
DROP = 0.09  # m from the underside of the forearm down to that axis, for (b)
HAND = 0.86, 0.085  # kg beyond that axis, and how far from it: turning motor, jaws, fingers (guess, from York's parts and ours)
TUBE = 0.9  # kg for a metre of link with its joints' ends (guess: two 3 mm aluminium plates with a printed core, plus bearings)
CARRIAGE = 1.1  # kg: plate, blocks and bracket on the lift, without motors (guess)
BASE_FRONT, SHOULDER_X = 0.26, 0.05  # m from the middle of the base
SLIDE = 0.14  # kg for a 10 cm piece of the telescope's tubes, rollers and belts (guess, from Stretch's 5 tubes)


def motor(need):
    """The smallest motor that may give this torque all day, standing still. If none may, the largest."""
    for name, (_, still, *_rest) in MOTORS.items():
        if need <= USE * still:
            return name
    return "RS04"


mass = lambda name: MOTORS[name][3]
price = lambda name: MOTORS[name][4]
share = lambda need, name: need / MOTORS[name][1]


def wrist(load=LOAD):
    return G * (load * GRIP + HAND[0] * HAND[1])


def person_arm(spring):
    """(a) Hand level, shoulder at the hand's height, bent at the elbow. Motors and links carry each other, so it is solved from the hand inwards."""
    w = REACH - GRIP
    at = UPPER * (UPPER**2 + w**2 - FORE**2) / (2 * UPPER * w)  # how far out the elbow is
    bend = motor(wrist())
    side = "RS02"  # turns the wrist sideways
    end = mass(bend) + mass(side) + HAND[0]
    fore = TUBE * FORE
    load_e = G * LOAD * (REACH - at)
    own_e = G * (end * (w - at) + HAND[0] * HAND[1] + fore * (w - at) / 2)
    need_e = load_e / 2 if spring else load_e + own_e
    elbow = motor(need_e)
    load_s = G * LOAD * REACH
    own_s = own_e + G * ((end + fore + mass(elbow)) * at + TUBE * UPPER * at / 2)
    need_s = load_s / 2 if spring else load_s + own_s
    shoulder = motor(need_s)
    springs = 0.5 if spring else 0.0
    moving = end + fore + mass(elbow) + TUBE * UPPER + mass(shoulder) + springs
    names = ["RS06", shoulder, elbow, bend, side, "EL05"]
    return dict(
        need=[("shoulder", need_s, shoulder), ("elbow", need_e, elbow), ("wrist", wrist(), bend)],
        unsprung=(own_s + load_s, own_e + load_e), motors=names, moving=moving, on_lift=moving + mass("RS06") + CARRIAGE, springs=2 * spring,
        falls=(own_s + load_s - (own_s + load_s / 2 if spring else 0)) if spring else own_s + load_s, brakes=3)


def flat_arm():
    """(b) Weight goes into bearings. The shoulder and elbow only push sideways and speed up."""
    bend = motor(wrist())
    names = ["RS06", "RS02", "EL05", bend, "EL05"]  # shoulder, elbow, wrist about the upright axis, bend, turn of the hand
    moving = TUBE * (UPPER + FORE) + mass("RS02") + mass("EL05") + mass(bend) + HAND[0]
    return dict(need=[("wrist", wrist(), bend)], motors=names, moving=moving, on_lift=moving + mass("RS06") + CARRIAGE, springs=0, brakes=2)


def slide_arm(tubes=5, out=0.55):
    """(c) A telescope straight ahead: no lever sideways, but the closed tubes have to fit into the base."""
    bend = motor(wrist())
    names = ["RS02", "EL05", bend, "EL05"]  # slides out, wrist about the upright axis, bend, turn
    overlap = 0.08
    closed = out / (tubes - 1) + overlap
    moving = SLIDE * 10 * closed * tubes + mass(bend) + 2 * mass("EL05") + HAND[0]
    return dict(need=[("wrist", wrist(), bend)], motors=names, moving=moving, on_lift=moving + mass("RS02") + CARRIAGE, springs=0, brakes=2, closed=closed, overlap=overlap)


def sag_flat():
    """(b) How far the hand sinks when 3 kg is put into it 0.6 m out: links, then the column it hangs on. Aluminium, 69 GPa."""
    E = 69e9
    I = 2 * (0.060 * 0.003) * 0.0185**2  # two 60 x 3 mm plates, 37 mm apart
    links = LOAD * G * REACH**3 / (3 * E * I)
    column_I = (0.040 * 0.080**3 - 0.034 * 0.074**3) / 12  # tube 80 x 40 x 3
    M = LOAD * G * (REACH + 0.07)
    tilt = M * 1.6 / (E * column_I) / 2  # held at the foot, and at the head by the other column (guess: that halves it)
    blocks = M / (0.10**2 / 2 * 1.0e8)  # two blocks 10 cm apart, 100 N/um each (guess for MGN15)
    play = 0.02e-3 / 0.040  # 0.02 mm in a bearing pair 40 mm apart, at the shoulder and at the elbow
    return dict(links=links, column=tilt * REACH, blocks=blocks * REACH, bearings=play * (REACH + REACH / 2))


def sag_slide(tubes=5, out=0.55, overlap=0.08, play=0.15e-3):
    """(c) Each tube tilts in the next by its play. The hand is as far below as those tilts add up to."""
    step = out / (tubes - 1)
    return sum(play / overlap * (REACH - k * step) for k in range(tubes - 1))


def lift(kind, hung, load=LOAD, radius=0.0159):
    """(b) What the lift's motor holds, on a belt pulley of 32 mm, and what comes down if everything lets go."""
    balance = {"brake only": 0.0, "counterweight": hung + 1.5, "spring balancer": hung + 1.5}[kind]
    added = {"brake only": 0.3, "counterweight": hung + 1.5 + 0.6, "spring balancer": 2.3 + 0.3}[kind]
    full, empty = (hung + load - balance) * G, (hung - balance) * G
    need = max(abs(full), abs(empty)) * radius
    return need, motor(need), full, empty, added


def tall(grip, top=1.85, floor=0.015, blocks=0.10):
    """(b) How long the lift's rail must be: from the hand pointing down on the floor to the hand level on the high shelf."""
    return top - floor - grip + blocks + 0.06


def sideways(arm):
    """How hard the hand can push to the side at 0.6 m: for seconds, and all day."""
    turning = arm["motors"][0]
    return MOTORS[turning][2] / REACH, MOTORS[turning][1] / REACH


def main():
    A, S, B, C = person_arm(False), person_arm(True), flat_arm(), slide_arm()
    names = ["(a) like a person's", "(a) with springs", "(b) flat, own lift", "(c) telescope"]
    print(f"One arm with {LOAD:.0f} kg at {REACH:.2f} m, hand level. A motor may use {USE:.0%} of what it holds standing still without a time limit\n")
    for name, arm in zip(names, (A, S, B, C)):
        print(name)
        for joint, need, m in arm["need"]:
            print(f"   {joint:9}{need:5.1f} N·m: {m}, {share(need, m):.0%} of its rating" + (", too much" if share(need, m) > 1 else ""))
        if name != names[2] and name != names[3]:
            print(f"   (weight alone, without springs: shoulder {arm['unsprung'][0]:.1f}, elbow {arm['unsprung'][1]:.1f})")
        M = arm["motors"]
        print(f"   motors {len(M)}: {', '.join(M)} = ${sum(map(price, M))}. Moving arm {arm['moving']:.1f} kg, on the lift {arm['on_lift']:.1f} kg")
        print(f"   springs {arm['springs']}, joints that must be locked when the power goes (with the lift, without the grip) {arm['brakes'] + (arm in (A, S))}")
        if arm in (A, S, B):
            print(f"   pushes sideways {sideways(arm)[0]:.0f} N for a second, {sideways(arm)[1]:.0f} N all day")
    print(f"\n(c) closed length of the tubes {C['closed']:.2f} m, plus a hand of {GRIP + 0.07:.2f} m. The base is {2 * BASE_FRONT:.2f} m deep")
    s = sag_flat()
    print(f"\nHow far the hand sinks under {LOAD:.0f} kg: (b) " + ", ".join(f"{k} {1000 * v:.1f}" for k, v in s.items()) + f" = {1000 * sum(s.values()):.1f} mm. (c) play alone {1000 * sag_slide():.1f} mm")

    print("\n(b) Three ways to carry the arm on its lift")
    for kind in ("brake only", "counterweight", "spring balancer"):
        need, m, full, empty, added = lift(kind, B["on_lift"])
        print(f"   {kind:16} motor holds {need:.2f} N·m ({m}). All let go: {full:+.0f} N down with 3 kg, {empty:+.0f} empty. Adds {added:.1f} kg for each arm")

    print("\n(b) The length of the hand decides the wrist, the height of the robot and how deep it gets into a basket")
    for grip in (0.16, 0.195, 0.22, 0.25):
        need = G * (LOAD * grip + HAND[0] * HAND[1] * grip / GRIP)
        print(f"   {100 * grip:4.1f} cm: wrist {need:.1f} N·m = {need / MOTORS['RS06'][1]:.0%} of an RS06, rail {tall(grip):.2f} m, {100 * (grip + DROP - 0.02):.0f} cm below a rim")

    print("\n(b) Attacks on it")
    push = 60
    print(f"   A door pulled with {push} N, the elbow 10 cm beside the line of pull: {push * 0.10:.0f} N·m at the elbow (RS02: 6 all day, 17 for a second), 20 cm: {push * 0.2:.0f}")
    print(f"   Wiping with 15 N to the side at 0.6 m: {15 * REACH:.0f} N·m at the shoulder (RS06: 8 all day, 11 for 200 s, 36 for a second)")
    for tilt in (1, 3):
        print(f"   A floor that leans {tilt} degrees: {G * (LOAD * REACH + B['moving'] * 0.35) * sin(radians(tilt)):.1f} N·m at the shoulder")
    out = UPPER + FORE + GRIP + SHOULDER_X - BASE_FRONT
    print(f"   Reach beyond the base: {out:.2f} m with the hand level, {out - GRIP:.2f} m with it pointing down. (a) the same, and it also reaches up and down")
    tip = (B["moving"] * 0.45 + LOAD * REACH) * G
    print(f"   Moment on the lift's blocks: {tip:.0f} N·m, or {tip / 0.10:.0f} N on each of two blocks 10 cm apart. An MGN15H block bears 9,110 N standing still")


if __name__ == "__main__":
    main()
