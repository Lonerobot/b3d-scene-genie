import bpy
import os
import subprocess
import platform


class OT_Open_Output_Folder(bpy.types.Operator):
    """Open the output folder in the file explorer"""
    bl_idname = "render.open_output_folder"
    bl_label = "Open Output Folder"
    bl_description = "Open the render output folder in the system file explorer"

    def execute(self, context):
        scene = context.scene
        output_path = bpy.path.abspath(scene.render.filepath)
        
        # Get the directory (remove filename if present)
        if os.path.isfile(output_path):
            folder_path = os.path.dirname(output_path)
        else:
            folder_path = output_path
        
        if not os.path.exists(folder_path):
            self.report({'WARNING'}, f"Output folder does not exist: {folder_path}")
            return {'CANCELLED'}
        
        # Open folder based on platform
        try:
            if platform.system() == "Windows":
                os.startfile(folder_path)
            elif platform.system() == "Darwin":  # macOS
                subprocess.Popen(["open", folder_path])
            else:  # Linux
                subprocess.Popen(["xdg-open", folder_path])
            
            self.report({'INFO'}, f"Opened: {folder_path}")
            return {'FINISHED'}
        except Exception as e:
            self.report({'ERROR'}, f"Failed to open folder: {str(e)}")
            return {'CANCELLED'}
