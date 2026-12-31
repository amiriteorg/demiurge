"""Rung 0: the exact answers, from formulas alone. No engine is used here. Standard library only.

Run it to print the table in PREDICTION.md.
"""
import math

G = 9.81

# The pendulum is the one planned for rung 2: a rod on a hinge with a ball fixed to it.
ROD_M, ROD_L = 0.05, 0.30            # kg, m
BALL_M, BALL_R, BALL_AT = 0.2, 0.02, 0.25   # kg, m, m from the hinge
INERTIA = ROD_M * ROD_L**2 / 3 + BALL_M * (0.4 * BALL_R**2 + BALL_AT**2)
PULL = G * (ROD_M * ROD_L / 2 + BALL_M * BALL_AT)       # greatest turning force of gravity, N·m
HINGE_DRAG = 0.02                    # N·m of dry friction, only in the case "drag"

FLAT_V, FLAT_MU = 1.0, 0.30          # m/s, friction
SLOPE, SLOPE_MU, SLOPE_L = math.radians(30), 0.25, 1.0
HOLD, HOLD_MU, HOLD_T = math.radians(10), 0.30, 10.0    # must stay where it is: tan 10° = 0.18 < 0.30
DROP_H, DROP_E = 0.5, 0.7            # m of fall below the ball, rebound speed over impact speed


def agm(a, b):
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def period(start):
    """Swing from `start` radians and back, any size of swing (complete elliptic integral)."""
    return 2 * math.pi * math.sqrt(INERTIA / PULL) / agm(1, math.cos(start / 2))


def next_turn(start):
    """Where a swing with dry friction turns: energy lost = drag × angle travelled."""
    lost = lambda a: PULL * (math.cos(a) - math.cos(start)) - HINGE_DRAG * (start + a)
    lo, hi = 0.0, start              # lost(lo) > 0 as long as it swings through the bottom
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lost(mid) > 0 else (lo, mid)
    return lo


def answers():
    a = {}
    for deg in (10, 90, 170):
        a[f"pendulum {deg}°: period, s"] = period(math.radians(deg))
    a["pendulum 90°: speed at the bottom, rad/s"] = math.sqrt(2 * PULL / INERTIA)
    turn = math.radians(60)
    for i in (1, 2, 3):
        turn = next_turn(turn)
        a[f"pendulum with drag from 60°: turning point {i}, °"] = math.degrees(turn)
    a["flat slide: distance, m"] = FLAT_V**2 / (2 * FLAT_MU * G)
    a["flat slide: time, s"] = FLAT_V / (FLAT_MU * G)
    acc = G * (math.sin(SLOPE) - SLOPE_MU * math.cos(SLOPE))
    a["30° slope: time for 1 m, s"] = math.sqrt(2 * SLOPE_L / acc)
    a["30° slope: speed after 1 m, m/s"] = math.sqrt(2 * SLOPE_L * acc)
    fall = math.sqrt(2 * DROP_H / G)
    t = fall
    for i in (1, 2, 3):
        a[f"bounce {i}: moment it lands, s"] = t
        a[f"bounce {i}: height afterwards, m"] = DROP_H * DROP_E ** (2 * i)
        t += 2 * fall * DROP_E**i
    return a


if __name__ == "__main__":
    print("| Answer | Exact |\n|---|---|")
    for k, v in answers().items():
        print(f"| {k} | {v:.6f} |")
