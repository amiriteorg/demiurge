"""Rung 0 in MuJoCo, the second engine. Prints "name<tab>value" lines, like ours.

Usage: python mujoco_engine.py STEP_IN_SECONDS
"""
import math
import sys

import mujoco
import numpy as np

import exact as e

OPTION = '<option timestep="{dt}" gravity="{gx} 0 {gz}" integrator="RK4" cone="elliptic" noslip_iterations="{noslip}"/>'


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


def pendulum(start, drag, dt):
    centre = (e.ROD_M * e.ROD_L / 2 + e.BALL_M * e.BALL_AT) / (e.ROD_M + e.BALL_M)
    mass = e.ROD_M + e.BALL_M
    about_centre = e.INERTIA - mass * centre**2
    xml = f"""<mujoco>{OPTION.format(dt=dt, gx=0, gz=-e.G, noslip=0)}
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


def block(slope, friction, speed, dt, noslip=0, shipped=False):
    """A 5 cm cube on a floor. The slope is made by tilting gravity, which is the same thing."""
    contact = "" if shipped else 'solref="0.002 1" solimp="0.9999 0.9999 0.001"'
    xml = f"""<mujoco>{OPTION.format(dt=dt, gx=e.G * math.sin(slope), gz=-e.G * math.cos(slope), noslip=noslip)}
      <worldbody><geom type="plane" size="20 20 1" friction="{friction} 0 0" {contact}/>
      <body pos="0 0 0.025"><freejoint/><geom type="box" size="0.025 0.025 0.025" mass="0.1" friction="{friction} 0 0" {contact}/>
      </body></worldbody></mujoco>"""
    return rows(xml, dt, qvel=[speed, 0, 0, 0, 0, 0])


def ball(bounciness, height, dt):
    """MuJoCo has no bounciness. This is the spring and damper that PREDICTION.md derives for it."""
    ratio = -math.log(bounciness) / math.hypot(math.pi, math.log(bounciness))
    w = math.pi / 0.002 / math.sqrt(1 - ratio**2)          # half a swing of the spring lasts 2 ms
    contact = f'solref="{-w * w} {-2 * ratio * w}" solimp="0.9999 0.9999 0.001"'
    xml = f"""<mujoco>{OPTION.format(dt=dt, gx=0, gz=-e.G, noslip=0)}
      <worldbody><geom type="plane" size="20 20 1" {contact}/>
      <body pos="0 0 {0.02 + height}"><freejoint/><geom type="sphere" size="0.02" mass="0.2" {contact}/></body></worldbody></mujoco>"""
    return rows(xml, dt)


def answers(dt):
    a = {}
    for deg in (10, 90, 170):
        turns, fastest = pendulum(math.radians(deg), 0, dt)
        a[f"pendulum {deg}°: period, s"] = turns[1][0]
        if deg == 90:
            a["pendulum 90°: speed at the bottom, rad/s"] = fastest
    for i, (_, angle) in enumerate(pendulum(math.radians(60), e.HINGE_DRAG, dt)[0], 1):
        a[f"pendulum with drag from 60°: turning point {i}, °"] = abs(math.degrees(angle))

    # Soft friction never quite stops a block. It counts as stopped below a thousandth of its first speed.
    for t, q, v in block(0, e.FLAT_MU, e.FLAT_V, dt):
        if v[0] < e.FLAT_V / 1000 or t > 5:
            a["flat slide: distance, m"], a["flat slide: time, s"] = q[0], t
            break

    last = None
    for t, q, v in block(e.SLOPE, e.SLOPE_MU, 0, dt):
        if q[0] >= e.SLOPE_L or t > 5:
            when = crossing(last[0], last[1] - e.SLOPE_L, t, q[0] - e.SLOPE_L)
            a["30° slope: time for 1 m, s"] = when
            a["30° slope: speed after 1 m, m/s"] = last[2] + (v[0] - last[2]) * (when - last[0]) / (t - last[0])
            break
        last = (t, q[0], v[0])

    landings, top, last = 0, 0.0, None
    for t, q, v in ball(e.DROP_E, e.DROP_H, dt):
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


def creep(dt, noslip, shipped):
    first = None
    for t, q, v in block(e.HOLD, e.HOLD_MU, 0, dt, noslip, shipped):
        first = q[0] if first is None else first
        if t >= e.HOLD_T:
            return (q[0] - first) * 1000


if __name__ == "__main__":
    dt = float(sys.argv[1])
    for k, v in answers(dt).items():
        print(f"{k}\t{v}")
