import bpy

# =============================================================================
# Modular Sub-Panel System
# =============================================================================
# To add a new sub-panel:
# 1. Create a class that inherits from bpy.types.Panel
# 2. Set bl_parent_id = "RENDER_PT_main_panel"
# 3. Set a unique bl_idname
# 4. Add the class to the 'classes' tuple at the bottom
# =============================================================================

# Main Render Panel (Parent)
class RENDER_PT_main_panel(bpy.types.Panel):
    """Main render tools panel"""
    bl_label = "Render Setup"
    bl_idname = "RENDER_PT_main_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Render Setup'
    bl_order = 1

    def draw(self, context):
        layout = self.layout
        layout.label(text="Render Tools", icon='RENDER_STILL')


# =============================================================================
# Sub-Panels (Modular)
# =============================================================================

# Step 2: UIList Class for View Layers
class VIEWLAYER_UL_list(bpy.types.UIList):
    def draw_item(self, context, layout, data, item, icon, active_data, active_propname, index):
        scene = context.scene
        view_layer_name = item.name
        
        # Get the actual view layer object
        if view_layer_name in scene.view_layers:
            vl = scene.view_layers[view_layer_name]
            
            # Check if single layer mode is active
            single_layer_mode = scene.render.use_single_layer
            is_active_layer = view_layer_name == context.view_layer.name
            
            # Icon to show if this is the active view layer
            icon_value = 'RESTRICT_VIEW_OFF' if is_active_layer else 'RESTRICT_VIEW_ON'
            
            if self.layout_type in {'DEFAULT', 'COMPACT'}:
                row = layout.row(align=True)
                
                # Layer name with icon - always editable via prop
                row.prop(vl, "name", text="", emboss=False, icon=icon_value)
                
                # If single layer mode is on and this isn't the active layer, show disabled
                if single_layer_mode and not is_active_layer:
                    row.label(text="", icon='CANCEL')
                    row.enabled = False
                else:
                    # Toggle for "use for rendering"
                    row.prop(vl, "use", text="", icon='RESTRICT_RENDER_OFF' if vl.use else 'RESTRICT_RENDER_ON', emboss=False)
                    
            elif self.layout_type == 'GRID':
                layout.alignment = 'CENTER'
                layout.label(text=view_layer_name, icon=icon_value)


# Sub-Panel: View Layer Switcher
class RENDER_PT_view_layer_switcher(bpy.types.Panel):
    """View Layer Switcher sub-panel"""
    bl_label = "View Layer Switcher"
    bl_idname = "RENDER_PT_view_layer_switcher"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Render Setup'
    bl_parent_id = "RENDER_PT_main_panel"
    bl_order = 10

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        view_layer_count = len(scene.view_layers)
        num_rows = min(view_layer_count, 7)
        
        # Header box with info and controls
        box = layout.box()
        
        # Render single layer option
        row = box.row()
        row.prop(scene.render, "use_single_layer", text="Render Single Layer Only")
        
        # View layer list with add/remove buttons
        row = layout.row()
        row.template_list(
            "VIEWLAYER_UL_list", "",
            scene, "view_layer_switcher_collection",
            scene, "view_layer_switcher_index",
            type='DEFAULT',
            columns=1,
            maxrows=num_rows
        )
        
        # Add/Remove buttons column
        col = row.column(align=True)
        col.operator("viewlayer.add_and_refresh", text="", icon='ADD')
        col.operator("viewlayer.remove_and_refresh", text="", icon='REMOVE')       




classes = (
    RENDER_PT_main_panel,
    VIEWLAYER_UL_list,
    RENDER_PT_view_layer_switcher,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in classes:
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()
    