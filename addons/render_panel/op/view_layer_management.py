"""View layer management operators with automatic refresh"""
import bpy


class OT_VIEWLAYER_Add(bpy.types.Operator):
    """Add a new view layer and refresh the list"""
    bl_idname = "viewlayer.add_and_refresh"
    bl_label = "Add View Layer"
    bl_description = "Add a new view layer"
    bl_options = {'REGISTER', 'UNDO'}
    
    # Add the same properties as the built-in operator
    type: bpy.props.EnumProperty(
        items=[
            ('NEW', "New", "Add a new view layer"),
            ('COPY', "Copy Settings", "Copy settings from the current view layer"),
            ('EMPTY', "Blank", "Add a new view layer with blank settings"),
        ],
        name="Type",
        description="Type of view layer to add",
        default='NEW',
    )

    def execute(self, context):
        # Call the built-in add operator with the type parameter
        bpy.ops.scene.view_layer_add(type=self.type)
        
        # Refresh the view layer list
        from ..properties import update_view_layers
        update_view_layers(context.scene)
        
        return {'FINISHED'}
    
    def invoke(self, context, event):
        # Show menu with options
        return context.window_manager.invoke_props_dialog(self)


class OT_VIEWLAYER_Remove(bpy.types.Operator):
    """Remove the selected view layer and refresh the list"""
    bl_idname = "viewlayer.remove_and_refresh"
    bl_label = "Remove View Layer"
    bl_description = "Remove the selected view layer"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        # Can't remove if only one view layer exists
        return len(context.scene.view_layers) > 1

    def execute(self, context):
        # Call the built-in remove operator
        bpy.ops.scene.view_layer_remove()
        
        # Refresh the view layer list
        from ..properties import update_view_layers
        update_view_layers(context.scene)
        
        return {'FINISHED'}
