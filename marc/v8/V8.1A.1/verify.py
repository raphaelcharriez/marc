import bpy as b
s=b.context.scene
assert [o.name for o in s.objects if 'ST3215' in o.name]==['R ST3215']
assert not [o.name for o in s.objects if 'spring' in o.name or o.name.startswith('Wire ')]
def center(n):return b.data.objects[n].matrix_world@b.data.objects[n].data.vertices[0].co
s.frame_set(1);a=center('R tire');h=center('20_bezel')
for f in (24,48,145,197):
 s.frame_set(f);assert (a-center('R tire')).length<.001 and (h-center('20_bezel')).length>0.1
print('PASS',len(s.objects),'objects, single ST3215, fixed wheel frame, mobile bezel')
assert sum(o.get('Revision')=='V8.1A.1' for o in s.objects)==27
assert not any('10_carrier' in o.name for o in s.objects)
print('27 revised parts, no superseded carriers')
