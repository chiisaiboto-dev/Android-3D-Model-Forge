# Model report: Mizuchi

**Validation: PASS** — 33/33 checks passed

| Property | Value |
|---|---|
| Generator | `mizuchi` v0.2.0 |
| Blender | 4.2.3 LTS |
| Pose | T-pose (verified) |
| Height | 1.9611 m |
| Size (x, y, z) | [1.3833, 0.4769, 1.9611] m |
| Mesh parts | 68 |
| Vertices / triangles (GLB) | 77382 / 154492 |
| Materials | Mizuchi_Black_Fabric, Mizuchi_Deep_Crimson, Mizuchi_Emerald_Eyes, Mizuchi_Eye_White, Mizuchi_Fangs, Mizuchi_Glossy_Black_Hair, Mizuchi_Mouth, Mizuchi_Shoes, Mizuchi_Skin, Mizuchi_Warm_Gold |
| Rig | 17 bones, rigid per-part skinning |
| GLB size | 3942 KB |

## Checks

- ✅ `glb_exists_nonempty` out/mizuchi.glb
- ✅ `glb_structure_valid` 68 meshes, 77382 verts, 154492 tris
- ✅ `materials_present` Mizuchi_Black_Fabric, Mizuchi_Deep_Crimson, Mizuchi_Emerald_Eyes, Mizuchi_Eye_White, Mizuchi_Fangs, Mizuchi_Glossy_Black_Hair, Mizuchi_Mouth, Mizuchi_Shoes, Mizuchi_Skin, Mizuchi_Warm_Gold
- ✅ `materials_assigned` 0 primitives without material
- ✅ `size_reasonable` 4037028 bytes
- ✅ `expected_parts_present` 16 parts
- ✅ `geometry_finite` 
- ✅ `bbox_nonzero` size (1.383, 0.477, 1.961) m
- ✅ `scale_usable` height 1.961 m (expected 0.5-3.0)
- ✅ `grounded` min z 0.0051
- ✅ `centered` center x 0.0000, y -0.0470
- ✅ `upright` height 1.961 > depth 0.477
- ✅ `no_degenerate_parts` 
- ✅ `geom_tpose_arm_L` forearm/hand 2.88 deg from horizontal vs upper arm (max 8.0)
- ✅ `geom_arm_is_limb_L` arm band vertical thickness 0.114 m
- ✅ `geom_leg_vertical_L` leg centre drift 0.0000 m between lower and upper leg
- ✅ `geom_foot_forward_L` foot length 0.240 vs width 0.137, toe at y -0.165
- ✅ `geom_tpose_arm_R` forearm/hand 2.88 deg from horizontal vs upper arm (max 8.0)
- ✅ `geom_arm_is_limb_R` arm band vertical thickness 0.114 m
- ✅ `geom_leg_vertical_R` leg centre drift 0.0000 m between lower and upper leg
- ✅ `geom_foot_forward_R` foot length 0.240 vs width 0.137, toe at y -0.165
- ✅ `geom_left_right_symmetry` hand mirror error 0.00000 m
- ✅ `geom_head_size` head+neck above shoulders = 33% of height
- ✅ `geom_faces_forward` front-most head patch centred at x -0.000, y -0.280 (Blender -Y = glTF +Z front)
- ✅ `geom_tpose_span` span 1.383 m vs height 1.961 m
- ✅ `skin_in_glb` 1 skins, 68 skinned primitives
- ✅ `armature_present` 1 armatures
- ✅ `expected_bones` 17 bones
- ✅ `meshes_bound_to_armature` all meshes skinned
- ✅ `rest_pose_arm_bones_horizontal_L` upper_arm->hand dir (1.0, 0.0, 0.0)
- ✅ `rest_pose_leg_bones_vertical_L` thigh->foot dir (0.0, -0.0, -1.0)
- ✅ `rest_pose_arm_bones_horizontal_R` upper_arm->hand dir (-1.0, 0.0, 0.0)
- ✅ `rest_pose_leg_bones_vertical_R` thigh->foot dir (0.0, -0.0, -1.0)
