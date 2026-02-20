"""
Modular Panels for SceneGenie

NOTE: This addon now uses collapsible sections within a single panel
instead of sub-panels. This file is kept for future modular panel support
but is currently not used in the registration process.

To add a new collapsible section:
1. Add a BoolProperty to properties.py (e.g., expand_my_section_ui = BoolProperty(default=False))
2. Create a draw method in ui.py (e.g., draw_my_section(self, layout, scene))
3. Call the method in RENDER_PT_main_panel.draw()
4. Use the expand property with a toggle button
"""

import bpy

# Panel classes are currently not registered
# The addon uses collapsible sections in the main panel instead
classes = ()


def register():
    # No panels to register - using collapsible sections instead
    pass


def unregister():
    # No panels to unregister
    pass
