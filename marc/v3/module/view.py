import bpy as b, json
from pathlib import Path
from mathutils import Vector
from math import *
root=Path(__file__).parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.unit_settings.scale_length=.001;s.unit_settings.length_unit='MILLIMETERS'
def material(n,c,rough=.42,metal=0):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 k=m.node_tree.nodes.get('Principled BSDF').inputs
 k['Base Color'].default_value=(*c,1);k['Metallic'].default_value=metal;k['Roughness'].default_value=rough
 return m
iv=material('ivory',(.91,.84,.70))
colors=dict(ivory=iv,sage=material('sage',(.29,.47,.43)),rubber=material('tyre',(.028,.026,.025),.64),dark=material('case',(.021,.043,.065)),steel=material('satin',(.47,.52,.55),.28,.72),brass=material('brass',(.88,.46,.13),.29,.62),pcb=material('pcb',(.03,.23,.15)))
meta=json.loads((root/'scene.json').read_text());parts={}
for name,(colour,j,printed,flip) in meta.items():
 b.ops.wm.stl_import(filepath=str(root/'scene'/(name+'.stl')),use_scene_unit=False)
 ob=b.context.object;ob.name=name;parts[name]=ob;ob.rotation_euler.x=pi/2
 ob.data.materials.append(colors[colour])
 mod=ob.modifiers.new('Display bevel','BEVEL');mod.width=.42 if printed else .16;mod.segments=3;mod.harden_normals=True
 ob.modifiers.new('Normals','WEIGHTED_NORMAL')
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,w,size in [((-140,-290,440),4500000,340),((350,-100,240),1900000,350),((50,400,290),3700000,310)]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=w;o.data.size=size;aim(o,(46,0,0))
s.world=b.data.worlds.new('Light');s.world.color=(.58,.61,.65)
b.ops.mesh.primitive_plane_add(size=10000,location=(0,0,-34))
b.context.object.data.materials.append(material('sand',(.56,.509,.45)))
b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.type='ORTHO';cam.data.clip_end=3000
s.render.engine='CYCLES';s.cycles.samples=7;s.cycles.use_denoising=True;s.render.resolution_percentage=100
s.render.resolution_x=1320;s.render.resolution_y=890
for f,(title,dx,dy,dz,size,spread) in enumerate([('Exploded',-485,-276,294,310,14),('Assembled',-230,-460,154,196,0),('Open',-136,-485,212,198,0)],1):
 for n,o in parts.items():
  layer=meta[n][1]
  o.location.y=-(layer-2)*spread
  o.hide_render=o.hide_viewport=(f==3 and (layer>=6 or n.startswith('07_')))
  for prop in ['location','hide_render','hide_viewport']:o.keyframe_insert(data_path=prop,frame=f)
 target=(46,-4,1 if f!=1 else -3)
 cam.location=Vector(target)+Vector((dx,dy,dz));aim(cam,target);cam.data.ortho_scale=size
 for prop in ['location','rotation_euler']:cam.keyframe_insert(data_path=prop,frame=f)
 cam.data.keyframe_insert(data_path='ortho_scale',frame=f)
 s.timeline_markers.new(title,frame=f)
s.frame_end=3;s.frame_set(1);b.context.preferences.filepaths.save_version=0
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA';sp.shading.color_type='MATERIAL'
b.ops.wm.save_as_mainfile(filepath=str(root/'Wheel-module.blend'))
for marker in s.timeline_markers:
 s.frame_set(marker.frame);s.render.filepath=str(root/(marker.name+'.png'));b.ops.render.render(write_still=True)
