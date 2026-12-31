#!/usr/bin/env python3
"""What gearing really trades, from motor physics. Standard library only: python3 joint_sizing.py

Every input is a maker's figure or an estimate, so every output is COMPUTED, not measured.
Sources and labels: "research_notes/Robot actuation and automation/", files 01 to 03 and 06.

The one identity behind it. A motor of constant Km (N·m/√W) and rotor inertia J behind a gear of
ratio N holds a torque T with heat P = (T / (N·Km))², and the world feels its rotor as I = N²·J. So

    P · I = (J / Km²) · T²

N cancels. A gear ratio moves heat into felt inertia and back; it can't lower the product. Only a
better motor (J/Km²), or less torque to hold (a spring, a counterweight, a lighter arm), can.
"""
import csv
import math
import pathlib
import statistics
import sys

HOT = 1.4          # copper resistance about 100 °C warmer, notes 01
KM_PER_KG = 0.63   # Km = 0.63·m^0.93 over 51 catalogue motors, notes 01
KM_EXP = 0.93
SATURATION = 14.0  # N·m per kg of motor before the iron is full, best catalogue parts, notes 01
MAX_SPEED = 500.0  # rad/s at the motor (4,800 rpm); ESTIMATE, above it iron loss and voltage take over
STILL_AIR = 20.0   # W a 0.25 kg motor can shed, measured on two motors, notes 01; scaled here with surface

# ratio range, rated N·m per kg, peak/rated (notes 03, table), torque to turn it from outside as a share of rated.
# Planetary: median of the maker's figures in data/, printed below. Strain wave: half the maker's maximum of 13 %,
# which that maker calls typical (notes 03).
GEARS = {
    "planetary, 1 stage": ((3, 10), 20, 3.7, 0.057),
    "planetary, 2 stages": ((15, 50), 30, 3.7, 0.058),
    "strain wave": ((50, 160), 50, 3.7, 0.065),
}
# hold N·m all day, peak N·m, speed rad/s (notes 06; the spring row is computed below)
G = 9.81
ARM, LOAD, REACH = 3.0, 2.0, 0.6
WEIGHT_ARM = ARM * G * REACH / 2
WEIGHT_LOAD = LOAD * G * REACH
JOINTS = {
    "shoulder, 2 kg at 0.6 m": (WEIGHT_ARM + WEIGHT_LOAD, 40, 3.0),
    "the same with a spring for the arm and half the load": (WEIGHT_LOAD / 2, 40 - WEIGHT_ARM - WEIGHT_LOAD / 2, 3.0),
    "knee of a 35 kg walker (hold = 1/2.5 of peak, ESTIMATE)": (52 / 2.5, 52, 9.6),
}


def km_of(kv, r_ll):
    """Motor constant from rpm per volt and terminal resistance, by energy conservation (notes 01)."""
    return 9.549 / (kv * math.sqrt(r_ll))


def hold_heat(torque, ratio, km, hot=1.0):
    return hot * (torque / (ratio * km)) ** 2


def catalogue(path):
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            n, km = float(r["ratio"]), km_of(float(r["kv_rpm_per_v"]), float(r["r_ll_ohm"]))
            j = float(r["rotor_inertia_gcm2"]) * 1e-7
            yield {**r, "n": n, "km": km, "felt": n * n * j, "heat10": hold_heat(10, n, km), "tau_ms": 1e3 * j / km**2}


def sheds(motor):
    return STILL_AIR * (motor / 0.25) ** (2 / 3)


def size(hold, peak, speed, gear, watts=20.0, tau_ms=1.0):
    """Lightest motor and gear of this kind that holds `hold` on `watts`, stays cool, and survives `peak`."""
    (lo, hi), rated, over, drag = GEARS[gear]
    best = None
    for n in range(lo, hi + 1):
        if n * speed > MAX_SPEED:
            break
        motor = max(0.01, peak / n / SATURATION)
        while hold_heat(hold, n, KM_PER_KG * motor**KM_EXP, HOT) > min(watts, sheds(motor)):
            motor *= 1.01
        rating = max(hold, peak / over)
        gearbox = rating / rated
        km = KM_PER_KG * motor**KM_EXP
        row = (motor + gearbox, n, motor, gearbox, hold_heat(hold, n, km, HOT), n * n * tau_ms * 1e-3 * km**2, drag * rating)
        if best is None or row[0] < best[0]:
            best = row
    return best


def self_check():
    # T-Motor U8: measured Km 0.23, 0.86 N·m continuous at 103 K rise through 4.7 K/W (notes 01)
    km = km_of(100, 0.170)
    assert abs(km - 0.23) < 0.01, km
    assert abs(km * math.sqrt(103 / (HOT * 4.7)) - 0.86) < 0.09
    # the identity, whatever the ratio
    for n in (1, 7, 100):
        assert math.isclose(hold_heat(21, n, 0.5) * n * n * 1e-4, 1e-4 / 0.25 * 21**2)


def main():
    self_check()
    rows = list(catalogue(pathlib.Path(__file__).with_name("data") / "cubemars_actuators.csv"))
    print("One maker's geared motors, holding 10 N·m still (cold copper, ideal gear). COMPUTED from maker's figures.\n")
    print(f"{'actuator':<16}{'ratio':>6}{'kg':>7}{'heat W':>9}{'felt inertia':>14}{'heat x felt':>13}{'J/Km2 ms':>10}")
    for r in sorted(rows, key=lambda r: r["n"]):
        print(f"{r['name']:<16}{r['n']:>6.0f}{float(r['grams'])/1000:>7.2f}{r['heat10']:>9.2f}{r['felt']:>14.4f}{r['heat10']*r['felt']:>13.3f}{r['tau_ms']:>10.2f}")
    for label, lo, hi in (("up to 10:1", 0, 10), ("16:1 to 64:1", 11, 99)):
        s = sorted(r["tau_ms"] for r in rows if lo < r["n"] <= hi)
        print(f"\n{label}: {len(s)} units, J/Km2 median {statistics.median(s):.2f} ms, range {s[0]:.2f} to {s[-1]:.2f}", end="")
        # one entry per design: a "V3.0" with the same figures as its predecessor is the same gear
        d = {(r["n"], r["rated_nm"], r["back_drive_nm"]) for r in rows if lo < r["n"] <= hi and r["back_drive_nm"]}
        f = sorted(100 * float(b) / float(t) for _, t, b in d)
        print(f"; back-drive torque, share of rated: {len(f)} designs, median {statistics.median(f):.1f} %, range {f[0]:.1f} to {f[-1]:.1f} %", end="")
    print("\n\nLightest joint that holds its load on at most 20 W of hot copper, less if the motor is too small to shed that. J/Km2 = 1 ms (ESTIMATE).\n")
    for name, (hold, peak, speed) in JOINTS.items():
        print(f"{name}: hold {hold:.1f} N·m, peak {peak:.1f} N·m, {speed} rad/s")
        for gear in GEARS:
            b = size(hold, peak, speed, gear)
            if b is None:
                print(f"   {gear:<21} motor would turn too fast")
                continue
            total, n, motor, gearbox, heat, felt, drag = b
            print(f"   {gear:<21} {n:>3}:1  motor {motor:5.2f} + gear {gearbox:4.2f} = {total:4.2f} kg   heat {heat:5.1f} W   "
                  f"felt {felt:.3f} kg·m2   friction {drag:4.2f} N·m")
    return 0


if __name__ == "__main__":
    sys.exit(main())
