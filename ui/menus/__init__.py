import bpy
# Add all classes from the menus package here.
from .wpm_pie_menu import TGR_MT_WP_Extras_PieMenu, TGR_MT_WP_PieMenu


def register():
    bpy.utils.register_class(TGR_MT_WP_PieMenu)
    bpy.utils.register_class(TGR_MT_WP_Extras_PieMenu)

def unregister():
    bpy.utils.unregister_class(TGR_MT_WP_Extras_PieMenu)
    bpy.utils.unregister_class(TGR_MT_WP_PieMenu)