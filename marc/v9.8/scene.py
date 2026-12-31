"""Run with V9.2 blend open."""
import bpy as b,math
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
obs=b.data.objects
for k in ['pack -41','pack 1','Pack bridge','Wire Pack mock lead','A8 Pack','A8 Drive BEC','85 rocker lead']:
 b.data.objects.remove(obs[k],do_unlink=True)
for tag,color in [('Dummy',(.03,.25,.38)),('Saddle',(.99,.35,.04)),('Reserve',(.12,.46,.27)),('Lead',(.1,.1,.1)),('Jack',(.2,.13,.45)),('Fuse',(.9,.5,.02)),('Switch',(.2,.45,.9)),('Battery',(.8,.05,.01)),('Input',(.8,.05,.01)),('Fused',(.8,.05,.01)),('Output',(.8,.05,.01)),('Return',(.03,.03,.04)),('Tub',None)]:
 o=obs['A8 Tub']
 if color:
  o=o.copy();s.collection.objects.link(o);o.name='98 '+tag
  mat=b.data.materials.new(tag);mat.use_nodes=True;mat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value=(*color,1)
 else:mat=o.active_material
 b.ops.wm.stl_import(filepath=str(D/'geometry'/(tag+'.stl')),use_scene_unit=False)
 a=b.context.object;o.data=a.data;o.data.materials.append(mat);o.active_material=mat
 b.data.objects.remove(a,do_unlink=True)
b.data.texts['START HERE'].write('\nV9.8 nominal pack fit only. Power routing gauges only, no powered release.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V9.8.blend'))
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=7;s.render.resolution_x=1200;s.render.resolution_y=860
def shot(n,names,eye,target,width):
 for obj in s.objects:
  if obj.type=='MESH':
   obj.animation_data_clear();obj.hide_render=obj.name not in names
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
parts=['A8 Tie','A8 Tub','R motor','L motor','R encoder','L encoder','R inner','L inner','A8 Pack']
parts=parts[:-1]+['98 Dummy','98 Saddle','98 Reserve','98 Lead']
parts+=['98 '+k for k in 'Jack Fuse Switch Battery Input Fused Output Return'.split()]
shot('Power',parts,(36,0,340),(33,0,0),220)
shot('Routes',[k for k in parts if k not in ['98 Dummy','98 Saddle','98 Lead']],(46,-100,340),(33,0,0),216)
