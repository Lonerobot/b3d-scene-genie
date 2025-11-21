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

This module registers operators for the render panel addon.
"""

import bpy
from .view_layer_ops import OT_VIEWLAYER_switch, OT_VIEWLAYER_Refresh
from .view_layer_management import OT_VIEWLAYER_Add, OT_VIEWLAYER_Remove

classes = (
    OT_VIEWLAYER_switch,
    OT_VIEWLAYER_Refresh,
    OT_VIEWLAYER_Add,
    OT_VIEWLAYER_Remove,
)


def register():
  
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():

    for cls in classes:
        bpy.utils.unregister_class(cls)


