"""Sample evenly spaced stitch dashes along an authored world-space edge path."""
import bpy,sys,argparse,bisect
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--mesh',required=True)
p.add_argument('--path',type=int,nargs='+',required=True)
p.add_argument('--pitch',type=float,default=.005)
p.add_argument('--radius',type=float,default=.00025)
p.add_argument('--out',type=Path,required=True)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
ob=bpy.context.scene.objects[a.mesh]
if a.out.suffix.lower()!='.blend' or a.out.exists() or a.out.is_symlink():p.error('Choose a new .blend')
if not (0<a.radius<a.pitch/3 and len(a.path)>1 and min(a.path)>=0):p.error('Invalid size or path')
edges=set(ob.data.edge_keys)
if any(tuple(sorted((i,j))) not in edges for i,j in zip(a.path,a.path[1:])):p.error('Every pair must share a mesh edge')
m=ob.matrix_world
nm=m.to_3x3().inverted().transposed()
pts=[m@ob.data.vertices[i].co+(nm@ob.data.vertices[i].normal).normalized()*a.radius for i in a.path]
dist=[0.]
for u,v in zip(pts,pts[1:]):
 if (u-v).length<1e-9:p.error('Zero length edge')
 dist.append(dist[-1]+(u-v).length)
count=int(dist[-1]/a.pitch)
if not 1<=count<=5000:p.error('Adjust pitch to get 1 to 5000 stitches')
def point(x):
 i=bisect.bisect_right(dist,x)-1
 return pts[i].lerp(pts[i+1],(x-dist[i])/(dist[i+1]-dist[i]))
cu=bpy.data.curves.new('Stitch study','CURVE')
cu.dimensions='3D'
cu.bevel_depth=a.radius
cu.bevel_resolution=1
for i in range(count):
 start,end=[(i+t)*dist[-1]/count for t in (.17,.83)]
 path=[point(start),*pts[bisect.bisect_right(dist,start):bisect.bisect_left(dist,end)],point(end)]
 spline=cu.splines.new('POLY')
 spline.points.add(len(path)-1)
 for pt,v in zip(spline.points,path):pt.co=(*v,1)
st=bpy.data.objects.new('Stitches - unbound',cu)
bpy.context.scene.collection.objects.link(st)
bpy.ops.wm.save_as_mainfile(filepath=str(a.out.absolute()),copy=True)
print(count,'stitches')
