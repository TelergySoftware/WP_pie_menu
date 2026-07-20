import bpy

# Import all UI classes
from . import ui, operators

# Keymap references
keymaps = []

def register():
    # Register classes
    ui.register()
    operators.register()
        
    # Add keymaps
    wm = bpy.context.window_manager
    # Add new Keymap
    km = wm.keyconfigs.addon.keymaps.new(name='Weight Paint', space_type='EMPTY')
    # Add new Keymap items to call the TGR_MT_WP_PieMenu
    kmi = km.keymap_items.new('wm.call_menu_pie', 'D', 'PRESS')
    kmi.properties.name = 'TGR_MT_WP_PieMenu'
    kmi.active = True
    keymaps.append((km, kmi))
    
    km = wm.keyconfigs.addon.keymaps.new(name='Weight Paint', space_type='EMPTY')
    kmi = km.keymap_items.new('wm.call_menu_pie', 'X', 'PRESS')
    kmi.properties.name = 'TGR_MT_WP_Extras_PieMenu'
    kmi.active = True
    keymaps.append((km, kmi))

def unregister():

     # Clear keymaps
    for km, kmi in keymaps:
        km.keymap_items.remove(kmi)
    keymaps.clear()
    
    operators.unregister()
    ui.unregister()
