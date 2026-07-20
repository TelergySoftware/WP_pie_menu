import bpy

# Import all UI classes
import ui, operators

# Keymap references
keymaps = []

def register():
    # Register classes
    ui.register()
    operators.register()
        
    # Add keymaps
    wm = bpy.context.window_manager
    # Add new Keymap
    km = wm.keyconfigs.addon.keymaps.new(name='3D View', space_type='VIEW_3D')
    # Add new Keymap items to call the WPM_MT_Pie_Menu
    kmi = km.keymap_items.new('wm.call_menu_pie', 'D', 'PRESS')
    kmi.properties.name = 'WPM_MT_Pie_Menu'
    kmi.active = True
    keymaps.append((km, kmi))
    
    km = wm.keyconfigs.addon.keymaps.new(name='3D View', space_type='VIEW_3D')
    kmi = km.keymap_items.new('wm.call_menu_pie', 'D', 'PRESS', shift=True)
    kmi.properties.name = 'WPM_MT_Brush_Options_Pie_Menu'
    kmi.active = True
    keymaps.append((km, kmi))
    
    km = wm.keyconfigs.addon.keymaps.new(name='3D View', space_type='VIEW_3D')
    kmi = km.keymap_items.new('wm.call_menu_pie', 'X', 'PRESS')
    kmi.properties.name = 'WPM_MT_Options_Pie_Menu'
    kmi.active = True
    keymaps.append((km, kmi))

def unregister():

     # Clear keymaps
    for km, kmi in keymaps:
        km.keymap_items.remove(kmi)
    keymaps.clear()
    
    operators.unregister()
    ui.unregister()
