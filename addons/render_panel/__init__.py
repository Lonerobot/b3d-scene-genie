'''
  _____ _  _ ___   _	___ _  _ ___			
 |_   _| || | __| | |  |_ _| \| | __|   		
_______________________________________          
   |_| |_||_|___| |____|___|_|\_|___|   		
                                                
    _   _  _ ___ __  __   _ _____ ___ ___  _  _ 
   /_\ | \| |_ _|  \/  | /_\_   _|_ _/ _ \| \| |
  / _ \| .` || || |\/| |/ _ \| |  | | (_) | .` |
 /_/ \_\_|\_|___|_|  |_/_/ \_\_| |___\___/|_|\_|
                                                
View Layer Switcher

'''

bl_info = {
    "name": "Render Panel",
    "description": "Easy navigation of view layers from the 3d view",
    "blender": (4, 5, 0),
    "category": "TheLine",
    "author": "Pete.Addington",
    "version": (0, 0, 1),
    "location": "3d View > N panel > Render Setup",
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
