"""Hand calculations for the thin parts of our robot: links, columns, bearings, worm, belt, battery, modules, suction. All computed, nothing measured or simulated.

    python robot/structure.py

Beam formulas only, no finite elements. Sizes come from design.py. What isn't from a maker or a formula is marked "guess".
"""

from math import atan, cos, degrees, pi, radians, sin, sqrt, tan

import numpy as np

import design as D

G = 9.81
ALU, ALU_G, ALU_YIELD = 69e9, 26e9, 240e6  # 6082 or 6061, T6
PETG_G = 0.6e9  # printed solid (guess); a print is weaker between its layers
Z = np.array([0, 0, 1.0])

# --- sections --------------------------------------------------------------------------------------------------------------------------------------
plate, core_wall = 0.003, 0.004  # links: a 3 mm plate above and below, a printed core with 4 mm side walls between them


def link(wide, high):
    """Stiffness of a link against bending down (N·m²) and twisting, and its weakest section, for a closed box of two plates and two printed walls."""
    arm = (high - plate) / 2
    EI = ALU * 2 * wide * plate * arm**2
    a = (wide - core_wall) * (high - plate)
    GJ = 4 * a * a / (2 * (wide - core_wall) / (ALU_G * plate) + 2 * (high - plate) / (PETG_G * core_wall))
    return dict(EI=EI, GJ=GJ, W=2 * wide * plate * arm**2 / (high / 2))


def tube(wide, high, wall=0.002):
    """The same for an aluminium tube."""
    I = (wide * high**3 - (wide - 2 * wall) * (high - 2 * wall) ** 3) / 12
    J = 4 * ((wide - wall) * (high - wall)) ** 2 * wall / (2 * (wide + high - 2 * wall))
    return dict(EI=ALU * I, GJ=ALU_G * J, W=I / (high / 2))


FIRST = link(0.066, 0.040), link(0.060, 0.044)  # as designed at first: two plates with a printed core
UP, FO = tube(0.060, 0.040), tube(0.060, 0.040)  # as it is now
b, h, t = D.COLUMN["wide"], D.COLUMN["deep"], D.COLUMN["wall"]
Iy = (b * h**3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12  # leaning forward
Ix = (h * b**3 - (h - 2 * t) * (b - 2 * t) ** 3) / 12  # leaning sideways
J = 4 * ((b - t) * (h - t)) ** 2 * t / (2 * (b + h - 2 * t))

# how much each place gives, N·m for a radian of tilt
pair = lambda k, apart: k * apart**2 / 2
SHOULDER_K = pair(5e7, 0.030)  # two thin ball bearings 61808, 30 mm apart; 50 N/µm each (guess)
ELBOW_K = pair(4e7, 0.030)  # 61806
YAW_K = pair(3e7, 0.025)  # 61805
BLOCKS_K = pair(1.0e8, D.RAIL["blocks"])  # two HGR15 blocks (guess: 100 N/µm each)
FOOT_K = 5e4  # the column's seat in the base (guess)
WHEELS_K = 4 * 2.5e5 * D.WHEEL["at"] ** 2  # four hard tyres, 250 N/mm each (guess)

LOAD = {"upper": (D.one("upper"), 0.5), "fore": (D.one("fore"), 0.42)}


def sag(way, kg=3.0, side="left", links=(UP, FO)):
    """How far the hand sinks when kg is put into it, mm, by place. Only what the load adds."""
    lift, q = way
    a, bb = q[0], q[0] + q[1]
    sh = np.array([D.SHOULDER["x"], D.SIDES[side] * D.SHOULDER["y"], lift])
    el = sh + D.UPPER * np.array([cos(a), sin(a), 0])
    wr = el + D.FORE * np.array([cos(bb), sin(bb), 0])
    hand, _ = D.FK(side, lift, q)
    F = -kg * G * Z
    foot = np.array([D.COLUMN["x"], D.SIDES[side] * D.COLUMN["y"], 0.12])
    seat = np.array([D.COLUMN["x"], D.SIDES[side] * D.COLUMN["y"], lift - D.RAISE])
    out = {}

    def turn(at, C):  # C: how much it turns for a moment, as a matrix
        m = np.cross(hand - at, F)
        return -np.cross(C @ m, hand - at)[2] * 1000

    level = lambda k: (np.eye(3) - np.outer(Z, Z)) / k
    out["wheels"] = turn(np.zeros(3), level(WHEELS_K))
    out["column's seat"] = turn(foot, level(FOOT_K))
    n = 40
    col = np.diag([1 / (ALU * Ix), 1 / (ALU * Iy), 1 / (ALU_G * J)])
    out["column"] = sum(turn(foot + (seat - foot) * (i + 0.5) / n, col * np.linalg.norm(seat - foot) / n) for i in range(n))
    out["blocks"] = turn(seat, level(BLOCKS_K))
    out["shoulder bearings"] = turn(sh, level(SHOULDER_K))
    for name, p0, p1, S in (("upper arm", sh, el, links[0]), ("forearm", el, wr, links[1])):
        u = (p1 - p0) / np.linalg.norm(p1 - p0)
        v = np.cross(Z, u)
        C = np.outer(v, v) / S["EI"] + np.outer(u, u) / S["GJ"]
        out[name] = sum(turn(p0 + (p1 - p0) * (i + 0.5) / n, C * np.linalg.norm(p1 - p0) / n) for i in range(n))
    out["elbow bearings"] = turn(el, level(ELBOW_K))
    out["wrist bearings"] = turn(wr, level(YAW_K))
    out["hand and worm shaft"] = turn(np.array([*wr[:2], lift - D.DROP]), level(6e3))  # guess
    return {k: abs(v) for k, v in out.items()}


def main():
    print("A. How far the hand sinks when 3 kg is put into it, 60 cm from the shoulder (requirement 7: at most 10 mm)")
    p = lambda z, dy=0: (D.SHOULDER["x"] + 0.60, D.SHOULDER["y"] + dy, z)
    cases = {"straight ahead, 0.7 m high": D.IK("left", p(0.7), 0, 0)[0], "the same at 1.6 m": D.IK("left", p(1.6), 0, 0)[0]}
    side = (D.SHOULDER["x"], D.SHOULDER["y"] + 0.60, 1.6)
    cases["straight to the side, 1.6 m"] = D.IK("left", side, pi / 2, 0)[0]
    full = D.IK("left", (D.SHOULDER["x"] + 0.95, D.SHOULDER["y"], 1.6), 0, 0)[0]
    cases["arm stretched to 95 cm, 1.6 m"] = full
    for name, way in cases.items():
        s = sag(way)
        print(f"   {name:32}{sum(s.values()):5.1f} mm   " + ", ".join(f"{k} {v:.2f}" for k, v in s.items()))
    way = cases["straight ahead, 0.7 m high"]
    s = sag(way, links=FIRST)
    print(f"   first design, two plates and a printed core: {sum(s.values()):.1f} mm, of it {s['upper arm']:.1f} from the twist of the upper arm. Hence the tubes")
    print(f"   with every guessed stiffness halved: about {sum(v * (1 if k in ('column', 'upper arm', 'forearm') else 2) for k, v in sag(way).items()):.1f} mm in the first case")
    r = D.WORM["wheel"] / 2
    print(f"   play in the worm gear comes on top: 0.1 mm between the teeth is {0.1e-3 / r * D.GRIP * 1000:.1f} mm at the hand (its weight takes the play out unless something pushes up)")

    print("B. Strength, for 5 kg in one hand with the arm stretched to 95 cm (more than we ask), times 1.5 for jolts")
    k = 1.5
    asked = G * (3 * 0.60 + D.one("upper") * 0.15 + D.one("fore") * 0.35 + (D.one("yoke") + D.HAND_KG) * 0.45)
    print(f"   (3 kg at 60 cm, which we do ask: {asked:.0f} N·m at the shoulder, without jolts. The shoulder bearing then has a factor of {4200 / (asked / 0.030):.1f})")
    m_sh = k * G * (5 * 0.95 + D.one("upper") * 0.16 + D.one("fore") * 0.54 + (D.one("yoke") + D.HAND_KG) * 0.80)
    m_el = k * G * (5 * 0.63 + D.one("fore") * 0.22 + (D.one("yoke") + D.HAND_KG) * 0.48)
    print(f"   shoulder moment {m_sh:.0f} N·m, elbow {m_el:.0f} N·m")
    rows = [
        ("upper arm's tube, bending", m_sh / UP["W"] / 1e6, ALU_YIELD / 1e6, "MPa"),
        ("forearm's tube, bending", m_el / FO["W"] / 1e6, ALU_YIELD / 1e6, "MPa"),
        ("shoulder bearing 61808, 30 mm apart", m_sh / 0.030, 4200, "N"),
        ("elbow bearing 61806, 30 mm apart", m_el / 0.030, 2900, "N"),
        (f"rail block, two {1000 * D.RAIL['blocks']:.0f} mm apart", (m_sh + k * G * (D.ON_LIFT + 5) * (D.SHOULDER["x"] - D.COLUMN["x"] - D.COLUMN["deep"] / 2)) / D.RAIL["blocks"], 23470, "N"),
        ("rail blocks against tilting sideways (120 N·m each, from memory)", (m_sh + k * G * (D.ON_LIFT + 5) * (D.SHOULDER["y"] - D.COLUMN["y"])) / 2, 120, "N·m"),
        ("column, bending", (m_sh * 1.1) / (Iy / (h / 2)) / 1e6, ALU_YIELD / 1e6, "MPa"),
    ]
    T = k * (5 * G * D.GRIP + D.HAND_KG * G * D.HAND_AT)
    rows.append(("worm wheel AG1.5-30R1, standing (maker: 30 turns a minute)", T, 20.8, "N·m"))
    rows.append(("the same turning, 3 kg, no jolts (maker: 300 a minute)", 3 * G * D.GRIP + D.HAND_KG * G * D.HAND_AT, 13.9, "N·m"))
    rows.append(("belt 5M, 15 mm wide, arm and 5 kg without the balancer", k * G * (D.ON_LIFT + 5), 600, "N"))
    rows.append(("brake 2 N·m, arm and 3 kg, balancer working", 1.0 * (G * (D.ON_LIFT + 3) - D.BALANCE) * D.LIFT["pulley"], 2.0, "N·m"))
    rows.append(("brake 2 N·m, arm and 3 kg, balancer broken", 1.0 * G * (D.ON_LIFT + 3) * D.LIFT["pulley"], 2.0, "N·m"))
    for name, has, may, unit in rows:
        print(f"   {name:66}{has:8.1f} of {may:7.0f} {unit:4}  factor {may / has:5.1f}")
    print(f"   drag that the shoulder motor feels from its bearings: about {0.0015 * 2 * m_sh / k / 0.030 * 0.023:.2f} N·m")

    print("C. The worm gear")
    lead = atan(1.5e-3 / D.WORM["worm"])
    for mu in (0.05, 0.10, 0.15):
        rho = atan(mu / cos(radians(20)))
        print(f"   friction {mu}: {'locks' if rho > lead else 'can be pushed back'}, passes on {100 * tan(lead) / tan(lead + rho):.0f} % of the motor's work")
    good = tan(lead) / tan(lead + atan(0.10 / cos(radians(20))))
    need = 3 * G * D.GRIP + D.HAND_KG * G * D.HAND_AT
    print(f"   with friction 0.10 the bending motor needs {need / D.WORM['ratio'] / good:.2f} N·m to lift 3 kg: {100 * need / D.WORM['ratio'] / good / D.MOTORS['EL05']['turning']:.0f} % of its rating (design.py assumes {100 * D.WORM['good']:.0f} % passed on)")

    print("D. Shaking: the lowest note of the columns, with both arms at the top and 3 kg in each hand")
    L = D.LIFT["high"] - D.RAISE - 0.12
    kg = 2 * (D.ON_LIFT + 3) + D.every("top") + D.MASS["covers"][2][1] + D.MASS["covers"][3][1] + 0.24 * 2 * (D.one("column") + D.MASS["covers"][0][1])  # a slender beam counts for 0.24 of its weight at its tip
    for name, K in {"forward": 2 * 3 * ALU * Iy / L**3, "sideways, stiff corners at the top beam": 2 * 12 * ALU * Ix / L**3, "sideways, loose corners": 2 * 3 * ALU * Ix / L**3}.items():
        print(f"   {name:42}{sqrt(K / kg) / 2 / pi:5.1f} Hz")

    print("E. Modules a person carries (requirement 13: 20 kg)")
    battery, (duct, vault, skin, lintel) = D.MASS["base"][1][1], (m[1] for m in D.MASS["covers"])
    parts = {
        "base without battery, with the pump": D.every("base") - battery + D.every("balancer") + D.every("wheel module") + 2 * vault + D.MASS["suction"][1][1],
        "battery": battery, "one column with rail, belt, duct": D.one("column") + duct, "beam and lintel, camera, light": D.every("top") + skin + lintel,
        "one arm with its carriage": D.ON_LIFT}
    for k_, v in parts.items():
        print(f"   {k_:34}{v:5.1f} kg")
    print(f"   {'everything':34}{sum(map(D.every, D.MASS)):5.1f} kg")

    print("F. Battery (requirement 14: 4 hours). Every power below is a guess")
    use = {"computer": 20, "cameras, laser scanner, network": 15, "22 motors, awake but idle": 25, "driving, a third of the time": 25, "arms and lifts moving": 30, "vacuum pump, a fifth of the time": 3, "power supplies' losses": 15}
    have = 51.2 * 20 * 0.85
    print("   " + ", ".join(f"{k_} {v} W" for k_, v in use.items()))
    print(f"   {sum(use.values())} W together, {have:.0f} Wh usable (85 % of 51.2 V x 20 Ah): {have / sum(use.values()):.1f} hours; with twice the load {have / sum(use.values()) / 2:.1f}")

    print("G. Suction: what one cup of 12 mm holds")
    area = pi / 4 * 0.010**2  # the lip of a 12 mm cup folds inwards, so 10 mm count (guess)
    for name, kpa in {"the pump's best, 16 inches of mercury": 54.2, "what we count with, a little leak": 50.0, "a leaky surface": 25.0}.items():
        N = area * kpa * 1000
        print(f"   {name:40}{kpa:5.1f} kPa  {N:4.1f} N; with a margin of 2: {500 * N / G:4.0f} g hanging, {250 * N / G:4.0f} g on an upright face (friction 0.5), its middle at most {1000 * area**0.5 / pi**0.5:.0f} mm aside")
    hose = pi / 4 * 0.003**2 * 3.0
    print(f"   3 m of hose with a bore of 3 mm hold {1e6 * hose:.0f} ml. At 9 litres a minute that is empty in about {hose / (0.009 / 60) * 0.7:.1f} s, a little more because the hose is thin")


if __name__ == "__main__":
    main()
