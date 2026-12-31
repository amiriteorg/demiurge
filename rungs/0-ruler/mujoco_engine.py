"""Rung 0 in MuJoCo, the second engine. Prints "name<tab>value" lines, like ours.

Usage: python mujoco_engine.py ROUND SHARE      (SHARE of the steps below: 1, or 0.5 for half)

The solver works to rounding error (tolerance 0): with the tolerance MuJoCo comes with, it stops too early at 1 µs.
"""
import math
import sys

import mujoco
import numpy as np

import exact as e

OPTION = '<option timestep="{dt}" gravity="{gx} 0 {gz}" integrator="RK4" cone="elliptic" noslip_iterations="{noslip}" tolerance="{tol}"/>'

STEP = 1e-4             # s, for everything but the next two
SLOPE_STEP = 2e-6       # a block that slides fast hops a little, and more with longer steps
BALL_STEP = 5e-7        # the contact lasts 1 ms, and begins and ends on a whole step

# How hard friction works against slip, 1/s. Strong, and a fast block hops. Weak, and a slow one stops too late.
FAST, STOPPING = 300, 1000


def rows(xml, dt, qpos=None, qvel=None):
    """Yield time, positions and speeds after every step."""
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    if qpos is not None:
        d.qpos[:] = qpos
    if qvel is not None:
        d.qvel[:] = qvel
    mujoco.mj_forward(m, d)
    while True:
        yield d.time, d.qpos.copy(), d.qvel.copy()
        mujoco.mj_step(m, d)


def crossing(t0, a0, t1, a1):
    """When a straight line between two readings passes zero."""
    return t0 + (t1 - t0) * a0 / (a0 - a1)


def pendulum(c, start, drag, dt):
    mass = c.rod_m + c.ball_m
    centre = (c.rod_m * c.rod_l / 2 + c.ball_m * c.ball_at) / mass
    about_centre = e.inertia(c) - mass * centre**2
    xml = f"""<mujoco>{OPTION.format(dt=dt, gx=0, gz=-e.G, noslip=0, tol=0)}
      <worldbody><body><joint type="hinge" axis="0 1 0" frictionloss="{drag}"/>
      <inertial pos="0 0 {-centre}" mass="{mass}" diaginertia="{about_centre} {about_centre} 1e-6"/></body></worldbody></mujoco>"""
    turns, fastest, last = [], 0.0, None
    for t, q, v in rows(xml, dt, qpos=[start]):
        fastest = max(fastest, abs(v[0]))
        if last and last[2] * v[0] < 0:
            when = crossing(last[0], last[2], t, v[0])
            turns.append((when, last[1] + (q[0] - last[1]) * (when - last[0]) / (t - last[0])))
        last = (t, q[0], v[0])
        if len(turns) == (3 if drag else 2) or t > 10:
            return turns, fastest


def block(slope, friction, speed, dt, grip=STOPPING, noslip=0, shipped=False):
    """A 5 cm cube on a floor. The slope is made by tilting gravity, which is the same thing."""
    contact = "" if shipped else f'solref="0.002 1" solreffriction="-1 {-grip}" solimp="0.9999 0.9999 0.001"'
    xml = f"""<mujoco>{OPTION.format(dt=dt, gx=e.G * math.sin(slope), gz=-e.G * math.cos(slope), noslip=noslip, tol=1e-8 if shipped else 0)}
      <worldbody><geom name="floor" type="plane" size="20 20 1" contype="0" conaffinity="0"/>
      <body pos="0 0 0.025"><freejoint/><geom name="block" type="box" size="0.025 0.025 0.025" mass="0.1" contype="0" conaffinity="0"/>
      </body></worldbody><contact><pair geom1="floor" geom2="block" condim="3" friction="{friction} {friction} 0 0 0" {contact}/></contact></mujoco>"""
    return rows(xml, dt, qvel=[speed, 0, 0, 0, 0, 0])


def ball(bounciness, height, dt):
    """MuJoCo has no bounciness, so the floor gets a spring and a damper that send the ball off with the right speed."""
    ratio = e.damping(bounciness)
    w = math.pi / e.CONTACT / math.sqrt(1 - ratio**2)
    contact = f'solref="{-w * w} {-2 * ratio * w}" solimp="0.9999 0.9999 0.001"'
    xml = f"""<mujoco>{OPTION.format(dt=dt, gx=0, gz=-e.G, noslip=0, tol=0)}
      <worldbody><geom type="plane" size="20 20 1" {contact}/>
      <body pos="0 0 {0.02 + height}"><freejoint/><geom type="sphere" size="0.02" mass="0.2" {contact}/></body></worldbody></mujoco>"""
    return rows(xml, dt)


def answers(c, share=1.0):
    a, dt = {}, STEP * share
    for deg in c.swings:
        turns, fastest = pendulum(c, math.radians(deg), 0, dt)
        a[f"pendulum {deg}°: period, s"] = turns[1][0]
        if deg == c.fast:
            a[f"pendulum {deg}°: speed at the bottom, rad/s"] = fastest
    for i, (_, angle) in enumerate(pendulum(c, math.radians(c.drag_from), c.drag, dt)[0], 1):
        a[f"pendulum with drag from {c.drag_from}°: turning point {i}, °"] = abs(math.degrees(angle))

    # Soft friction never quite stops a block. It counts as stopped below a thousandth of its first speed.
    for t, q, v in block(0, c.flat_mu, c.flat_v, dt):
        if v[0] < c.flat_v / 1000 or t > 5:
            a["flat slide: distance, m"], a["flat slide: time, s"] = q[0], t
            break

    last = None
    for t, q, v in block(math.radians(c.slope), c.slope_mu, 0, SLOPE_STEP * share, FAST):
        if q[0] >= c.slope_l or t > 5:
            when = crossing(last[0], last[1] - c.slope_l, t, q[0] - c.slope_l)
            a[f"{c.slope}° slope: time for {c.slope_l:g} m, s"] = when
            a[f"{c.slope}° slope: speed after {c.slope_l:g} m, m/s"] = last[2] + (v[0] - last[2]) * (when - last[0]) / (t - last[0])
            break
        last = (t, q[0], v[0])

    landings, top, last = 0, 0.0, None
    for t, q, v in ball(c.bounciness, c.drop, BALL_STEP * share):
        h = q[2] - 0.02
        if last and last[1] > 0 >= h:
            if landings:
                a[f"bounce {landings}: height afterwards, m"] = top
            landings, top = landings + 1, 0.0
            if landings == 4 or t > 5:
                break
            a[f"bounce {landings}: moment it lands, s"] = crossing(last[0], last[1], t, h)
        top = max(top, h)
        last = (t, h)
    return a


def creep(c, dt, noslip, shipped):
    first = None
    for t, q, v in block(math.radians(c.hold), c.hold_mu, 0, dt, noslip=noslip, shipped=shipped):
        first = q[0] if first is None else first
        if t >= e.HOLD_T:
            return (q[0] - first) * 1000


if __name__ == "__main__":
    for k, v in answers(e.ROUNDS[int(sys.argv[1])], float(sys.argv[2])).items():
        print(f"{k}\t{v}")
