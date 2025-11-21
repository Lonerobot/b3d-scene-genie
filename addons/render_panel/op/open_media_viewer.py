import bpy
import subprocess
from pathlib import Path

from ..utils.version_utils import VersionUtils
from ..utils.path_utils import PathUtils

from ..utils.log import LoggerFactory
logger = LoggerFactory.logger_obj()

class OT_Open_Media_Viewer(bpy.types.Operator):
    bl_idname = "tl.open_media_viewer"
    bl_label = "Open Media Viewer"
    bl_description  = "Opens the current render in the Media Viewer application template."
    bl_options = {'REGISTER', 'UNDO'}
                                
    def LaunchMediaViewer(self):
        from .. import preferences
        prefs = preferences.get(bpy.context)
        work_dir = PathUtils.get_work_path(self)

        if work_dir:    
            outPath = Path(work_dir) / prefs.output_subpath

            latestVersionStr = VersionUtils.getVersionFolders(outPath)
            if latestVersionStr:
                latestVersionPath = outPath / latestVersionStr / 'preview'
                if latestVersionPath.exists():
                    launch_argument = f'"{bpy.app.binary_path}" --app-template blender_media_viewer -- "{latestVersionPath}"'
            else:
                launch_argument = f'"{bpy.app.binary_path}" --app-template blender_media_viewer -- "{outPath}\*"'
                logger.info (launch_argument)
                subprocess.Popen(launch_argument, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT )      

    @classmethod
    def poll(cls, context):
        atp = Path(next(bpy.utils.app_template_paths()))
        blender_AT_path = atp / 'blender_media_viewer'                              
        return blender_AT_path.exists()
        
    def execute(self, context):
        self.LaunchMediaViewer()
        return {'FINISHED'}