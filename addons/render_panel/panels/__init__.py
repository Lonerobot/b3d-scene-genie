"""
Modular Panels for Render Setup

This directory contains modular sub-panels that can be loaded into the main render panel.

To add a new panel module:
1. Create a new .py file in this directory
2. Define your panel class with bl_parent_id = "RENDER_PT_main_panel"
3. Import and register it in this __init__.py file
"""

import bpy

# Example panel imports
from .example_tools_panel import RENDER_PT_example_tools

# Collect all panel classes to register
classes = (
    # Add your panel classes here
    RENDER_PT_example_tools,  # Example panel - remove or replace with your own
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
