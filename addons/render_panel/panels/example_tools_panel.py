"""
Example Tools Panel - Template for creating modular sub-panels

This is a template showing how to create a modular sub-panel that loads
into the main Render Setup panel.
"""

import bpy


class RENDER_PT_example_tools(bpy.types.Panel):
    """Example tools sub-panel - shows how to add modular panels"""
    bl_label = "Example Tools"
    bl_idname = "RENDER_PT_example_tools"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Render Setup'
    bl_parent_id = "RENDER_PT_main_panel"  # This makes it a child of the main panel
    bl_order = 100  # Controls position (higher numbers appear lower)
    bl_options = {'DEFAULT_CLOSED'}  # Panel starts collapsed

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        
        # Example: Simple info display
        box = layout.box()
        box.label(text="Scene Info:", icon='INFO')
        box.label(text=f"Name: {scene.name}")
        box.label(text=f"View Layers: {len(scene.view_layers)}")
        
        # Example: Render settings quick access
        box = layout.box()
        box.label(text="Render Settings:", icon='RENDER_STILL')
        box.prop(scene.render, "resolution_percentage", text="Resolution %")
        box.prop(scene.render, "use_file_extension")


# This is what you'd add to panels/__init__.py:
# from .example_tools_panel import RENDER_PT_example_tools
# Then add RENDER_PT_example_tools to the classes tuple
