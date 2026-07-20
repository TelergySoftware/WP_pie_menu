import bpy
from .tgr_weight_paint_operators import (
    TGR_OT_ActivateBrush,
    TGR_OT_LoadWPBrushes,
    TGR_OT_WP_CleanUp,
)

OPERATOR_CLASSES = [
    TGR_OT_ActivateBrush,
    TGR_OT_LoadWPBrushes,
    TGR_OT_WP_CleanUp,
]

def register():
    for cls in OPERATOR_CLASSES:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(OPERATOR_CLASSES):
        bpy.utils.unregister_class(cls)