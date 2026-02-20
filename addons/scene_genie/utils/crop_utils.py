import bpy
import json
import copy

from .log import LoggerFactory
logger = LoggerFactory.logger_obj()

class CropUtils:
    @staticmethod
    def crop_json_schema():
        return '{"dataset":"Render Border Export","version":4,"scene":"Test_data", "project":"None", "asset":"None", "task":"None", "render":{"resolution_x":0,"resolution_y":0},"border":{"border_min_x":0.0,"border_max_x":1.0,"border_min_y":0.0,"border_max_y":1.0},"crop_resolution":{"crop_resolution_x":0,"crop_resolution_y":0},"rect":{"top_left":{"x":"0.0","y":"1.0"},"bot_left":{"x":"0.0","y":"0.0"},"top_right":{"x":"1.0","y":"1.0"},"bot_right":{"x":"1.0","y":"1.0"}}}'

    @staticmethod
    def format_node_parameters(data):

        x_offset = data['rect']['bot_left']['x']
        y_offset = data['rect']['bot_left']['y']

        nice_for_nuke = (f"Project - {data['project']}\n"
        f"Pipeline Asset - {data['asset']}\n" 
        f"Pipeline Task - {data['task']}\n"
        f"Blender Scene Name - {data['scene']}\n"
        f"Full Frame Resolution - [{data['render']['resolution_x']} , {data['render']['resolution_y']}]\n"
        f"Crop Pin Location - (Bottom Left Corner) [{x_offset},{y_offset}]\n"
        f"Crop Resolution - [{data['crop_resolution']['crop_resolution_x']} , {data['crop_resolution']['crop_resolution_y']}]"
        )

        nuke_node_str = (f'set cut_paste_input [stack 0]\n'
                         f'version 12.2 v3\n'
                         f'push $cut_paste_input\n'
                         f'Transform {{\n'
                         f' translate {{ {x_offset} {y_offset} }}\n'
                         f' name TransformCrop_{data["asset"]}\n'
                         f' selected true\n'
                         f' xpos 0\n'
                         f' ypos 0\n'
                         f' addUserKnob {{20 Data_3D l "3D Data"}}\n'
                         f' addUserKnob {{43 CropData l "Crop Data"}}\n'
                         f' CropData "{nice_for_nuke}"\n}}'             
                         )
        
        logger.debug (f'nuke_node_str {nuke_node_str}') 

        return nuke_node_str

    @staticmethod
    def get_bottom_corner_position(context):
        scene = context.scene
        min_x = scene.render.border_min_x
        min_y = scene.render.border_min_y
        res_x = scene.render.resolution_x
        res_y = scene.render.resolution_y
        return (int(res_x * min_x), int(res_y * min_y))

    @staticmethod
    def calculate_render_crop(json_data):

        data = copy.deepcopy(json_data)

        scene = bpy.context.scene
        rProps = bpy.context.scene.scene_genie

        min_x = scene.render.border_min_x
        max_x = scene.render.border_max_x
        min_y = scene.render.border_min_y
        max_y = scene.render.border_max_y

        # Apply resolution percentage — this is the actual rendered pixel size,
        # not the base resolution. All pixel coords must use this.
        res_pct = scene.render.resolution_percentage / 100.0
        eff_res_x = int(scene.render.resolution_x * res_pct)
        eff_res_y = int(scene.render.resolution_y * res_pct)

        # Pixel-precise corners: truncate each coord independently (matches
        # Blender's own internal border pixel snapping)
        px_min_x = int(eff_res_x * min_x)
        px_max_x = int(eff_res_x * max_x)
        px_min_y = int(eff_res_y * min_y)
        px_max_y = int(eff_res_y * max_y)

        crop_x = px_max_x - px_min_x
        crop_y = px_max_y - px_min_y

        logger.debug(f'crop_dimensions {crop_x} x {crop_y} (effective res {eff_res_x}x{eff_res_y} @ {scene.render.resolution_percentage}%)')

        data['crop_resolution']['crop_resolution_x'] = crop_x
        data['crop_resolution']['crop_resolution_y'] = crop_y

        data['scene'] = scene.name

        # Store effective (percentage-adjusted) resolution so Nuke offsets are correct
        data['render']['resolution_x'] = eff_res_x
        data['render']['resolution_y'] = eff_res_y

        data['border']['border_min_x'] = min_x
        data['border']['border_max_x'] = max_x
        data['border']['border_min_y'] = min_y
        data['border']['border_max_y'] = max_y

        data['rect']['top_left']['x']  = px_min_x
        data['rect']['top_left']['y']  = px_max_y
        data['rect']['top_right']['x'] = px_max_x
        data['rect']['top_right']['y'] = px_max_y
        data['rect']['bot_left']['x']  = px_min_x
        data['rect']['bot_left']['y']  = px_min_y
        data['rect']['bot_right']['x'] = px_max_x
        data['rect']['bot_right']['y'] = px_min_y

        data['asset']   = rProps.asset_name
        data['task']    = rProps.task_name
        data['project'] = rProps.full_project_name

        logger.debug(f'calculate_render_crop - {data}')

        # Store all computed values back to the scene property group
        rProps.crop_width   = crop_x
        rProps.crop_height  = crop_y
        rProps.border_min_x = min_x
        rProps.border_max_x = max_x
        rProps.border_min_y = min_y
        rProps.border_max_y = max_y
        rProps.render_crop_data = json.dumps(data)
        rProps.crop_enabled = True

        # Apply into Blender's render border system
        scene.render.use_border        = True
        scene.render.use_crop_to_border = True
        scene.render.use_stamp_note    = True
        scene.render.stamp_note_text   = CropUtils.format_node_parameters(data)

        return data

    @staticmethod
    def restore_render_crop(data):
        render = bpy.context.scene.render
        # rProps = bpy.context.scene.Render_Setup_Properties
        if 'border' in data:
            logger.debug(f'restore_render_crop - {data}')

            CropUtils.format_node_parameters(data)

            # render.border_min_x = data['border']['border_min_x']
            # render.border_max_x = data['border']['border_max_x']
            # render.border_min_y = data['border']['border_min_y']
            # render.border_max_y = data['border']['border_max_y']



        else:
            logger.debug(f'Border data was not found - {data}')

        return data

