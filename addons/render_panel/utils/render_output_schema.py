
from pathlib import Path

from .path_utils import PathUtils

from .. import preferences

from .log import LoggerFactory
logger = LoggerFactory.logger_obj()

class RenderOutputSchema():
   
    def getRenderTemplateDirectory(self, context):
        """ 
        Formats a version specific path so we can have different templates for Blender versions 
        Currently returns the setup for the current render engine if there is no project configuration found
        This way the studio default can be used if needed outside of Pype    
        """
        prefs = preferences.get (context)
        base_path = Path ( PathUtils.get_project_path(self) )
        if base_path.exists():
            template_path = base_path / prefs.template_subpath
        else:
            logger.info(f'The template basepath does not exist in the following directory - {base_path}')
            template_path = ''      
        return template_path
    
    def getTemplates(self, context):   
        dir = RenderOutputSchema.getRenderTemplateDirectory(self,context)   
        items = []  
        template_dir = Path(dir)
        if template_dir.exists():
            template_files = template_dir.glob('*.json')            
            if template_files:
                items.clear()
                for t in template_files:
                    items.append((t.stem, t.stem, ""))                    
        return items


