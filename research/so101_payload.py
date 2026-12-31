"""What an SO-101 can hold with its gripper level, worked out from the arm's published model. Needs numpy.

    curl -LO https://raw.githubusercontent.com/TheRobotStudio/SO-ARM100/main/Simulation/SO101/so101_new_calib.urdf
    python so101_payload.py so101_new_calib.urdf

For every pose with a level gripper it adds up the turning force of gravity on the shoulder, elbow and wrist, and gives what
is left of each servo's limit to the load. Printed is the best pose for each reach. Only weight counts: not grip, bending,
play or movement. Computed, not measured.
"""
import sys
import xml.etree.ElementTree as ET

import numpy as np

G = np.array([0, 0, -9.81])
LIFTERS = ("shoulder_lift", "elbow_flex", "wrist_flex")
# Turning force in N·m. The seller of the 12 V servo gives 10 kg·cm rated and 30 stalled; we call half of that a short lift.
# The 7.4 V servo has 16.5 kg·cm at 6 V, which we scale to the 5 V supply (a guess) and halve.
LIMITS = {"7.4 V servo on 5 V, short lift": 0.68, "12 V servo, held for long": 0.98, "12 V servo, short lift": 1.47}


def turn(axis, angle):
    k = np.cross(np.eye(3), axis / np.linalg.norm(axis))          # k @ v is axis × v
    return np.eye(3) + np.sin(angle) * k + (1 - np.cos(angle)) * k @ k


def numbers(element, key, default="0 0 0"):
    return np.array([float(x) for x in (element.get(key) if element is not None else None or default).split()])


def frame(element):
    """Position and rotation of an <origin>."""
    o = element.find("origin")
    r, p, y = numbers(o, "rpy") if o is not None and o.get("rpy") else np.zeros(3)
    ex, ey, ez = np.eye(3)
    return (numbers(o, "xyz") if o is not None and o.get("xyz") else np.zeros(3)), turn(ez, y) @ turn(ey, p) @ turn(ex, r)


class Arm:
    ahead = None

    def __init__(self, path):
        root = ET.parse(path).getroot()
        self.mass = {l.get("name"): (float(l.find("inertial/mass").get("value")), frame(l.find("inertial"))[0]) for l in root.findall("link") if l.find("inertial") is not None}
        self.joints = [(j.get("name"), j.find("parent").get("link"), j.find("child").get("link"), *frame(j),
                        numbers(j.find("axis"), "xyz") if j.get("type") != "fixed" else None) for j in root.findall("joint")]
        links, joints = self.pose({})
        self.ahead = (links["gripper_frame_link"][0] - joints["shoulder_pan"][0]) * [1, 1, 0]
        self.limits = {j.get("name"): (float(j.find("limit").get("lower")), float(j.find("limit").get("upper"))) for j in root.findall("joint") if j.find("limit") is not None}

    def pose(self, angles):
        """Places of all links, and of the joints that lift, with everything each of them carries."""
        kids = {}
        for j in self.joints:
            kids.setdefault(j[1], []).append(j)
        start = ({j[1] for j in self.joints} - {j[2] for j in self.joints}).pop()
        links, joints = {start: (np.zeros(3), np.eye(3))}, {}

        def walk(link):
            carried = [link]
            for name, _, child, xyz, rot, axis in kids.get(link, []):
                p, r = links[link]
                here, r = p + r @ xyz, r @ rot
                world_axis = None if axis is None else r @ axis
                links[child] = here, r if axis is None else r @ turn(axis, angles.get(name, 0))
                below = walk(child)
                joints[name] = here, world_axis, below
                carried += below
            return carried
        walk(start)
        return links, joints

    def loads(self, angles):
        """Reach, tilt of the gripper, height, and for each lifting joint: turning force of the arm, and per kg of load."""
        links, joints = self.pose(angles)
        tip, wrist = links["gripper_frame_link"][0], joints["wrist_roll"][0]
        out = {}
        for n in LIFTERS:
            at, axis, below = joints[n]
            own = sum(np.cross(links[l][0] + links[l][1] @ self.mass[l][1] - at, self.mass[l][0] * G) @ axis for l in below if l in self.mass)
            out[n] = own, np.cross(tip - at, G) @ axis
        ahead = np.cross(joints["shoulder_lift"][1], [0, 0, 1])      # level, and in the plane the arm moves in
        ahead *= np.sign(self.ahead @ ahead) if self.ahead is not None else 1
        tilt = np.arctan2((tip - wrist)[2], (tip - wrist) @ ahead)
        return (tip - joints["shoulder_pan"][0]) @ ahead, tilt, tip[2], out


if __name__ == "__main__":
    arm = Arm(sys.argv[1])
    best = {}
    for a in np.linspace(*arm.limits["shoulder_lift"], 150):
        for b in np.linspace(*arm.limits["elbow_flex"], 150):
            # Turning the wrist by one degree tilts the gripper by one degree, so one look tells how to level it.
            tilt = arm.loads({"shoulder_lift": a, "elbow_flex": b})[1]
            for c in (tilt, -tilt):
                if not arm.limits["wrist_flex"][0] <= c <= arm.limits["wrist_flex"][1]:
                    continue
                reach, tilt_now, height, loads = arm.loads({"shoulder_lift": a, "elbow_flex": b, "wrist_flex": c})
                near = round(reach / 0.05) * 5
                if abs(tilt_now) > 0.02 or height < 0 or abs(reach * 100 - near) > 0.5:
                    continue
                for name, limit in LIMITS.items():
                    grams = 1000 * min((limit - np.sign(kg) * own) / abs(kg) for own, kg in loads.values() if abs(kg) > 1e-6)
                    best[name, near] = max(best.get((name, near), 0), grams)
    print("| Reach, gripper level | " + " | ".join(LIMITS) + " |\n|" + "---|" * (len(LIMITS) + 1))
    for near in (20, 25, 30, 35, 40, 45):
        print(f"| {near} cm | " + " | ".join(f"{best.get((n, near), 0):.0f} g" for n in LIMITS) + " |")
