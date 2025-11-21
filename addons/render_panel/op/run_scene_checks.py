import bpy

from pathlib import Path
# from ..utils.path_utils import PathUtils
from ..utils.output_utils import OutputPathUtils
from ..utils.parsing_utils import ParsingUtils

from ..utils.pre_render_checks import check_for_shot_override
from ..utils.common import ShowMessageBox

from ..utils.log import LoggerFactory
logger = LoggerFactory.logger_obj()

class OT_Run_Scene_Checks(bpy.types.Operator):
    bl_idname = "tl.run_scene_checks"
    bl_description  = "Grabs the template and executes the settings checks only."
    bl_label = "Scene Checks"
    bl_options = {'REGISTER', 'UNDO'}


    def execute(self, context):      
        scene = bpy.context.scene 
        scene.use_nodes = True 

        from .. import preferences
        prefs = preferences.get(context)
       
        selected_template = prefs.enum_templates       
        bp = prefs.template_path
        
        if bp:        
            if selected_template:
                base_path = Path( bp ) / f'{selected_template}.json'
                if base_path.exists():
                    template_data = ParsingUtils.loadJSONfromFile(base_path)
            #       check for the render engine
                    if template_data['Settings']:           
                        for key, value in template_data['Settings'].items():
                            attr1, attr2 = key.split('.')
                            logger.debug (f'Run_scene_checks - Setting {attr1} {attr2} {value}')

                            setattr(getattr(scene, attr1), attr2, value)
                    else:
                        ShowMessageBox('The selected render template is designed for a newer version of Blender. It might work...', 'Build Render Output')              
                else:
                    ShowMessageBox('No render templates found.', 'Build Render Output') 
                    return {'CANCELLED'}
            else:
                ShowMessageBox('Please choose a render template.', 'Build Render Output') 
                return {'CANCELLED'}
        else:
            ShowMessageBox('No render template directory found.', 'Build Render Output') 
            return {'CANCELLED'}
        
        OutputPathUtils.setMetaData(context)        
        check_for_shot_override(context)

        return {'FINISHED'}
