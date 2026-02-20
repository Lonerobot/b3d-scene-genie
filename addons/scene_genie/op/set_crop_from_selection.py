import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

from ..utils.log import LoggerFactory
logger = LoggerFactory.logger_obj()

# Object types that have meaningful geometry bounding boxes
SUPPORTED_TYPES = {
    'MESH', 'CURVE', 'SURFACE', 'META', 'FONT',
    'ARMATURE', 'LATTICE', 'EMPTY', 'GPENCIL',
}


class OT_set_crop_from_selection(bpy.types.Operator):
    bl_idname = "tl.set_crop_from_selection"
    bl_label = "Crop From Selection"
    bl_description = (
        "Set the render region to the camera-space bounding box of selected objects. "
        "Requires an active camera and at least one selected object"
    )
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        scene = context.scene
        camera = scene.camera
        inflation = scene.scene_genie.crop_from_sel_inflation

        if not camera:
            self.report({'WARNING'}, "No active camera in scene.")
            return {'CANCELLED'}

        selected = [obj for obj in context.selected_objects if obj.type in SUPPORTED_TYPES]

        if not selected:
            self.report({'WARNING'}, "No supported objects selected.")
            return {'CANCELLED'}

        # Project every bounding-box corner of every selected object into
        # camera space using world_to_camera_view, which returns values in
        # [0, 1] x [0, 1] — the same coordinate space as the render border.
        coords_2d = []
        for obj in selected:
            for local_corner in obj.bound_box:
                world_co = obj.matrix_world @ Vector(local_corner)
                co_2d = world_to_camera_view(scene, camera, world_co)
                coords_2d.append(co_2d)

        if not coords_2d:
            self.report({'WARNING'}, "Could not compute a bounding box.")
            return {'CANCELLED'}

        min_x = min(c.x for c in coords_2d)
        max_x = max(c.x for c in coords_2d)
        min_y = min(c.y for c in coords_2d)
        max_y = max(c.y for c in coords_2d)

        # Inflate symmetrically by a fraction of the current box size
        inflate = inflation / 100.0
        pad_x = (max_x - min_x) * inflate * 0.5
        pad_y = (max_y - min_y) * inflate * 0.5
        min_x -= pad_x
        max_x += pad_x
        min_y -= pad_y
        max_y += pad_y

        # Clamp to [0, 1] — can't go outside the camera frame
        min_x = max(0.0, min_x)
        max_x = min(1.0, max_x)
        min_y = max(0.0, min_y)
        max_y = min(1.0, max_y)

        if max_x <= min_x or max_y <= min_y:
            self.report({'WARNING'}, "Selection is fully outside the camera frame.")
            return {'CANCELLED'}

        scene.render.border_min_x = min_x
        scene.render.border_max_x = max_x
        scene.render.border_min_y = min_y
        scene.render.border_max_y = max_y
        scene.render.use_border = True
        scene.render.use_crop_to_border = True

        logger.debug(
            f'set_crop_from_selection: '
            f'x=[{min_x:.4f}, {max_x:.4f}] y=[{min_y:.4f}, {max_y:.4f}] '
            f'inflation={inflation}% objects={len(selected)}'
        )

        self.report({'INFO'}, f"Render region set from {len(selected)} object(s) with {inflation:.0f}% inflation.")
        return {'FINISHED'}
