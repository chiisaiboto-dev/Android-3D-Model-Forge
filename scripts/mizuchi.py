"""Mizuchi adult anime-inspired humanoid generator for Android 3D Model Forge.

Uses the shared generator's `material` and `part` helpers and the repository's
standard 17-bone humanoid rig. Character faces Blender -Y (glTF +Z front).
This is the first-pass base model; fan, fine fabric detail, and secondary
motion are intentionally left for later refinement.
"""
import math


HEIGHT = 1.72
SHOULDER_Z = 1.31
HIP_X = 0.115
REACH = 0.67


def bones():
    """Adult-proportion T-pose skeleton, compatible with the shared rig validator."""
    b = [
        ("root", (0, 0, 0), (0, 0, 0.12), None),
        ("pelvis", (0, 0, 0.82), (0, 0, 0.94), "root"),
        ("spine", (0, 0, 0.94), (0, 0, 1.30), "pelvis"),
        ("neck", (0, 0, 1.30), (0, 0, 1.40), "spine"),
        ("head", (0, 0, 1.40), (0, 0, HEIGHT), "neck"),
    ]
    for side, sign in (("L", 1), ("R", -1)):
        b += [
            (f"upper_arm.{side}", (0.17 * sign, 0, SHOULDER_Z),
             (0.36 * sign, 0, SHOULDER_Z), "spine"),
            (f"forearm.{side}", (0.36 * sign, 0, SHOULDER_Z),
             (0.54 * sign, 0, SHOULDER_Z), f"upper_arm.{side}"),
            (f"hand.{side}", (0.54 * sign, 0, SHOULDER_Z),
             (REACH * sign, 0, SHOULDER_Z), f"forearm.{side}"),
            (f"thigh.{side}", (HIP_X * sign, 0, 0.91),
             (HIP_X * sign, 0, 0.48), "pelvis"),
            (f"shin.{side}", (HIP_X * sign, 0, 0.48),
             (HIP_X * sign, 0, 0.09), f"thigh.{side}"),
            (f"foot.{side}", (HIP_X * sign, 0, 0.09),
             (HIP_X * sign, -0.16, 0.035), f"shin.{side}"),
        ]
    return b


def build(a, material, part):
    """Build Mizuchi from smooth separate meshes, each assigned to a rig bone."""
    mats = {
        "skin": material("Mizuchi_Skin", a.skin or "#F2D1BE", 0.48),
        "hair": material("Mizuchi_Glossy_Black_Hair", a.hair or "#101014", 0.24),
        "black": material("Mizuchi_Black_Fabric", "#171319", 0.58),
        "crimson": material("Mizuchi_Deep_Crimson", "#741C32", 0.5),
        "gold": material("Mizuchi_Warm_Gold", "#C69A45", 0.32),
        "emerald": material("Mizuchi_Emerald_Eyes", "#087B55", 0.2),
        "white": material("Mizuchi_Eye_White", "#FFF4EC", 0.25),
        "mouth": material("Mizuchi_Mouth", "#71343B", 0.55),
        "fang": material("Mizuchi_Fangs", "#FFF8E8", 0.22),
        "shoe": material("Mizuchi_Shoes", "#171319", 0.4),
    }
    P = []

    def add(name, kind, size, loc, mat, bone, **kw):
        P.append(part(name, kind, size, loc, mat, bone, **kw))

    # Feet and legs: adult proportions, narrow ankles, gently shaped thighs.
    for side, sign in (("L", 1), ("R", -1)):
        add(f"Boot_{side}", "cube", (0.135, 0.245, 0.105),
            (HIP_X * sign, -0.045, 0.065), mats["shoe"], f"foot.{side}",
            bevel=0.035, subsurf=1)
        add(f"BootSole_{side}", "cube", (0.137, 0.24, 0.026),
            (HIP_X * sign, -0.045, 0.018), mats["gold"], f"foot.{side}",
            bevel=0.008, subsurf=1)
        add(f"LowerLeg_{side}", "cyl", (0.105, 0.105, 0.39),
            (HIP_X * sign, 0, 0.285), mats["skin"], f"shin.{side}",
            taper=0.82, bevel=0.025, subsurf=1)
        add(f"UpperLeg_{side}", "sphere", (0.255, 0.205, 0.47),
            (HIP_X * sign, 0, 0.705), mats["skin"], f"thigh.{side}",
            subsurf=1)
        # Deep-crimson skirt panels over the upper thighs.
        add(f"SkirtPanel_{side}", "sphere", (0.17, 0.205, 0.255),
            (0.105 * sign, -0.006, 0.91), mats["crimson"], "pelvis",
            subsurf=1)
        add(f"SkirtGoldTrim_{side}", "cyl", (0.17, 0.205, 0.018),
            (0.105 * sign, 0, 0.795), mats["gold"], "pelvis",
            bevel=0.008, subsurf=1)

    # Torso silhouette and fitted black/crimson Japanese-inspired fantasy outfit.
    add("WaistBody", "sphere", (0.30, 0.185, 0.20), (0, 0.015, 0.99),
        mats["skin"], "spine", subsurf=1)
    add("TorsoBody", "sphere", (0.365, 0.205, 0.34), (0, 0.012, 1.17),
        mats["skin"], "spine", subsurf=1)
    add("BlackBodice", "sphere", (0.375, 0.222, 0.335), (0, -0.004, 1.17),
        mats["black"], "spine", subsurf=1)
    add("CrimsonFrontPanel", "cube", (0.115, 0.025, 0.30), (0, -0.224, 1.17),
        mats["crimson"], "spine", bevel=0.035, subsurf=1)
    add("GoldObi", "cyl", (0.34, 0.225, 0.105), (0, 0, 0.99),
        mats["gold"], "pelvis", bevel=0.025, subsurf=1)
    add("ObiCrimsonInset", "cyl", (0.345, 0.23, 0.065), (0, -0.004, 1.0),
        mats["crimson"], "pelvis", bevel=0.018, subsurf=1)
    add("CollarGold", "cyl", (0.16, 0.145, 0.045), (0, 0, 1.355),
        mats["gold"], "neck", bevel=0.012, subsurf=1)
    add("CollarBlack", "cyl", (0.145, 0.135, 0.04), (0, -0.004, 1.37),
        mats["black"], "neck", bevel=0.01, subsurf=1)

    # Neck and head: smaller adult-anime head, not the oversized test-chibi head.
    add("Neck", "cyl", (0.105, 0.105, 0.13), (0, 0, 1.385),
        mats["skin"], "neck", bevel=0.018, subsurf=1)
    add("Head", "sphere", (0.285, 0.245, 0.335), (0, 0, 1.535),
        mats["skin"], "head", segments=40, subsurf=1)
    for side, sign in (("L", 1), ("R", -1)):
        add(f"Ear_{side}", "sphere", (0.052, 0.065, 0.085),
            (0.276 * sign, -0.005, 1.535), mats["skin"], "head", subsurf=1)
        add(f"EyeWhite_{side}", "sphere", (0.078, 0.034, 0.095),
            (0.105 * sign, -0.226, 1.555), mats["white"], "head", subsurf=1)
        add(f"EmeraldIris_{side}", "sphere", (0.043, 0.022, 0.061),
            (0.105 * sign, -0.253, 1.55), mats["emerald"], "head", subsurf=1)
        add(f"Pupil_{side}", "sphere", (0.019, 0.012, 0.039),
            (0.105 * sign, -0.271, 1.55), mats["black"], "head", subsurf=1)
        add(f"EyeGlint_{side}", "sphere", (0.012, 0.009, 0.015),
            (0.092 * sign, -0.281, 1.58), mats["white"], "head")
        add(f"Brow_{side}", "sphere", (0.082, 0.018, 0.018),
            (0.105 * sign, -0.225, 1.665), mats["hair"], "head")
    add("Nose", "sphere", (0.027, 0.027, 0.035), (0, -0.247, 1.505),
        mats["skin"], "head")
    add("Mouth", "sphere", (0.075, 0.018, 0.025), (0, -0.239, 1.445),
        mats["mouth"], "head")
    # Small visible upper fangs, subtle rather than exaggerated.
    add("Fang_L", "cone", (0.018, 0.016, 0.035), (-0.035, -0.258, 1.455),
        mats["fang"], "head")
    add("Fang_R", "cone", (0.018, 0.016, 0.035), (0.035, -0.258, 1.455),
        mats["fang"], "head")

    # Glossy black hair cap, side-swept bangs, ahoge, and long left side ponytail.
    add("HairCap", "sphere", (0.305, 0.263, 0.355), (0, 0.015, 1.59),
        mats["hair"], "head", cut=lambda c: c.z < -0.02 - 0.42 * c.y,
        solidify=0.018, subsurf=1, segments=40)
    add("Bang_L", "sphere", (0.19, 0.055, 0.105), (-0.105, -0.232, 1.685),
        mats["hair"], "head", rot=(0, 0, -12), subsurf=1)
    add("Bang_R", "sphere", (0.17, 0.055, 0.09), (0.095, -0.235, 1.69),
        mats["hair"], "head", rot=(0, 0, 10), subsurf=1)
    add("Ahoge", "cone", (0.045, 0.045, 0.17), (-0.015, -0.005, 1.91),
        mats["hair"], "head", rot=(0, -13, 5), subsurf=1)
    # Diagonal half-up braid: a curved row of dark braid beads crossing the crown.
    for i in range(7):
        t = i / 6.0
        x = -0.22 + 0.44 * t
        y = -0.105 + 0.035 * t
        z = 1.79 - 0.055 * t
        add(f"HalfUpBraid_{i}", "sphere", (0.055, 0.052, 0.045),
            (x, y, z), mats["hair"], "head", rot=(0, 0, 24), subsurf=1)
    # Long side ponytail falls behind the left shoulder; overlapping tapered locks.
    pony = [
        ((0.235, 0.095, 1.53), (0.15, 0.15, 0.29), (18, -20, -8)),
        ((0.285, 0.12, 1.31), (0.13, 0.14, 0.28), (12, -18, -8)),
        ((0.33, 0.105, 1.08), (0.115, 0.13, 0.25), (8, -12, -10)),
        ((0.37, 0.07, 0.88), (0.09, 0.11, 0.20), (4, -8, -12)),
    ]
    for i, (loc, size, rot) in enumerate(pony):
        add(f"SidePonytail_{i}", "sphere", size, loc, mats["hair"], "head",
            rot=rot, subsurf=1)
    # Hair tie and small gold kanzashi on the ponytail side.
    add("PonytailTie", "sphere", (0.075, 0.07, 0.055),
        (0.235, 0.07, 1.48), mats["gold"], "head", subsurf=1)
    add("KanzashiPin", "cube", (0.16, 0.018, 0.025),
        (0.18, -0.17, 1.72), mats["gold"], "head",
        rot=(0, 0, -22), bevel=0.008, subsurf=1)
    add("KanzashiGem", "sphere", (0.035, 0.02, 0.035),
        (0.18, -0.19, 1.72), mats["crimson"], "head", subsurf=1)

    # Sleeves and arms: T-pose is retained for the shared rig and validation.
    for side, sign in (("L", 1), ("R", -1)):
        add(f"KimonoSleeve_{side}", "sphere", (0.22, 0.145, 0.115),
            (0.245 * sign, 0, SHOULDER_Z), mats["black"],
            f"upper_arm.{side}", subsurf=1)
        add(f"SleeveCuff_{side}", "cyl", (0.115, 0.125, 0.035),
            (0.385 * sign, 0, SHOULDER_Z), mats["crimson"],
            f"upper_arm.{side}", rot=(0, 90, 0), bevel=0.012, subsurf=1)
        add(f"UpperArm_{side}", "cyl", (0.105, 0.105, 0.205),
            (0.29 * sign, 0, SHOULDER_Z), mats["skin"],
            f"upper_arm.{side}", rot=(0, 90, 0), bevel=0.025, subsurf=1, segments=24)
        add(f"Forearm_{side}", "cyl", (0.078, 0.078, 0.19),
            (0.465 * sign, 0, SHOULDER_Z), mats["skin"],
            f"forearm.{side}", rot=(0, 90, 0), bevel=0.02, subsurf=1, segments=24)
        add(f"Hand_{side}", "sphere", (0.095, 0.075, 0.075),
            (0.615 * sign, 0, SHOULDER_Z), mats["skin"],
            f"hand.{side}", subsurf=1)
        add(f"Thumb_{side}", "sphere", (0.045, 0.035, 0.04),
            (0.59 * sign, -0.045, SHOULDER_Z - 0.025), mats["skin"],
            f"hand.{side}", subsurf=1)

    return P
