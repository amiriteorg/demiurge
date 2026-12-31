"""The two robots behind one set of handles, so that every test treats them alike. Simulated only.

York Kang's robot (github.com/york1to/mmpga, MIT, commit a76ec81) isn't copied here. Clone it and say where it is: MMPGA=/path/to/mmpga
"""

import os
import re
import sys
from math import atan2, cos, pi, sin
from pathlib import Path

import mujoco
import numpy as np

import design as D

SIDES = ("left", "right")
G = 9.81


def with_load(text, loads):
    """A weight exactly in the middle of a grip: {side: kg}."""
    for s, kg in loads.items():
        text = re.sub(rf'(<site name="{s}-grip" pos="([^"]*)"[^>]*/>)', rf'\1<geom name="{s}-load" type="sphere" size=".02" pos="\2" mass="{kg}" contype="0" conaffinity="0" rgba=".8 .3 .2 1"/>', text)
    return text


class Common:
    quick = False  # True: a new pose isn't worked out at once, because the caller does it (reach.py)

    def start(self, text, half):
        self.m = m = mujoco.MjModel.from_xml_string(text)
        self.d = mujoco.MjData(m)
        m.opt.noslip_iterations = 3  # as York's own code does: without it things creep out of any grip
        if half:
            m.opt.timestep /= 2
        self.dt = m.opt.timestep
        self.base = m.body(self.root).id
        self.free = m.jnt_qposadr[m.body_jntadr[self.base]]
        self.mine = np.array([m.body_rootid[i] == self.base for i in range(m.nbody)])
        self.v = np.zeros(3)
        self.limp = False
        self.act = {m.actuator(i).name: i for i in range(m.nu)}
        self.wheel_geoms = [g for g in range(m.ngeom) if self.mine[m.geom_bodyid[g]] and m.body(m.geom_bodyid[g]).name.endswith("-wheel") and m.geom_type[g] in (4, 5) and m.geom_contype[g]]

    def adr(self, joint):
        return self.m.joint(joint).qposadr[0]

    def grip(self, s):
        return self.d.site(f"{s}-grip").xpos.copy()

    def lean(self):
        return float(np.degrees(np.arccos(np.clip(self.d.xmat[self.base][8], -1, 1))))

    def at(self):
        q = self.d.qpos[self.free : self.free + 7]
        return np.array([q[0], q[1], 2 * atan2(q[6], q[3])])

    def place(self, x, y, yaw):
        self.d.qpos[self.free : self.free + 7] = x, y, 0.0, cos(yaw / 2), 0, 0, sin(yaw / 2)

    def on_wheels(self):
        """How hard each wheel presses on what is below it, N."""
        out, f = dict.fromkeys(self.wheel_geoms, 0.0), np.zeros(6)
        for i, c in enumerate(self.d.contact[: self.d.ncon]):
            for g in c.geom:
                if g in out:
                    mujoco.mj_contactForce(self.m, self.d, i, f)
                    out[g] += abs(f[0] * c.frame[2])
        return np.array(list(out.values()))

    def run(self, secs, v=(0, 0, 0), haste=0.6, each=None):
        for _ in range(round(secs / self.dt)):
            self.step(v, haste)
            if each:
                each(self)

    def touches(self, skip=(), deep=-0.003):
        """What the robot touches now, itself included; the floor under the wheels doesn't count. skip: bodies that may be touched. Up to 3 mm of overlap
        is let pass, as in York's own planner: his folded arm brushes his mast by 0.8 mm."""
        m, d = self.m, self.d
        for c in d.contact[: d.ncon]:
            if c.dist > deep:
                continue
            a, b = m.geom_bodyid[c.geom]
            if not (self.mine[a] or self.mine[b]) or a in skip or b in skip:
                continue
            if c.geom[0] in self.wheel_geoms or c.geom[1] in self.wheel_geoms:
                continue
            return m.body(a).name, m.body(b).name
        return None

    def still(self, s):
        """Standing still: what weight asks of every joint of an arm and of its lift, as {joint: N·m or N}, for the joints as they are in d."""
        m, d = self.m, self.d
        d.qvel[:] = 0
        mujoco.mj_kinematics(m, d), mujoco.mj_comPos(m, d), mujoco.mj_crb(m, d), mujoco.mj_comVel(m, d), mujoco.mj_rne(m, d, 0, d.qfrc_bias)
        return {j: float(d.qfrc_bias[m.joint(name).dofadr[0]]) for j, name in self.joints(s).items()}


class Ours(Common):
    name, root = "ours", "own-robot"
    front = D.BASE["half"]
    shoulder = {s: np.array([D.SHOULDER["x"], o * D.SHOULDER["y"]]) for s, o in D.SIDES.items()}
    folded = D.FOLDED
    open_to = 2 * D.OPEN

    def __init__(self, world="", half=False, loads={}, floor=True, text=None):
        self.start(text or with_load(D.text(world, floor), loads), half)
        m = self.m
        self.want = {}
        self.spots = ("front-left", "front-right", "rear-left", "rear-right")
        self.steer_q = [self.adr(f"{k}-steer") for k in self.spots]
        self.arm_act = np.array([self.act[f"{s}-{k}"] for s in SIDES for k in ("lift", *D.JOINTS)])
        self.arm_dof = m.jnt_dofadr[m.actuator_trnid[self.arm_act, 0]]
        self.rate = np.array([D.SPEED[k] for _ in SIDES for k in ("lift", *D.JOINTS)])
        self.now = np.zeros(len(self.arm_act))
        self.goal = self.now.copy()
        self.jaw = {s: 0.03 for s in SIDES}
        self.jaw_now = dict(self.jaw)
        for s in SIDES:
            self.d.ctrl[self.act[f"{s}-balancer"]] = D.BALANCE
        self.pose(self.folded, now=True)

    def joints(self, s):
        return {k: f"{s}-{k}" for k in ("lift", *D.JOINTS)}

    def values(self, s, way):
        lift, q = way
        return np.r_[lift - D.LIFT["low"], q]

    def pose(self, ways, now=False):
        """ways: {side: (lift, joints)}; now: be there at once."""
        for s, way in ways.items():
            k = slice(0, 6) if s == "left" else slice(6, 12)
            self.goal[k] = self.values(s, way)
        if now:
            self.now[:] = self.goal
            self.d.qpos[self.m.jnt_qposadr[self.m.actuator_trnid[self.arm_act, 0]]] = self.goal
            for s in SIDES:
                self.jaw_now[s] = self.jaw[s]
                for f in "ab":
                    self.d.qpos[self.adr(f"{s}-finger-{f}")] = self.jaw[s]
            if not self.quick:
                mujoco.mj_forward(self.m, self.d)

    def arrived(self):
        return np.abs(self.now - self.goal).max() < 1e-6

    def step(self, v=(0, 0, 0), haste=0.6):
        m, d, dt = self.m, self.d, self.dt
        if not self.limp:
            self.v += np.clip(np.array(v, float) - self.v, -haste * dt, haste * dt) * (1, 1, 1)
            turn, roll = D.wheels(*self.v, d.qpos[self.steer_q])
            for k, a, w in zip(self.spots, turn, roll):
                d.ctrl[self.act[f"{k}-steer"]], d.ctrl[self.act[f"{k}-wheel"]] = a, w
            self.now += np.clip(self.goal - self.now, -self.rate * dt, self.rate * dt)
            bias = d.qfrc_bias[self.arm_dof].copy()
            bias[[0, 6]] -= D.BALANCE
            d.ctrl[self.arm_act] = self.now + bias / m.actuator_gainprm[self.arm_act, 0]  # the motors carry the known weight, as far as their limits go
            for s in SIDES:
                self.jaw_now[s] += np.clip(self.jaw[s] - self.jaw_now[s], -D.JAW_SPEED * dt, D.JAW_SPEED * dt)
                d.ctrl[self.act[f"{s}-finger-a"]] = d.ctrl[self.act[f"{s}-finger-b"]] = self.jaw_now[s]
        elif d.time - self.cut > 0.030:  # the brake has closed
            for s in SIDES:
                m.dof_frictionloss[m.joint(f"{s}-lift").dofadr[0]] = D.BRAKE
        mujoco.mj_step(m, d)

    def power_off(self, shorted=False):
        """Motors limp. The balancer still pulls, the worm and the screw can't be pushed back, the brake needs 30 ms."""
        m = self.m
        self.limp, self.cut = True, self.d.time
        for name, a in self.act.items():
            if "balancer" in name or "bend" in name or "finger" in name:
                continue  # the worm and the screw stay where they are, so what was bent stays bent: the stiffness of their position loop stands for that of the metal
            m.actuator_gainprm[a, 0] = 0
            m.actuator_biasprm[a, :3] = 0
        # frictionloss on the lift from its start is the balancer's, the belt's and the blocks' (a guess)

    def shares(self, s):
        """How much of what each motor holds standing still without a time limit an arm uses."""
        t = self.still(s)
        out = {}
        for k, need in t.items():
            if k == "lift":
                out[k] = (abs(need - D.BALANCE) + D.LIFT["drag"]) * D.LIFT["pulley"] / D.MOTORS["EL05"]["still"]
            elif k == "bend":
                out[k] = 0.0  # the worm locks; while it turns the motor gives the next line
                out["bend, moving"] = abs(need) / D.WORM["ratio"] / D.WORM["good"] / D.MOTORS["EL05"]["turning"]
            else:
                out[k] = abs(need) / D.MOTORS[D.JOINTS[k]["motor"]]["still"]
        return out

    def ways(self, s, p, R, kind=0):
        """Every way to have the middle of the grip at p, in the robot's own frame, with the hand turned as R (x: the way it points, y: from jaw to jaw).
        kind 3 and 4 are the suction ports in the tip and in the edge of the shut jaws, as with York's hand: p is where the lip touches, x of R the way out of it."""
        if kind:
            if s not in D.PORTS["hands"]:
                return []
            at, F = D.port_frame({3: "tip", 4: "edge"}[kind])
            R = R @ F.T
            p = np.array(p) - R @ (at - (D.GRIP, 0, 0))
        d = R[:, 0]
        bend = float(np.arcsin(np.clip(d[2], -1, 1)))
        out = []
        if abs(d[2]) > 0.9995:  # straight down or up: any heading will do
            headings = np.linspace(-pi, pi, 8, endpoint=False)
        else:
            headings = [atan2(d[1], d[0])]
        for h in headings:
            y0 = np.array([-sin(h), cos(h), 0])
            z0 = np.cross(d, y0)
            roll = atan2(R[:, 1] @ z0, R[:, 1] @ y0)
            for turned in (roll,) if kind else (roll, roll - pi, roll + pi):  # two jaws: half a turn is the same grip
                if abs(turned) <= D.JOINTS["roll"]["range"][1]:
                    out += D.IK(s, p, h, bend, turned)
        return out

    def hold(self, s, force=60.0):
        """Close on what is between the jaws and press."""
        self.jaw[s] = -0.02
        for f in "ab":
            self.m.actuator_forcerange[self.act[f"{s}-finger-{f}"]] = -force, force


class Yorks(Common):
    name, root = "york", "robot"

    def __init__(self, world="", half=False, loads={}, floor=True, text=None):
        self.R, self.H = yorks()
        R = self.R
        if text is None:
            ground = '<geom type="plane" size="0 0 1" contype="2" conaffinity="0" friction=".8"/>' if floor else ""
            text = with_load(R.text().replace("<worldbody>", "<worldbody>" + ground + world), loads)
        self.start(text, half)
        m, d = self.m, self.d
        self.front = R.BASE["long"] / 2
        self.shoulder = {s: np.array([R.MOUNT["ahead"], (1 if s == "left" else -1) * R.MOUNT["out"]]) for s in SIDES}
        self.spots = ("front-left", "front-right", "rear-left", "rear-right")
        self.own = R.carriers(m)
        self.names = [m.actuator(a).name for a in self.own[1]]
        self.rate = np.array([R.LIFT["speed"] if k == "lift" else R.SPEED for k in self.names])
        self.hands = {s: self.H.Hand(m, d, s) for s in SIDES}
        for h in self.hands.values():
            h.now = h.goal = 0.06
        self.steer_q = [self.adr(f"{k}-wheel-turn") for k in self.spots]
        self.burden = np.zeros(m.nv)
        self.goal = np.zeros(len(self.names))
        self.now = self.goal.copy()
        self.folded = {s: (R.LIFT["low"] + 0.2, np.array(R.POSES["Tucked"]) * (1 if s == "left" else R.MIRROR)) for s in SIDES}
        self.open_to = 2 * self.H.OPEN
        self.pose(self.folded, now=True)

    def joints(self, s):
        return {"lift": "lift", **{k: f"{s}-{k}" for k in self.R.JOINTS}}

    def pose(self, ways, now=False):
        for s, (lift, q) in ways.items():
            self.goal[0] = lift - self.R.LIFT["low"]
            k = 1 if s == "left" else 7
            self.goal[k : k + 6] = q
        if now:
            self.now[:] = self.goal
            self.d.qpos[self.m.jnt_qposadr[self.m.actuator_trnid[self.own[1], 0]]] = self.goal
            for h in self.hands.values():
                self.d.qpos[h.q] = h.joints(h.now)
            if not self.quick:
                mujoco.mj_forward(self.m, self.d)

    def arrived(self):
        return np.abs(self.now - self.goal).max() < 1e-6

    def step(self, v=(0, 0, 0), haste=0.6):
        m, d, dt, R = self.m, self.d, self.dt, self.R
        if not self.limp:
            self.v += np.clip(np.array(v, float) - self.v, -haste * dt, haste * dt)
            turn, roll = R.wheels(*self.v, d.qpos[self.steer_q])
            for k, a, w in zip(self.spots, turn, roll):
                d.ctrl[self.act[f"{k}-wheel-turn"]], d.ctrl[self.act[f"{k}-wheel"]] = a, w
            self.now += np.clip(self.goal - self.now, -self.rate * dt, self.rate * dt)
            d.ctrl[self.own[1]] = self.now
            R.own_weight(m, d, *self.own, self.burden[self.own[0]])
            for h in self.hands.values():
                h.step(m, d, 0.15 * dt)
        else:
            up = np.zeros(m.nv)
            up[m.joint("lift").dofadr[0]] = 220.0  # its springs, 2 x 110 N by its parts list
            d.qfrc_applied[:] = up
        mujoco.mj_step(m, d)

    def power_off(self, shorted=False):
        m, R = self.m, self.R
        self.limp, self.cut = True, self.d.time
        m.actuator_gainprm[:, 0] = 0
        m.actuator_biasprm[:, :3] = 0
        kinds = dict(yaw="RS04", shoulder="RS04", elbow="RS03", wrist="RS06", bend="RS06", turn="RS02")
        # drag with perfectly shorted windings, N·m for each rad/s: 3 x (volts for each rad/s)² / ohms. Volts from the manuals; ohms guessed from the fall of
        # the torque curves (0.15 for all, lower than any we worked out, so it brakes better than the real motor)
        volts = {k: v / 3**0.5 * 9 * 60 / (2 * pi) / 1000 for k, v in dict(RS04=16.9, RS03=17.0, RS06=7.6, RS02=9.6 * 7.75 / 9).items()}
        for s in SIDES:
            for k, motor in kinds.items():
                i = m.joint(f"{s}-{k}").dofadr[0]
                m.dof_frictionloss[i] = D.MOTORS[motor]["drag"]
                if shorted:
                    m.dof_damping[i] += 3 * volts[motor] ** 2 / 0.15
            for f in "ab":
                m.dof_frictionloss[m.joint(f"{s}-finger-{f}").dofadr[0]] = 0.13 / 0.012  # a small RobStride on a pinion of 12 mm (guess)
        m.dof_frictionloss[m.joint("lift").dofadr[0]] = 8.0 + 5 * D.MOTORS["RS03"]["drag"] / 0.032  # rails, and its motor through 5 to 1 on a pulley of 32 mm (guess)

    def shares(self, s):
        t = self.still(s)
        kinds = dict(yaw="RS04", shoulder="RS04", elbow="RS03", wrist="RS06", bend="RS06", turn="RS02")
        out = {k: abs(t[k]) / D.MOTORS[m]["still"] for k, m in kinds.items()}
        out["lift"] = abs(t["lift"] - 220.0) * 0.032 / 5 / D.MOTORS["RS03"]["still"]  # the pulley is a guess, the 5 to 1 is his
        return out

    def ways(self, s, p, R_hand, kind=0):
        """The same for York's arm, for lifts 6 cm apart. kind 1 to 5 are the grips of his suction cup, with p where the cup touches."""
        R = self.R
        o, S = R.seat(s)
        tip, Gr = self.H.grip(s, kind)
        lifts = np.arange(R.LIFT["low"], R.LIFT["high"] + 1e-9, 0.06)
        P = (np.array(p)[None] - np.c_[0 * lifts, 0 * lifts, lifts] - o) @ S
        out = []
        for turn in (np.eye(3), np.diag([1.0, -1.0, -1.0])) if kind == 0 else (np.eye(3),):
            RR = S.T @ (R_hand @ turn) @ Gr.T
            Q, ok = R.inverse(P, np.tile(RR, (len(P), 1, 1)), tip)
            out += [(lifts[i], Q[i, j]) for i, j in zip(*np.where(ok))]
        return out

    def hold(self, s, force=60.0):
        self.hands[s].goal = 0.0
        self.force = force

    def press(self, s):
        self.hands[s].press = self.force


def yorks():
    """His modules robot and hand, from the clone."""
    where = os.environ.get("MMPGA")
    if not where:
        raise SystemExit("say where York Kang's repository is: MMPGA=/path/to/mmpga (git clone https://github.com/york1to/mmpga, commit a76ec81)")
    if where not in sys.path:
        sys.path.append(where)
    import hand
    import robot

    return robot, hand
