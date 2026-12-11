"""Mizuchi adult anime-inspired humanoid generator for Android 3D Model Forge.

Uses the shared generator's `material` and `part` helpers and the repository's
standard 17-bone humanoid rig. Character faces Blender -Y (glTF +Z front).
This is the first-pass base model; fan, fine fabric detail, and secondary
motion are intentionally left for later refinement.
"""
import math
import bpy


HEIGHT = 1.72
SHOULDER_Z = 1.31
HIP_X = 0.115
REACH = 0.70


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
             (0.38 * sign, 0, SHOULDER_Z), "spine"),
            (f"forearm.{side}", (0.38 * sign, 0, SHOULDER_Z),
             (0.57 * sign, 0, SHOULDER_Z), f"upper_arm.{side}"),
            (f"hand.{side}", (0.57 * sign, 0, SHOULDER_Z),
             (REACH * sign, 0, SHOULDER_Z), f"forearm.{side}"),
            (f"thigh.{side}", (HIP_X * sign, 0, 0.91),
             (HIP_X * sign, 0, 0.48), "pelvis"),
            (f"shin.{side}", (HIP_X * sign, 0, 0.48),
             (HIP_X * sign, 0, 0.09), f"thigh.{side}"),
            (f"foot.{side}", (HIP_X * sign, 0, 0.09),
             (HIP_X * sign, -0.16, 0.035), f"shin.{side}"),
        ]
    return b



def continuous_body(skin):
    """Create one watertight, softly blended adult body surface with metaballs."""
    mb = bpy.data.metaballs.new("Mizuchi_ContinuousBody_Field")
    mb.resolution = 0.012
    mb.render_resolution = 0.01
    mb.threshold = 0.62
    ob = bpy.data.objects.new("Mizuchi_ContinuousBody_Field", mb)
    bpy.context.scene.collection.objects.link(ob)

    # Each tuple is (center, ellipsoid radii). Overlapping fields fuse into one surface.
    forms = [
        ((0, 0.012, 0.91), (0.145, 0.105, 0.115)),  # pelvis
        ((0, 0.012, 1.005), (0.125, 0.092, 0.13)), # waist
        ((0, 0.012, 1.145), (0.17, 0.112, 0.19)),  # abdomen/ribcage
        ((0, 0.012, 1.265), (0.19, 0.108, 0.105)), # upper chest
        ((0, 0.005, 1.365), (0.065, 0.065, 0.12)), # neck
        ((0, 0.0, 1.535), (0.145, 0.12, 0.17)),    # head
    ]
    for sign in (1, -1):
        forms += [
            ((0.155*sign, 0.008, 1.285), (0.105, 0.095, 0.10)), # shoulder
            ((0.245*sign, 0.0, 1.285), (0.075, 0.073, 0.075)),
            ((0.335*sign, 0.0, 1.285), (0.064, 0.064, 0.064)), # upper arm
            ((0.425*sign, 0.0, 1.285), (0.061, 0.061, 0.061)),
            ((0.515*sign, 0.0, 1.285), (0.052, 0.054, 0.054)), # forearm
            ((0.595*sign, 0.0, 1.285), (0.047, 0.05, 0.05)),
            ((0.655*sign, -0.006, 1.285), (0.063, 0.055, 0.045)), # hand mass
            ((0.105*sign, 0.0, 0.755), (0.095, 0.09, 0.19)),  # thigh
            ((0.105*sign, 0.0, 0.59), (0.079, 0.075, 0.16)),
            ((0.105*sign, 0.0, 0.425), (0.062, 0.063, 0.16)), # knee
            ((0.105*sign, 0.0, 0.275), (0.057, 0.06, 0.16)),  # calf
            ((0.105*sign, -0.045, 0.115), (0.06, 0.075, 0.105)), # ankle/foot bridge
        ]
    for center, radii in forms:
        e = mb.elements.new()
        e.co = center
        e.radius = 1.0
        e.size_x, e.size_y, e.size_z = radii
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.convert(target="MESH")
    body = bpy.context.object
    body.name = "ContinuousBody"
    body.data.name = "ContinuousBody_Mesh"
    for poly in body.data.polygons:
        poly.use_smooth = True
    body.data.materials.append(skin)
    body["bone"] = ""  # shared blended weights across the connected surface
    return body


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
    P = [continuous_body(mats["skin"])]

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
        # Deep-crimson skirt panels over the upper thighs.
        add(f"SkirtPanel_{side}", "sphere", (0.17, 0.205, 0.255),
            (0.105 * sign, -0.006, 0.91), mats["crimson"], "pelvis",
            subsurf=1)
        add(f"SkirtGoldTrim_{side}", "cyl", (0.17, 0.205, 0.018),
            (0.105 * sign, 0, 0.795), mats["gold"], "pelvis",
            bevel=0.008, subsurf=1)

    # Torso silhouette and fitted black/crimson Japanese-inspired fantasy outfit.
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
    for side, sign in (("L", 1), ("R", -1)):
        add(f"Ear_{side}", "sphere", (0.032, 0.045, 0.055),
            (0.139 * sign, -0.002, 1.535), mats["skin"], "head", subsurf=1)
        add(f"EyeWhite_{side}", "sphere", (0.043, 0.022, 0.052),
            (0.052 * sign, -0.108, 1.565), mats["white"], "head", subsurf=1)
        add(f"EmeraldIris_{side}", "sphere", (0.025, 0.012, 0.036),
            (0.052 * sign, -0.126, 1.562), mats["emerald"], "head", subsurf=1)
        add(f"Pupil_{side}", "sphere", (0.011, 0.008, 0.025),
            (0.052 * sign, -0.137, 1.562), mats["black"], "head", subsurf=1)
        add(f"EyeGlint_{side}", "sphere", (0.007, 0.006, 0.009),
            (0.044 * sign, -0.144, 1.579), mats["white"], "head")
        add(f"Brow_{side}", "sphere", (0.05, 0.012, 0.012),
            (0.052 * sign, -0.105, 1.625), mats["hair"], "head")
    add("Nose", "sphere", (0.014, 0.014, 0.018), (0, -0.12, 1.515),
        mats["skin"], "head")
    add("Mouth", "sphere", (0.042, 0.01, 0.014), (0, -0.113, 1.475),
        mats["mouth"], "head")
    # Small visible upper fangs, subtle rather than exaggerated.
    add("Fang_L", "cone", (0.009, 0.008, 0.022), (-0.02, -0.122, 1.481),
        mats["fang"], "head")
    add("Fang_R", "cone", (0.009, 0.008, 0.022), (0.02, -0.122, 1.481),
        mats["fang"], "head")

    # Glossy black hair cap, side-swept bangs, ahoge, and long left side ponytail.
    add("HairCap", "sphere", (0.16, 0.145, 0.18), (0, 0.012, 1.625),
        mats["hair"], "head", cut=lambda c: c.z < -0.02 - 0.42 * c.y,
        solidify=0.018, subsurf=1, segments=40)
    add("Bang_L", "sphere", (0.105, 0.035, 0.055), (-0.055, -0.105, 1.68),
        mats["hair"], "head", rot=(0, 0, -12), subsurf=1)
    add("Bang_R", "sphere", (0.095, 0.035, 0.05), (0.052, -0.105, 1.68),
        mats["hair"], "head", rot=(0, 0, 10), subsurf=1)
    add("Ahoge", "cone", (0.025, 0.025, 0.09), (-0.008, -0.005, 1.80),
        mats["hair"], "head", rot=(0, -13, 5), subsurf=1)
    # Diagonal half-up braid: a curved row of dark braid beads crossing the crown.
    for i in range(7):
        t = i / 6.0
        x = -0.12 + 0.24 * t
        y = -0.055 + 0.018 * t
        z = 1.72 - 0.025 * t
        add(f"HalfUpBraid_{i}", "sphere", (0.03, 0.028, 0.025),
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
            (0.255 * sign, 0, SHOULDER_Z), mats["black"],
            f"upper_arm.{side}", subsurf=1)
        add(f"SleeveCuff_{side}", "cyl", (0.115, 0.125, 0.035),
            (0.405 * sign, 0, SHOULDER_Z), mats["crimson"],
            f"upper_arm.{side}", rot=(0, 90, 0), bevel=0.012, subsurf=1)

    return P
