"""Generate tileable weave data in tangent space. No input images required."""
from pathlib import Path
import numpy as np
from PIL import Image
import argparse
p=argparse.ArgumentParser()
p.add_argument('--out',type=Path,required=True)
p.add_argument('--size',type=int,default=512)
p.add_argument('--threads',type=int,default=32)
p.add_argument('--height',type=float,default=.08)
a=p.parse_args()
if not 64<=a.size<=2048 or not 2<=a.threads<=a.size//8 or a.threads%2 or not 0<a.height<=.5:p.error('Use 64-2048 pixels, an even thread count with at least 8 pixels each and height in (0,0.5]')
y,x=np.indices((a.size,a.size),dtype=np.float32)*np.pi*a.threads/a.size
u,v=np.cos(x),np.cos(y)
mix=.5+.5*np.tanh(4*u*v)
h=mix*u**2+(1-mix)*v**2
dy,dx=[(np.roll(h,-1,k)-np.roll(h,1,k))*.5*a.height*a.size/a.threads for k in (0,1)]
normal=np.stack([-dx,dy,np.ones_like(h)],axis=-1)
normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
a.out.mkdir(parents=True,exist_ok=False)
for name,data in [('normal-gl',.5+.5*normal),('height',h),('roughness',.82-.22*h)]:
 Image.fromarray(np.clip(data*255+.5,0,255).astype('uint8')).save(a.out/(name+'.png'))
