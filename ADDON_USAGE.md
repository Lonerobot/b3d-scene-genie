# Blender Render Panel Addon

A modular Blender addon for consolidating render tools in the 3D viewport.

## Installation

1. Copy the `render_panel` folder to your Blender addons directory:
   - Windows: `%APPDATA%\Blender Foundation\Blender\<version>\scripts\addons\`
   - macOS: `~/Library/Application Support/Blender/<version>/scripts/addons/`
   - Linux: `~/.config/blender/<version>/scripts/addons/`

2. In Blender, go to Edit → Preferences → Add-ons
3. Search for "Render Panel"
4. Enable the addon by checking the box

## Features

The addon provides a modular panel system in the 3D View (N-panel) under the "Render Setup" tab:

### View Layer Switcher
- Quick switching between view layers directly in the 3D viewport
- Visual indication of the currently active view layer
- Refresh button to update the view layer list

### Example Tools Panel
- Demonstrates the modular panel system
- Access to output folder tools
- Scene check utilities

## Modular Panel System

The addon uses a modular architecture that makes it easy to add new tool panels:

### Project Structure
```
render_panel/
├── __init__.py          # Main addon registration
├── properties.py        # Property groups and scene properties
├── ui.py               # Main panel and core UI elements
├── op/                 # Operators (tools/actions)
│   ├── __init__.py
│   ├── open_media_viewer.py
│   ├── open_output_folder.py
│   ├── render_crop.py
│   ├── run_scene_checks.py
│   ├── set_output_paths.py
│   └── set_publish_job.py
├── panels/             # Modular sub-panels
│   ├── __init__.py
│   └── example_tools_panel.py
└── utils/              # Utility modules
    ├── __init__.py
    ├── common.py
    ├── crop_utils.py
    ├── log.py
    ├── output_utils.py
    ├── parsing_utils.py
    ├── path_utils.py
    ├── pre_render_checks.py
    ├── render_output_schema.py
    └── version_utils.py
```

### Adding a New Panel

1. **Create a new panel file** in `panels/`:

```python
# panels/my_new_panel.py
import bpy

class RENDER_PT_my_new_panel(bpy.types.Panel):
    """My custom tools"""
    bl_label = "My Tools"
    bl_idname = "RENDER_PT_my_new_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Render Setup'
    bl_parent_id = "RENDER_PT_main_panel"  # Makes it a sub-panel
    bl_order = 50  # Controls position (lower = higher in panel)
    bl_options = {'DEFAULT_CLOSED'}  # Optional: start collapsed

    def draw(self, context):
        layout = self.layout
        
        # Add your UI elements here
        layout.operator("my.operator")
        layout.prop(context.scene, "my_property")
```

2. **Register the panel** in `panels/__init__.py`:

```python
from .my_new_panel import RENDER_PT_my_new_panel

classes = (
    RENDER_PT_my_new_panel,
    # ... other panels
)
```

### Adding a New Operator

1. **Create operator file** in `op/`:

```python
# op/my_operator.py
import bpy

class OT_My_Operator(bpy.types.Operator):
    """Tooltip description"""
    bl_idname = "my.operator"
    bl_label = "My Operator"
    
    def execute(self, context):
        # Your code here
        return {'FINISHED'}
```

2. **Register the operator** in `op/__init__.py`:

```python
from .my_operator import OT_My_Operator

classes = (
    OT_My_Operator,
    # ... other operators
)
```

## Development

### Key Design Principles

- **Modularity**: Panels and operators are independent modules
- **Parent-Child Hierarchy**: Sub-panels attach to the main panel via `bl_parent_id`
- **Easy Extension**: Just drop in new panel/operator files and register them

### Panel Order

Control the order of sub-panels using `bl_order`:
- Lower numbers appear higher in the panel
- Main panel: order = 1
- View Layer Switcher: order = 10
- Example Tools: order = 100

### Testing Changes

When developing, you can reload the addon in Blender:
1. Open Blender Console (Window → Toggle System Console on Windows)
2. In Blender, disable and re-enable the addon
3. Or use F3 → "Reload Scripts" (may require restart for major changes)

## Troubleshooting

**Panel not showing:**
- Check that the addon is enabled in Preferences
- Make sure you're in the 3D View
- Press N to toggle the sidebar
- Look for the "Render Setup" tab

**Errors on startup:**
- Check the Blender Console for error messages
- Verify all operator files are present
- Ensure all classes are properly registered

## License

[Your license here]

## Credits

Developed by Pete Addington for The Line Animation
