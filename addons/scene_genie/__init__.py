'''
#   _____ _  _ ___   _     ___ _  _ ___
#  |_   _| || | __| | |   |_ _| \| | __|
# _______________________________________
#    | | | || |___| |____|___|_|\_|___|
                                                
#    ___  ____ _____ _   _ ______   _____ _   _ ______ 
#   / _ \|  _ \_   _| | | |  ____| / ____| \ | |  ____|
#  / / \ \ |_) || | | |_| | |__   | |  __|  \| | |__   
# / / ___ \  _ < | | |  _  |  __|  | | |_ | . ` |  __|  
/ / / \ \ |_) || | | | | | | |____ | |__| | |\  | |____ 
/_/   \_\____/ |_| |_| |_|_|______| \_____|_| \_|______|

SceneGenie - Scene Tools & Workflow Utilities

'''

bl_info = {
    "name": "SceneGenie",
    "description": "Scene tools and workflow utilities including view layer management and render region tools",
    "blender": (4, 5, 0),
    "category": "TheLine",
    "author": "Pete.Addington",
    "version": (0, 0, 1),
    "location": "3d View > N panel > Scene Tools",
    "doc_url": "https://www.thelineanimation.com/",
    "wiki_url":"https://www.thelineanimation.com",
}

if "bpy" in locals():
    import importlib
    from . import properties
    from . import ui
    from . import op
    from . import panels
    importlib.reload(properties)
    importlib.reload(ui)
    importlib.reload(op)
    importlib.reload(panels)
else:
    import bpy
    from . import properties
    from . import ui
    from . import op
    from . import panels

def register():  
    properties.register()
    op.register()
    ui.register()
    panels.register()

def unregister(): 
    panels.unregister()
    ui.unregister() 
    op.unregister() 
    properties.unregister()
