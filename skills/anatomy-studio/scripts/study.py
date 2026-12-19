"""Compare horizontal sections in world coordinates without modifying the mesh."""
import argparse,sys,json,math
from pathlib import Path
import bpy
p=argparse.ArgumentParser()
p.add_argument('--mesh',required=True)
p.add_argument('--out',type=Path,required=True)
p.add_argument('--levels',type=float,nargs='+',required=True)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
ob=bpy.context.scene.objects[a.mesh].evaluated_get(bpy.context.evaluated_depsgraph_get())
me=ob.to_mesh()
me.calc_loop_triangles()
v=[ob.matrix_world@pt.co for pt in me.vertices]
tri=[tuple(t.vertices) for t in me.loop_triangles]
ob.to_mesh_clear()
x,y,z=zip(*v)
s=300/max(max(x)-min(x),max(y)-min(y))
cx,cy=(min(x)+max(x))/2,(min(y)+max(y))/2
out=[]
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="{370*len(a.levels)}" style="background:#102132">']
for n,h in enumerate(a.levels):
 if not math.isfinite(h):p.error('Finite Z required')
 seg=[]
 for f in tri:
  pts=[]
  for i,j in zip(f,f[1:]+f[:1]):
   if (z[i]<=h)!=(z[j]<=h):
    t=(h-z[i])/(z[j]-z[i])
    pts.append((x[i]+t*(x[j]-x[i]),y[i]+t*(y[j]-y[i])))
  if len(pts)==2 and math.dist(*pts)>1e-9:seg.append(pts)
 if not seg:p.error(f'No section at {h}')
 xx,yy=zip(*(pt for line in seg for pt in line))
 w,d=max(xx)-min(xx),max(yy)-min(yy)
 out.append(dict(z=h,width=w,depth=d,total_segment_length=sum(math.dist(*line) for line in seg),segments=len(seg)))
 svg.append(f'<g transform="translate(200,{n*370+192})"><path d="M-165,0 H165 M0,-162 V162" stroke="#456079"/><text x="-174" y="-167" fill="white" font-family="sans-serif" font-size="14">Z {h:g}   /   width {w:.4f}   /   depth {d:.4f}</text>')
 def xy(pt):return f'{(pt[0]-cx)*s:.3f},{(cy-pt[1])*s:.3f}'
 svg.append('<path stroke="#56e3ce" stroke-width="2" fill="none" d="'+''.join('M'+xy(l)+'L'+xy(r) for l,r in seg)+'"/></g>')
a.out.mkdir(parents=True,exist_ok=False)
(a.out/'sections.svg').write_text(''.join(svg)+'</svg>')
(a.out/'sections.json').write_text(json.dumps(out,indent=2))
