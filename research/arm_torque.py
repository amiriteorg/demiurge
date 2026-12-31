"""What can a bought arm really hold? Computed from its maker's own model.

    python3 research/arm_torque.py

Reads the published models (URDF) of Seeed's two reBot arms and prints the torque that weight puts on the shoulder and the
elbow, against what the motors are rated for. Needs only the standard library and a network connection.
Everything it prints is computed. The heat test it is compared with was measured by the maker.
"""

import math
import urllib.request
import xml.etree.ElementTree as ElementTree

COMMIT = "a5dc7d8b2c822d90ede0bb0dd4796822a998216d"
MODEL = "https://raw.githubusercontent.com/Seeed-Projects/reBot-DevArm/" + COMMIT + "/Rebot_Arm_description/{0}/urdf/ReBot_Arm_{0}.urdf"
G = 9.81

# name: (which way its joints turn, link at the hand, motor's rated torque, motor's peak torque, loads to try)
ARMS = {
    "DM": (-1, "end_link", 9.0, 27.0, (0.0, 1.5)),
    "RS": (+1, "gripper_end", 11.0, 36.0, (0.0, 2.0, 2.5, 3.0)),
}


def multiply(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def move(place, turn, offset):
    return [p + sum(turn[i][k] * offset[k] for k in range(3)) for i, p in enumerate(place)]


def rotation(axis, angle):
    length = math.sqrt(sum(a * a for a in axis))
    x, y, z = (a / length for a in axis)
    c, s, d = math.cos(angle), math.sin(angle), 1 - math.cos(angle)
    return [
        [c + x * x * d, x * y * d - z * s, x * z * d + y * s],
        [y * x * d + z * s, c + y * y * d, y * z * d - x * s],
        [z * x * d - y * s, z * y * d + x * s, c + z * z * d],
    ]


def tilt(roll, pitch, yaw):
    return multiply(rotation((0, 0, 1), yaw), multiply(rotation((0, 1, 0), pitch), rotation((1, 0, 0), roll)))


def numbers(text):
    return [float(part) for part in (text or "0 0 0").split()]


class Arm:
    def __init__(self, name):
        self.sign, self.hand, self.rated, self.peak, self.loads = ARMS[name]
        with urllib.request.urlopen(MODEL.format(name), timeout=30) as answer:
            root = ElementTree.fromstring(answer.read())
        self.links = {
            link.get("name"): (float(link.find("inertial/mass").get("value")), numbers(link.find("inertial/origin").get("xyz")))
            for link in root.findall("link")
            if link.find("inertial") is not None
        }
        self.joints = root.findall("joint")

    def place(self, angles):
        """Where every joint, and every link's centre of mass, is for these angles."""
        frames = {"base_link": ([0.0, 0.0, 0.0], [[1, 0, 0], [0, 1, 0], [0, 0, 1]])}
        joints = {}
        for joint in self.joints:
            place, turn = frames[joint.find("parent").get("link")]
            origin = joint.find("origin")
            place = move(place, turn, numbers(origin.get("xyz")))
            turn = multiply(turn, tilt(*numbers(origin.get("rpy") if origin.get("rpy") != "None" else None)))
            if joint.get("name") in angles:
                turn = multiply(turn, rotation(numbers(joint.find("axis").get("xyz")), angles[joint.get("name")]))
            joints[joint.get("name")] = place
            frames[joint.find("child").get("link")] = (place, turn)
        centres = {name: (mass, move(*frames[name], centre)) for name, (mass, centre) in self.links.items()}
        return joints, centres, frames[self.hand][0]

    def torques(self, angles, load):
        """Torque from weight on the shoulder and the elbow, in N·m, with the load between the fingers."""
        joints, centres, hand = self.place(angles)
        result = []
        for joint, before in (("joint2", {"base_link", "link1"}), ("joint3", {"base_link", "link1", "link2"})):
            x = joints[joint][0]
            arm = sum(mass * (centre[0] - x) for name, (mass, centre) in centres.items() if name not in before)
            result.append(G * (arm + load * (hand[0] - x)))
        return result

    def reach(self, angles):
        joints, _, hand = self.place(angles)
        return hand[0] - joints["joint2"][0]

    def pose(self, bend, elbow_up):
        """Upper arm tilted by `bend`, forearm tilted back by as much, hand level."""
        turn = -bend if elbow_up else bend
        return {
            "joint2": self.sign * (math.pi + turn),
            "joint3": self.sign * (math.pi + 2 * turn),
            "joint4": self.sign * -turn,
        }


def main():
    for name in ARMS:
        arm = Arm(name)
        straight = arm.pose(0.0, True)
        full = arm.reach(straight)
        print(f"\nreBot B601-{name}: {full:.3f} m from shoulder to hand. Shoulder motor: {arm.rated:.0f} N·m rated, {arm.peak:.0f} peak")
        print("  load     stretched out        at 70 % of the reach")
        print("           shoulder  elbow      shoulder       elbow")
        bent = []
        for elbow_up in (True, False):
            low, high = 0.0, 1.5
            for _ in range(50):
                middle = (low + high) / 2
                low, high = (middle, high) if arm.reach(arm.pose(middle, elbow_up)) > 0.7 * full else (low, middle)
            bent.append(arm.pose(low, elbow_up))
        for load in arm.loads:
            shoulder, elbow = arm.torques(straight, load)
            pairs = [arm.torques(pose, load) for pose in bent]
            shoulders, elbows = sorted(p[0] for p in pairs), sorted(p[1] for p in pairs)
            print(
                f"  {load:3.1f} kg   {shoulder:5.1f}    {elbow:5.1f}      {shoulders[0]:4.1f} to {shoulders[1]:4.1f}   {elbows[0]:4.1f} to {elbows[1]:4.1f}"
                f"    shoulder at {shoulder / arm.rated:.1f} x rated stretched, {shoulders[0] / arm.rated:.1f} to {shoulders[1] / arm.rated:.1f} bent"
            )
    print("\nMeasured by the maker, DM arm, holding 1.5 kg until the shoulder motor got too hot:")
    print("  stretched out 3 minutes, at 70 % of the reach 18 minutes")


if __name__ == "__main__":
    main()
