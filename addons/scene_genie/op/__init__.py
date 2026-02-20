'''
  _____ _  _ ___   _	___ _  _ ___			
 |_   _| || | __| | |  |_ _| \| | __|   		
_______________________________________          
   |_| |_||_|___| |____|___|_|\_|___|   		
                                                
    _   _  _ ___ __  __   _ _____ ___ ___  _  _ 
   /_\ | \| |_ _|  \/  | /_\_   _|_ _/ _ \| \| |
  / _ \| .` || || |\/| |/ _ \| |  | | (_) | .` |
 /_/ \_\_|\_|___|_|  |_/_/ \_\_| |___\___/|_|\_|


Init Operators

To add a new one you need to...

1.  Add the py file to this directory
2.  Register the class name in this file
3.  Add the line :
         box.operator(OPERATOR_NAME.bl_idname, icon='RENDERLAYERS') 
    To the panel operator ui.py 
'''

"""
Operators Module

This module registers operators for the SceneGenie addon.
"""

import bpy
from .view_layer_ops import OT_VIEWLAYER_switch, OT_VIEWLAYER_Refresh
from .view_layer_management import OT_VIEWLAYER_Add, OT_VIEWLAYER_Remove
from .render_crop import (
    OT_store_render_crop,
    OT_retrieve_render_crop,
    OT_save_preset_to_file,
    OT_load_preset_from_file,
    OT_create_nuke_transform_node,
)
from .set_crop_from_selection import OT_set_crop_from_selection

classes = (
    OT_VIEWLAYER_switch,
    OT_VIEWLAYER_Refresh,
    OT_VIEWLAYER_Add,
    OT_VIEWLAYER_Remove,
    OT_store_render_crop,
    OT_retrieve_render_crop,
    OT_save_preset_to_file,
    OT_load_preset_from_file,
    OT_create_nuke_transform_node,
    OT_set_crop_from_selection,
)


def register():
  
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():

    for cls in classes:
        bpy.utils.unregister_class(cls)


