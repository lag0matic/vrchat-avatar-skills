"""Measure projected landmarks against pixel targets using the active camera."""
import argparse,sys,json,html,math,base64
from pathlib import Path
import bpy
from bpy_extras.object_utils import world_to_camera_view
p=argparse.ArgumentParser()
p.add_argument('--map',type=Path,required=True)
p.add_argument('--out',type=Path,required=True)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
a.map=a.map.absolute()
cfg=json.loads(a.map.read_text(encoding='utf-8-sig'))
sc=bpy.context.scene
cam=sc.camera
if cam is None or cam.data.type not in ('ORTHO','PERSP'):p.error('Set a perspective or orthographic camera')
w,h=cfg['size']
if w<=0 or h<=0 or abs(w/h-sc.render.resolution_x*sc.render.pixel_aspect_x/(sc.render.resolution_y*sc.render.pixel_aspect_y))>1e-4:p.error('Match camera and reference aspect ratios')
ref=(a.map.parent/cfg['reference']).resolve()
if not ref.is_relative_to(a.map.parent.resolve()) or ref.stat().st_size>20000000:p.error('Use a local PNG under 20 MB')
raw=ref.read_bytes()
if raw[:8]!=b'\x89PNG\r\n\x1a\n' or int.from_bytes(raw[16:20],'big')!=w or int.from_bytes(raw[20:24],'big')!=h:p.error('Incorrect PNG dimensions')
img=base64.b64encode(raw).decode()
a.out.mkdir(parents=True,exist_ok=False)
rows=[]
frames=cfg.get('frames',[sc.frame_current])
if not frames or len(frames)>48 or not cfg['points']:p.error('Use 1 to 48 frames and at least one point')
for i,frame in enumerate(frames):
 sc.frame_set(frame)
 dg=bpy.context.evaluated_depsgraph_get()
 data={}
 r=min(w,h)*.007
 svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><image width="{w}" height="{h}" href="data:image/png;base64,{img}"/>']
 for label,(name,index,x,y) in cfg['points'].items():
  if not (0<=x<w and 0<=y<h and index>=0):p.error('Invalid target or index')
  ob=sc.objects[name].evaluated_get(dg)
  if len(ob.data.vertices)!=len(sc.objects[name].data.vertices):p.error('Use stable topology')
  v=world_to_camera_view(sc,cam.evaluated_get(dg),ob.matrix_world @ ob.data.vertices[index].co)
  u,t=v.x*w,(1-v.y)*h
  if v.z<=0:p.error('Point behind camera')
  data[label]=dict(pixel=[u,t],target=[x,y],error_px=math.hypot(x-u,y-t),in_frame=0<=u<w and 0<=t<h)
  svg.append(f'<g><title>{html.escape(label)}</title><path stroke="white" stroke-width="{r/3}" d="M{x},{y} L{u},{t}"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#62ffff" stroke-width="{r/3}"/><circle cx="{u}" cy="{t}" r="{r*.55}" fill="#ff8947"/></g>')
 pairs={}
 for label,(left,right) in cfg.get('pairs',{}).items():
  pairs[label]={k:math.dist(data[left][k],data[right][k]) for k in ('pixel','target')}
 rows.append(dict(frame=frame,landmarks=data,distances_px=pairs))
 (a.out/f'{i:02d}.svg').write_text(''.join(svg)+'</svg>',encoding='utf8')
(a.out/'report.json').write_text(json.dumps(rows,indent=2,allow_nan=False))
