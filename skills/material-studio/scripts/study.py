"""Render controlled CPU previews of selected Blender meshes in a temporary scene."""
import bpy,sys,argparse,math
from mathutils import Vector
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--mesh',action='append',required=True)
p.add_argument('--out',type=Path,required=True)
p.add_argument('--size',type=int,default=320)
p.add_argument('--samples',type=int,default=6)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
if not 64<=a.size<=1024 or not 1<=a.samples<=64:p.error('Check size and sample count')
src=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
sc=bpy.data.scenes.new('Studio')
points=[]
for name in a.mesh:
 ev=src.objects[name].evaluated_get(dg)
 if ev.type!='MESH':p.error('Choose mesh objects')
 mesh=bpy.data.meshes.new_from_object(ev,depsgraph=dg)
 ob=bpy.data.objects.new('Preview',mesh)
 sc.collection.objects.link(ob)
 ob.matrix_world=ev.matrix_world.copy()
 for slot,original in zip(ob.material_slots,ev.material_slots):slot.material=original.material
 points.extend(ev.matrix_world@v.co for v in mesh.vertices)
lo,hi=(Vector([fn(pt[i] for pt in points) for i in range(3)]) for fn in (min,max))
center=(lo+hi)*.5
size=max(hi-lo)
if size<=0:p.error('Collapsed mesh')
def place(data,xyz):
 obj=bpy.data.objects.new('Study',data)
 sc.collection.objects.link(obj)
 obj.location=center+Vector(xyz)*size
 obj.rotation_euler=(center-obj.location).to_track_quat('-Z','Y').to_euler()
 return obj
sc.camera=place(bpy.data.cameras.new('Portrait'),(.43,-2.95,.1))
sc.camera.data.lens=72
sc.camera.data.clip_start=size*.001
sc.camera.data.clip_end=size*10
sc.render.engine='CYCLES'
sc.cycles.device='CPU'
sc.cycles.samples=a.samples
sc.cycles.use_denoising=False
sc.render.resolution_x=sc.render.resolution_y=a.size
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.render.use_compositing=False
sc.render.use_sequencer=False
sc.world=bpy.data.worlds.new('Neutral')
sc.world.use_nodes=True
sc.view_settings.view_transform='AgX'
white=(1,1,1)
lights=[place(bpy.data.lights.new('Light','AREA'),v).data for v in [(-1,-1.3,.85),(1,-1,.4),(0,.06,1.65),(1,.85,.6)]]
setups=[
 ('studio',.12,[70,35,0,50],1,white,white),
 ('overhead',.035,[0,4,145,0],.22,white,white),
 ('portrait',.17,[90,20,0,34],1.7,(1,.83,.72),(.66,.8,1)),
 ('daylight',.48,[120,10,25,0],.4,(1,.94,.81),(.68,.86,1)),
 ('club',.008,[1,1,0,4],.7,white,white),
 ('rave',.012,[95,65,0,130],.65,(1,.025,.4),(.025,.55,1))]
a.out.mkdir(parents=True,exist_ok=False)
for label,ambient,power,width,key,fill in setups:
 sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(ambient,ambient,ambient,1)
 for lamp,watts,rgb in zip(lights,power,[key,fill,white,fill]):
  lamp.energy=watts*size**2
  lamp.color=rgb
  lamp.size=width*size
 sc.render.filepath=str(a.out.resolve()/(label+'.png'))
 bpy.ops.render.render(write_still=True,scene=sc.name)
