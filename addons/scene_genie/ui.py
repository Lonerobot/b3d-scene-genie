import bpy

# =============================================================================
# Collapsible Section System (Shotput-style)
# =============================================================================
# To add a new section:
# 1. Add a BoolProperty to properties.py (e.g., expand_my_section_ui)
# 2. Add a draw method in this file (e.g., draw_my_section)
# 3. Call the draw method in RENDER_PT_main_panel.draw()
# 4. Use the expand property to show/hide with a toggle button
# =============================================================================

# =============================================================================
# UIList Classes
# =============================================================================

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


# =============================================================================
# Main Panel with Collapsible Sections
# =============================================================================

class RENDER_PT_main_panel(bpy.types.Panel):
    """Main SceneGenie panel with collapsible sections"""
    bl_label = "SceneGenie"
    bl_idname = "SCENEGIE_PT_main_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Scene Tools'
    bl_order = 1

    def draw_view_layers_section(self, layout, scene):
        """Draw view layer switcher collapsible section"""
        box = layout.box()
        
        # Header with toggle
        row = box.row()
        expand = scene.expand_view_layers_ui
        row.prop(scene, "expand_view_layers_ui",
                icon="TRIA_DOWN" if expand else "TRIA_RIGHT",
                icon_only=True, emboss=False)
        row.label(text="View Layer Switcher", icon='RENDERLAYERS')
        
        if not expand:
            return
        
        # Content
        view_layer_count = len(scene.view_layers)
        num_rows = min(view_layer_count, 7)
        
        # Render single layer option
        row = box.row()
        row.prop(scene.render, "use_single_layer", text="Render Single Layer Only")
        
        # View layer list with add/remove buttons
        row = box.row()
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
    
    # def draw_example_tools_section(self, layout, scene):
    #     """Draw example tools collapsible section"""
    #     box = layout.box()
        
    #     # Header with toggle
    #     row = box.row()
    #     expand = scene.expand_example_tools_ui
    #     row.prop(scene, "expand_example_tools_ui",
    #             icon="TRIA_DOWN" if expand else "TRIA_RIGHT",
    #             icon_only=True, emboss=False)
    #     row.label(text="Example Tools", icon='TOOL_SETTINGS')
        
    #     if not expand:
    #         return
        
    #     # Content
    #     box.label(text="Scene Info:", icon='INFO')
    #     box.label(text=f"Name: {scene.name}")
    #     box.label(text=f"View Layers: {len(scene.view_layers)}")
        
    #     box.separator()
    #     box.label(text="Render Settings:", icon='RENDER_STILL')
    #     box.prop(scene.render, "resolution_percentage", text="Resolution %")
    #     box.prop(scene.render, "use_file_extension")

    def validate_crop_data(self, context):
        """Check if stored crop border values match the current scene render borders"""
        scene = context.scene
        props = scene.scene_genie
        if scene.render.border_min_x != props.border_min_x:
            return False
        elif scene.render.border_max_x != props.border_max_x:
            return False
        elif scene.render.border_min_y != props.border_min_y:
            return False
        elif scene.render.border_max_y != props.border_max_y:
            return False
        return True

    def text_row(self, parent, text, icon, label, factor):
        """Helper to draw a two-column split label row"""
        split = parent.split(factor=factor)
        split.label(text=text, icon=icon)
        split.label(text=label)

    def draw_crop_tools_section(self, layout, scene, context):
        """Draw render region / crop tools collapsible section"""
        box = layout.box()
        rsp = scene.scene_genie
        border_active = scene.render.use_border

        # Header with toggle
        row = box.row()
        expand = scene.expand_crop_tools_ui
        row.prop(scene, "expand_crop_tools_ui",
                icon="TRIA_DOWN" if expand else "TRIA_RIGHT",
                icon_only=True, emboss=False)
        row.label(text="Render Region", icon='SELECT_INTERSECT')

        if not expand:
            return

        # Status / info row
        if not border_active:
            box.label(text="No render border set", icon='INFO')
        elif rsp.crop_enabled and not self.validate_crop_data(context):
            self.text_row(box, "Resave Needed :", 'ERROR',
                          'Stored crop data is different to the scene.', 0.35)

        # Save / Restore crop buttons — Save disabled if no border active, Restore disabled if no stored data
        grid = box.grid_flow(columns=2, align=True)
        save_row = grid.row(align=True)
        save_row.enabled = border_active
        save_row.operator("tl.store_render_crop", icon='COPYDOWN')
        restore_row = grid.row(align=True)
        restore_row.enabled = rsp.crop_enabled
        restore_row.operator("tl.retrieve_render_crop", icon='PASTEDOWN')

        # Keyboard shortcut hints
        hint_col = box.column(align=True)
        hint_col.scale_y = 1.0
        hint_col.label(text="Ctrl+B — Set render region", icon='MOUSE_LMB_DRAG')        
        box.separator(factor=0.5)
        hint_col.label(text="Ctrl+Alt+B — Clear render region", icon='CANCEL')

        # Set crop from viewport selection
        inflate_row = box.row(align=True)
        inflate_row.prop(rsp, "crop_from_sel_inflation", slider=True)
        sel_row = box.row(align=True)
        sel_row.enabled = bool(context.selected_objects)
        sel_row.operator("tl.set_crop_from_selection", icon='OBJECT_ORIGIN')

        box.separator(factor=0.25)

        # Crop info display
        if rsp.crop_enabled:
            box.label(text=f"Crop Region :  [{rsp.crop_width} x {rsp.crop_height}]", icon='SELECT_INTERSECT')
            box.label(text=f"Render Size :  [{scene.render.resolution_x} x {scene.render.resolution_y}]", icon='OUTPUT')
        else:
            box.label(text="No crop data stored", icon='SELECT_INTERSECT')

        box.separator(factor=0.25)

        # Import / Export
        box.label(text='Import / Export', icon='FILE')
        io_grid = box.grid_flow(columns=2, align=True)
        io_grid.operator("tl.load_preset_from_file", icon='FILE_FOLDER')
        io_grid.operator("tl.save_preset_to_file", icon='FILE_CACHE')
        if rsp.crop_enabled:
            box.operator("tl.create_nuke_transform_node", icon='NODETREE', text="Copy Nuke Transform Node")

        box.separator(factor=0.25)

        # Fine adjustment sub-panel toggle
        row = box.row()
        expand_adj = scene.expand_crop_adjustment_ui
        row.prop(scene, "expand_crop_adjustment_ui",
                icon="TRIA_DOWN" if expand_adj else "TRIA_RIGHT",
                icon_only=True, emboss=False)
        row.label(text='Fine Adjustment')

        if expand_adj:
            col = box.column(align=True)
            col.label(text="Don't forget to store any changes you make here", icon='HEART')
            
            col.label(text="Select the camera to make visual adjustments", icon='CAMERA_DATA')
            
            grid = col.grid_flow(columns=2, align=True)
            grid.prop(scene.render, "border_min_x", text='Min X')
            grid.prop(scene.render, "border_max_y", text='Max Y')
            grid.prop(scene.render, "border_min_y", text='Min Y')
            grid.prop(scene.render, "border_max_x", text='Max X')
    
    def draw(self, context):
        layout = self.layout
        scene = context.scene
        
        # Draw all collapsible sections
        self.draw_view_layers_section(layout, scene)
        # self.draw_example_tools_section(layout, scene)
        self.draw_crop_tools_section(layout, scene, context)


classes = (
    VIEWLAYER_UL_list,
    RENDER_PT_main_panel,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in classes:
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()
    