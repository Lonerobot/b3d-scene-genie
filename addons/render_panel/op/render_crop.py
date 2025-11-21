import bpy
import json
from mathutils import Vector

from ..utils.crop_utils import CropUtils

from ..utils.parsing_utils import ParsingUtils
   
from ..utils.log import LoggerFactory
logger = LoggerFactory.logger_obj()
 
# Operator to store render crop data
class OT_store_render_crop(bpy.types.Operator):
    bl_idname = "tl.store_render_crop"
    bl_label = "Save Current Crop"
    bl_description = "Store render crop data as a string property on the scene"

    def execute(self, context):

        scene = context.scene
        props = scene.Render_Setup_Properties
        # Example render crop data
        render_crop_schema = CropUtils.crop_json_schema()
        # Convert render crop schema dictionary to JSON string
        render_crop_json = json.loads(render_crop_schema)
        # calculate the crop region data 
        
        updated_data = CropUtils.calculate_render_crop(render_crop_json)
        # Store the calculated JSON string as a scene string property   
        updated_str_data = json.dumps(updated_data)
        props.render_crop_data = updated_str_data
        # store the specific Blender border values (so this can be retrieved if needed)
        props.border_min_x = scene.render.border_min_x
        props.border_max_x = scene.render.border_max_x
        props.border_min_y = scene.render.border_min_y
        props.border_max_y = scene.render.border_max_y  

        context.scene.render.stamp_note_text = CropUtils.format_node_parameters(updated_data)
        props.crop_enabled = True
        logger.debug(f'props.render_crop_data - {render_crop_json}')        
        self.report({'INFO'}, f"Render crop data stored successfully")

        return {'FINISHED'}
    
# Operator to retrieve render crop data
class OT_retrieve_render_crop(bpy.types.Operator):
    bl_idname = "tl.retrieve_render_crop"
    bl_label = "Restore Saved Crop"
    bl_description = "Retrieve render crop data from the scene string property"

    # we are not grabbing any data from the JSON dictionary for this operator
    # (this would be done with the load/save)
    #
    def execute(self, context):
       
        try:
            scene = context.scene
            props = scene.Render_Setup_Properties
            scene.render.border_min_x = props.border_min_x 
            scene.render.border_max_x = props.border_max_x 
            scene.render.border_min_y = props.border_min_y
            scene.render.border_max_y = props.border_max_y
            self.report({'INFO'}, "Render crop data retrieved successfully")
        except:
            self.report({'WARNING'}, "Invalid render crop data format")
            return {'CANCELLED'}
        
        return {'FINISHED'}
    
# Operator to save render crop data to a JSON file
class OT_save_preset_to_file(bpy.types.Operator):
    bl_idname = "tl.save_preset_to_file"
    bl_label = "Export"
    bl_description = "Export render crop data to a JSON file"

    filepath: bpy.props.StringProperty(subtype='FILE_PATH')

    def execute(self, context):
        # Retrieve render crop data JSON string from scene property
        scene = context.scene
        props = scene.Render_Setup_Properties
        
        if not props.render_crop_data:
            self.report({'WARNING'}, "No render crop data found")
            return {'CANCELLED'}
                
        render_crop_json = json.loads(props.render_crop_data)
        data = CropUtils.calculate_render_crop(render_crop_json)

        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        
        self.report({'INFO'}, f"Render crop data saved to {self.filepath}")
        return {'FINISHED'}

    def invoke(self, context, event):
        props = context.scene.Render_Setup_Properties
        self.filepath = f'{props.work_path_name}/{props.asset_name}_{context.scene.name}_render_crop.json'
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}
    
    # Operator to load render crop data from a JSON file
class OT_load_preset_from_file(bpy.types.Operator):
    bl_idname = "tl.load_preset_from_file"
    bl_label = "Import"
    bl_description = "Import render crop data from a JSON file"

    filepath: bpy.props.StringProperty(subtype='FILE_PATH')

    def execute(self, context):

        try:
            render_crop_json = ParsingUtils.loadJSONfromFile(self.filepath)
            logger.debug (f'Loaded JSON data {render_crop_json}')

            if render_crop_json:
                # restored_data = CropUtils.restore_render_crop(render_crop_json)
                scene = context.scene
                props = scene.Render_Setup_Properties

                scene.render.border_min_x = props.border_min_x = render_crop_json['border']['border_min_x']
                scene.render.border_max_x = props.border_max_x = render_crop_json['border']['border_max_x']
                scene.render.border_min_y = props.border_min_y = render_crop_json['border']['border_min_y']
                scene.render.border_max_y = props.border_max_y = render_crop_json['border']['border_max_y']

                CropUtils.calculate_render_crop(render_crop_json)
                self.report({'INFO'}, f"Render crop data loaded from {self.filepath}")

        except Exception as e:
            self.report({'ERROR'}, f"Failed to load render crop data: {e}")
        return {'FINISHED'}

    def invoke(self, context, event):
        props = context.scene.Render_Setup_Properties
        self.filepath = f'{props.work_path_name}/{props.asset_name}_{context.scene.name}_render_crop.json'
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}
    
    # Operator to load render crop data from a JSON file
class OT_create_nuke_transform_node(bpy.types.Operator):
    bl_idname = "tl.create_nuke_transform_node"
    bl_label = "Copy Transform Node Data"
    bl_description = "Creates a nuke node ready to be pasted into Nuke or Slack"

    def execute(self, context):
        try:
            # crop_location = CropUtils.get_bottom_corner_position(context)
            props = context.scene.Render_Setup_Properties
            if props.render_crop_data:  
                render_crop_json = json.loads( props.render_crop_data)
                nuke_tm_node = CropUtils.format_node_parameters(render_crop_json )
                from PySide2 import QtWidgets
                clipboard = QtWidgets.QApplication.clipboard()
                assert clipboard, "Must have running QApplication instance"
                clipboard.setText(nuke_tm_node)  
        except Exception as e:
            self.report({'ERROR'}, f"Failed to copy Nuke node data: {e}")

        self.report({'INFO'}, f"Nuke Transform Node has been copied to the clipboard")
        return {'FINISHED'}

    # def invoke(self, context, event):
    #     context.window_manager.fileselect_add(self)
    #     return {'RUNNING_MODAL'}
    
