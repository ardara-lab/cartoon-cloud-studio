"""Procedural 9:16 toon scene benchmark for Blender headless.

Usage:
  blender --background --factory-startup --python benchmarks/reference_scene/blender_scene.py -- --output artifacts/preview.png --scale 1
"""
import argparse
import os
import sys

import bpy
from mathutils import Vector


def args_after_double_dash():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="artifacts/blender-reference.png")
    parser.add_argument("--scale", type=int, choices=(1, 2), default=1)
    parser.add_argument("--video", action="store_true", help="Render a short H.264 camera-motion proof-of-concept")
    parser.add_argument("--duration-seconds", type=int, choices=(2, 3, 4), default=2)
    return parser.parse_args(argv)


def material(name, color, roughness=0.8, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat


def assign(obj, mat):
    obj.data.materials.append(mat)
    return obj


def cube(name, loc, scale, mat, bevel=0.08):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = obj.modifiers.new("Soft hand-shaped edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    obj.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")
    return assign(obj, mat)


def uv_sphere(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.shade_smooth()
    return assign(obj, mat)


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def main():
    cfg = args_after_double_dash()
    os.makedirs(os.path.dirname(os.path.abspath(cfg.output)), exist_ok=True)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    plaster = material("Warm painted plaster", (0.62, 0.31, 0.19))
    teal = material("Deep teal painted wood", (0.035, 0.23, 0.25))
    ochre = material("Sunlit ochre", (0.95, 0.55, 0.16))
    stone = material("Blue violet shadow stone", (0.13, 0.16, 0.29))
    cream = material("Warm cream", (0.98, 0.83, 0.58))
    ink = material("Ink dark", (0.025, 0.025, 0.04))
    skin = material("Character flat warm tone", (0.96, 0.69, 0.48))
    cloth = material("Character indigo clothing", (0.12, 0.20, 0.48))
    leaf = material("Painted foliage", (0.12, 0.34, 0.22))

    cube("Foreground cobbled ground", (0, 0.2, -0.28), (8.5, 8.5, 0.45), stone, 0.12)
    cube("Rear wall", (0, 3.0, 2.1), (8.0, 0.35, 5.0), plaster, 0.12)
    cube("Left deep doorway", (-2.45, 2.78, 1.55), (1.45, 0.12, 2.6), teal, 0.06)
    cube("Door inset", (-2.45, 2.68, 1.5), (1.12, 0.08, 2.25), stone, 0.04)
    cube("Right window recess", (2.05, 2.76, 2.25), (1.85, 0.12, 1.75), teal, 0.05)
    cube("Window warm interior", (2.05, 2.66, 2.25), (1.55, 0.06, 1.43), ochre, 0.03)
    for z in (1.42, 3.08):
        cube("Window horizontal frame", (2.05, 2.55, z), (1.85, 0.12, 0.11), cream, 0.025)
    cube("Window vertical frame", (2.05, 2.54, 2.25), (0.11, 0.12, 1.7), cream, 0.025)

    cube("Market counter", (1.45, 0.5, 0.28), (1.8, 0.8, 0.55), teal, 0.12)
    cube("Counter top", (1.45, 0.48, 0.59), (1.95, 0.9, 0.12), ochre, 0.06)
    for x, z, s in [(-3.1, 1.0, 0.7), (-2.8, 1.7, 0.52), (3.1, 1.0, 0.75), (3.25, 1.8, 0.55)]:
        uv_sphere("Stylized painted foliage cluster", (x, 1.8, z), (s, 0.42, s), leaf)

    # Keep the character as one readable, front-facing cutout rig. All body
    # parts share a common depth plane so perspective cannot separate the face
    # from the torso or hide the body behind scene props.
    character_x = -0.65
    character_y = -0.82
    uv_sphere("2D character head", (character_x, character_y, 2.12), (0.43, 0.13, 0.43), skin)
    cube("2D character neck", (character_x, character_y, 1.68), (0.22, 0.14, 0.22), skin, 0.06)
    cube("2D character torso", (character_x, character_y, 1.20), (0.58, 0.17, 0.82), cloth, 0.10)
    for x, angle in [(character_x - 0.39, -0.12), (character_x + 0.39, 0.12)]:
        limb = cube("Character arm cutout", (x, character_y - 0.015, 1.34), (0.15, 0.16, 0.76), skin, 0.07)
        limb.rotation_euler[1] = angle
    for x, angle in [(character_x - 0.17, -0.04), (character_x + 0.17, 0.04)]:
        leg = cube("Character leg cutout", (x, character_y - 0.01, 0.49), (0.17, 0.17, 0.78), ink, 0.06)
        leg.rotation_euler[1] = angle
    for x in (character_x - 0.14, character_x + 0.14):
        uv_sphere("Eye", (x, character_y - 0.125, 2.17), (0.04, 0.025, 0.06), ink)
    cube("Mouth", (character_x, character_y - 0.14, 1.99), (0.14, 0.025, 0.03), ink, 0.01)

    bpy.ops.object.light_add(type="AREA", location=(-3.5, -4.5, 7.0))
    key = bpy.context.object
    key.name = "Warm cinematic key"
    key.data.energy = 950
    key.data.color = (1.0, 0.62, 0.34)
    key.data.shape = "DISK"
    key.data.size = 5.0
    aim(key, (0, 1, 1.3))

    bpy.ops.object.light_add(type="AREA", location=(4.0, -1.0, 4.5))
    fill = bpy.context.object
    fill.name = "Cool blue violet fill"
    fill.data.energy = 420
    fill.data.color = (0.28, 0.38, 1.0)
    fill.data.size = 4.0
    aim(fill, (0, 1, 1.0))

    bpy.ops.object.camera_add(location=(-0.65, -10.8, 3.1))
    camera = bpy.context.object
    camera.name = "Vertical benchmark camera"
    aim(camera, (-0.65, 1.05, 1.65))
    # Orthographic framing preserves the character's proportions and makes
    # the layered set read consistently across the full vertical composition.
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 7.2
    camera.data.lens = 48
    bpy.context.scene.camera = camera
    camera.data.dof.use_dof = True
    camera.data.dof.focus_object = bpy.data.objects.get("2D character head")
    camera.data.dof.aperture_fstop = 8.0

    scene = bpy.context.scene
    # Blender 4.x exposes EEVEE Next; Blender 5.0 currently exposes
    # the compatible EEVEE identifier. Select whichever this build provides.
    available_engines = {item.identifier for item in scene.render.bl_rna.properties["engine"].enum_items}
    eevee_engine = next((name for name in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE") if name in available_engines), None)
    if eevee_engine is None:
        raise RuntimeError(f"EEVEE is unavailable; engines={sorted(available_engines)}")
    scene.render.engine = eevee_engine
    if hasattr(scene, "eevee"):
        scene.eevee.taa_render_samples = 32
    scene.render.resolution_x = 540
    scene.render.resolution_y = 960
    scene.render.resolution_percentage = 100 * cfg.scale
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.world.color = (0.035, 0.035, 0.07)
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "Medium High Contrast"
    scene.render.filepath = os.path.abspath(cfg.output)
    if cfg.video:
        # Minimal motion proof: a restrained camera push-in and character head turn.
        # This validates MP4 encoding only; it is not the final character animation system.
        scene.render.fps = 30
        scene.frame_start = 1
        scene.frame_end = cfg.duration_seconds * scene.render.fps
        camera = scene.camera
        head = bpy.data.objects.get("2D character head")
        # Keep the head mesh and all facial features together around one pivot.
        # Parenting preserves each object's world transform before animation.
        if head:
            pivot = bpy.data.objects.new("Character head animation pivot", None)
            bpy.context.collection.objects.link(pivot)
            pivot.location = head.location
            pivot.empty_display_type = "SPHERE"
            pivot.empty_display_size = 0.12
            face_parts = [
                head,
                bpy.data.objects.get("Eye"),
                bpy.data.objects.get("Eye.001"),
                bpy.data.objects.get("Mouth"),
            ]
            for part in face_parts:
                if part:
                    world_matrix = part.matrix_world.copy()
                    part.parent = pivot
                    part.matrix_world = world_matrix
        camera.location = (-0.65, -10.8, 3.1)
        camera.data.lens = 48
        camera.keyframe_insert(data_path="location", frame=scene.frame_start)
        camera.data.keyframe_insert(data_path="lens", frame=scene.frame_start)
        camera.location = (-0.65, -10.35, 3.1)
        camera.data.lens = 49.5
        camera.keyframe_insert(data_path="location", frame=scene.frame_end)
        camera.data.keyframe_insert(data_path="lens", frame=scene.frame_end)
        if head:
            pivot.rotation_euler[1] = -0.08
            pivot.keyframe_insert(data_path="rotation_euler", frame=scene.frame_start)
            pivot.rotation_euler[1] = 0.08
            pivot.keyframe_insert(data_path="rotation_euler", frame=scene.frame_end)

        # Add simple articulated body motion around shoulder/hip pivots.
        # The still-image benchmark remains unchanged; these controls are only
        # created for the MP4 proof-of-concept.
        def make_jointed_pivot(part, name, z_offset):
            if not part:
                return None
            joint = bpy.data.objects.new(name, None)
            bpy.context.collection.objects.link(joint)
            joint.location = part.location + Vector((0.0, 0.0, z_offset))
            joint.empty_display_type = "CIRCLE"
            joint.empty_display_size = 0.08
            world_matrix = part.matrix_world.copy()
            part.parent = joint
            part.matrix_world = world_matrix
            return joint

        arm_parts = sorted(
            [obj for obj in bpy.data.objects if obj.name.startswith("Character arm cutout")],
            key=lambda obj: obj.name
        )
        leg_parts = sorted(
            [obj for obj in bpy.data.objects if obj.name.startswith("Character leg cutout")],
            key=lambda obj: obj.name
        )
        arm_joints = [
            make_jointed_pivot(part, f"Arm joint {index + 1}", 0.38)
            for index, part in enumerate(arm_parts)
        ]
        leg_joints = [
            make_jointed_pivot(part, f"Leg joint {index + 1}", 0.38)
            for index, part in enumerate(leg_parts)
        ]

        midpoint = (scene.frame_start + scene.frame_end) // 2
        if arm_joints:
            # One arm lifts in a small wave while the other counterbalances.
            for frame, angle in (
                (scene.frame_start, 0.0),
                (midpoint, -0.42),
                (scene.frame_end, -0.12),
            ):
                arm_joints[-1].rotation_euler[1] = angle
                arm_joints[-1].keyframe_insert(data_path="rotation_euler", frame=frame)
        if len(arm_joints) > 1:
            for frame, angle in (
                (scene.frame_start, 0.0),
                (midpoint, 0.12),
                (scene.frame_end, 0.0),
            ):
                arm_joints[0].rotation_euler[1] = angle
                arm_joints[0].keyframe_insert(data_path="rotation_euler", frame=frame)
        for index, joint in enumerate(leg_joints):
            phase = -1 if index == 0 else 1
            for frame, angle in (
                (scene.frame_start, 0.0),
                (midpoint, phase * 0.10),
                (scene.frame_end, 0.0),
            ):
                joint.rotation_euler[1] = angle
                joint.keyframe_insert(data_path="rotation_euler", frame=frame)

        if scene.animation_data and scene.animation_data.action:
            for fcurve in scene.animation_data.action.fcurves:
                for key in fcurve.keyframe_points:
                    key.interpolation = "BEZIER"
        scene.render.image_settings.file_format = "FFMPEG"
        scene.render.ffmpeg.format = "MPEG4"
        scene.render.ffmpeg.codec = "H264"
        scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
        scene.render.ffmpeg.audio_codec = "NONE"
        bpy.ops.render.render(animation=True)
        if not os.path.isfile(cfg.output) or os.path.getsize(cfg.output) == 0:
            raise RuntimeError("Blender completed without producing a non-empty MP4")
        print("BENCHMARK_VIDEO=" + os.path.abspath(cfg.output))
    else:
        bpy.ops.render.render(write_still=True)
        if not os.path.isfile(cfg.output) or os.path.getsize(cfg.output) == 0:
            raise RuntimeError("Blender completed without producing a non-empty output PNG")
        print("BENCHMARK_RENDER=" + os.path.abspath(cfg.output))


if __name__ == "__main__":
    main()
