"""Rung 0: the exact answers, from formulas alone. No engine is used here. Standard library only.

Usage: python exact.py ROUND     prints the tables of PREDICTION.md (round 1), PREDICTION-2.md and so on.
"""
import math
import sys
from types import SimpleNamespace as Case

G = 9.81

ROUNDS = {
    1: Case(rod_m=0.05, rod_l=0.30, ball_m=0.2, ball_r=0.02, ball_at=0.25,      # kg, m, kg, m, m from the hinge
            swings=(10, 90, 170), fast=90, drag=0.02, drag_from=60,             # degrees, degrees, N·m, degrees
            flat_v=1.0, flat_mu=0.30, slope=30, slope_mu=0.25, slope_l=1.0,     # m/s, friction, degrees, friction, m
            hold=10, hold_mu=0.30, drop=0.5, bounciness=0.7),                   # degrees, friction, m, speed after / before
    2: Case(rod_m=0.08, rod_l=0.40, ball_m=0.35, ball_r=0.025, ball_at=0.33,
            swings=(45, 120, 160), fast=120, drag=0.06, drag_from=75,
            flat_v=1.6, flat_mu=0.22, slope=25, slope_mu=0.35, slope_l=0.7,
            hold=15, hold_mu=0.35, drop=0.8, bounciness=0.6),
    3: Case(rod_m=0.12, rod_l=0.35, ball_m=0.15, ball_r=0.03, ball_at=0.30,
            swings=(30, 100, 150), fast=100, drag=0.03, drag_from=80,
            flat_v=1.3, flat_mu=0.26, slope=28, slope_mu=0.22, slope_l=0.9,
            hold=12, hold_mu=0.25, drop=0.4, bounciness=0.75),
}
HOLD_T = 10.0                        # s that the block on the slope must stay where it is
CONTACT = 0.001                      # s that MuJoCo's spring needs for half a swing


def inertia(c):
    return c.rod_m * c.rod_l**2 / 3 + c.ball_m * (0.4 * c.ball_r**2 + c.ball_at**2)


def pull(c):
    """Greatest turning force of gravity, N·m."""
    return G * (c.rod_m * c.rod_l / 2 + c.ball_m * c.ball_at)


def halve(low, high, is_low):
    """The place between `low` and `high` where `is_low` turns from true to false."""
    for _ in range(200):
        mid = (low + high) / 2
        low, high = (mid, high) if is_low(mid) else (low, mid)
    return low


def period(c, start):
    """Swing from `start` radians and back, any size of swing (complete elliptic integral)."""
    a, b = 1.0, math.cos(start / 2)
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return 2 * math.pi * math.sqrt(inertia(c) / pull(c)) / a


def next_turn(c, start):
    """Where a swing with dry friction turns: energy lost = drag × angle travelled."""
    return halve(0.0, start, lambda a: pull(c) * (math.cos(a) - math.cos(start)) > c.drag * (start + a))


def answers(c):
    a = {}
    for deg in c.swings:
        a[f"pendulum {deg}°: period, s"] = period(c, math.radians(deg))
    a[f"pendulum {c.fast}°: speed at the bottom, rad/s"] = math.sqrt(2 * pull(c) * (1 - math.cos(math.radians(c.fast))) / inertia(c))
    turn = math.radians(c.drag_from)
    for i in (1, 2, 3):
        turn = next_turn(c, turn)
        a[f"pendulum with drag from {c.drag_from}°: turning point {i}, °"] = math.degrees(turn)
    a["flat slide: distance, m"] = c.flat_v**2 / (2 * c.flat_mu * G)
    a["flat slide: time, s"] = c.flat_v / (c.flat_mu * G)
    slope = math.radians(c.slope)
    acc = G * (math.sin(slope) - c.slope_mu * math.cos(slope))
    a[f"{c.slope}° slope: time for {c.slope_l:g} m, s"] = math.sqrt(2 * c.slope_l / acc)
    a[f"{c.slope}° slope: speed after {c.slope_l:g} m, m/s"] = math.sqrt(2 * c.slope_l * acc)
    fall = math.sqrt(2 * c.drop / G)
    t = fall
    for i in (1, 2, 3):
        a[f"bounce {i}: moment it lands, s"] = t
        a[f"bounce {i}: height afterwards, m"] = c.drop * c.bounciness ** (2 * i)
        t += 2 * fall * c.bounciness**i
    return a


def damping(bounciness):
    """Damping ratio of a spring and damper that can push but not pull (Schwager and Pöschel, arXiv cond-mat/0701278)."""
    def leaves(z):
        r = math.sqrt(1 - z * z)
        return math.exp(-z / r * math.atan2(2 * z * r, 2 * z * z - 1))
    return halve(0.0, 0.99, lambda z: leaves(z) > bounciness)


def soft_bounces(c):
    """The same six bounce answers for a contact as MuJoCo makes it: `CONTACT` long instead of instant.

    MuJoCo sets the acceleration in a contact, not the force. So gravity does nothing while the ball touches, and the contact
    ends when the spring and damper would pull it down faster than gravity does.
    """
    z, turn = damping(c.bounciness), math.pi / CONTACT
    w = turn / math.sqrt(1 - z * z)
    v = math.sqrt(2 * G * c.drop)
    t, a = v / G, {}
    for i in (1, 2, 3):
        a[f"bounce {i}: moment it lands, s"] = t

        def at(u):
            x = -v / turn * math.exp(-z * w * u) * math.sin(turn * u)
            speed = -v / turn * math.exp(-z * w * u) * (turn * math.cos(turn * u) - z * w * math.sin(turn * u))
            return x, speed, -w * w * x - 2 * z * w * speed
        u = halve(CONTACT * 0.4, CONTACT, lambda u: at(u)[2] > -G)
        x, speed, _ = at(u)
        top = x + speed**2 / (2 * G)
        a[f"bounce {i}: height afterwards, m"] = top
        v = math.sqrt(2 * G * top)
        t += u + speed / G + v / G
    return a


if __name__ == "__main__":
    case = ROUNDS[int(sys.argv[1])]
    exact, soft = answers(case), soft_bounces(case)
    print("| Answer | Exact | MuJoCo should be off by |\n|---|---|---|")
    for k, v in exact.items():
        print(f"| {k} | {v:.6f} | {f'{soft[k] / v - 1:+.3%}' if k in soft else ''} |")
