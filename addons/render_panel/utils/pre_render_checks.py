import os
from pathlib import Path
from .parsing_utils import ParsingUtils


from .log import LoggerFactory
logger = LoggerFactory.logger_obj()


def check_for_shot_override(context):
    scene = context.scene
    props = scene.Render_Setup_Properties
    work_dir = props.work_path_name

    if work_dir:
        override_template = Path(work_dir).parent / "_shot_override.json"
        if override_template.exists():
            logger.info(f'Shot Override Template Found - {override_template}')
            override_settings = ParsingUtils.loadJSONfromFile(
                str(override_template))
            if override_settings['Settings']:
                logger.debug(f'Override Settings : {override_settings}')
                scene = context.scene
                for key, value in override_settings['Settings'].items():
                    if "." in key:
                        attr1, attr2 = key.split('.')
                        logger.debug(
                            f'Set Override : {attr1}.{attr2} : {value}')
                        setattr(getattr(scene, attr1), attr2, value)
                    else:
                        logger.debug(f'Set Override : {key} : {value} ')
                        setattr(scene, key, value)
        else:
            logger.info(f"There's no shot override template for this task")
