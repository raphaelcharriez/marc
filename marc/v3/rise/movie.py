import bpy as b
from pathlib import Path
s=b.context.scene
s.render.engine='BLENDER_WORKBENCH'
sh=s.display.shading
sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_cavity=True;sh.cavity_type='WORLD'
sh.show_specular_highlight=True
s.display.render_aa='8'
s.view_settings.view_transform='Standard'
s.render.image_settings.file_format='PNG'
s.render.filepath=str(Path(__file__).parent/'frames')+'/'
b.ops.render.render(animation=True)
