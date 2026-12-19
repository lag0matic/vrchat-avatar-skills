"""Blender background review. Only writes a new report directory."""
import argparse, json, math, struct, sys, zlib
from pathlib import Path
import bpy
from mathutils import Vector, Euler
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

def png(path, w, h, rgb):
    def chunk(tag, data):
        return struct.pack('>I', len(data))+tag+data+struct.pack('>I', zlib.crc32(tag+data))
    rows = b''.join(b'\0'+rgb[y*w*3:(y+1)*w*3] for y in range(h))
    with path.open('xb') as f:
        f.write(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))
                +chunk(b'IDAT',zlib.compress(rows))+chunk(b'IEND',b''))

def snapshot(objects):
    bpy.context.view_layer.update()
    graph=bpy.context.evaluated_depsgraph_get()
    points,faces,edges,triangles=[],[],[],[]
    for ob in objects:
        ev=ob.evaluated_get(graph)
        me=ev.to_mesh()
        try:
            offset=len(points)
            points.extend(ev.matrix_world @ v.co for v in me.vertices)
            me.calc_loop_triangles()
            faces.extend(tuple(offset+i for i in p.vertices) for p in me.polygons)
            triangles.extend(tuple(offset+i for i in p.vertices) for p in me.loop_triangles)
            edges.extend(tuple(offset+i for i in e.vertices) for e in me.edges)
        finally:
            ev.to_mesh_clear()
    if not faces: raise ValueError('No evaluated faces')
    return points,faces,edges,triangles

def stats(vals):
    a=sorted(vals)
    return dict(median=a[len(a)//2],p95=a[int(.95*(len(a)-1))],maximum=a[-1]) if a else None

def symmetry(pts,plane):
    tree=KDTree(len(pts))
    for i,p in enumerate(pts): tree.insert(p,i)
    tree.balance()
    return stats(tree.find((2*plane-x,y,z))[2] for x,y,z in pts)

def metrics(pts,edges,rest):
    strains=[]
    for i,(a,b) in enumerate(edges):
        length=(rest[a]-rest[b]).length
        if length>1e-8:
            strains.append(((pts[a]-pts[b]).length/length,i))
    return dict(displacement=stats((a-b).length for a,b in zip(pts,rest)),
                length_ratio=stats(x for x,i in strains),
                shortest_ratio=min(strains)[0] if strains else None,
                extreme_edges=[dict(vertices=edges[i],ratio=x,position=list((pts[edges[i][0]]+pts[edges[i][1]])*.5))
                    for x,i in sorted(strains,key=lambda t:abs(t[0]-1),reverse=True)[:6]])

def draw(pts,faces,edges,center,span,n,base):
    tree=BVHTree.FromPolygons(pts,faces,all_triangles=True)
    normals=[Vector((0,0,0)) for p in pts]
    for f in faces:
        a=pts[f[0]]
        normal=sum(((pts[f[i]]-a).cross(pts[f[i+1]]-a) for i in range(1,len(f)-1)),Vector()).normalized()
        for i in f: normals[i]+=normal
    for v in normals:v.normalize()
    angles=[0.]*len(pts)
    for a,b in edges:
        theta=math.degrees(normals[a].angle(normals[b],0.))
        angles[a]=max(angles[a],theta)
        angles[b]=max(angles[b],theta)
    w=n*4
    image=bytearray(bytes((27,32,42))*(w*n*3))
    mask=bytearray(w*n)
    def color(i,c):image[i*3:i*3+3]=bytes(c)
    up=Vector((0,0,1))
    for col,deg in enumerate((0,45,90,180)):
        t=math.radians(deg)
        right=Vector((math.cos(t),math.sin(t),0))
        look=Vector((-math.sin(t),math.cos(t),0))
        light=(up*.72-look*.8-right*.56).normalized()
        for y in range(n):
            start=center-look*span*2+up*(span*(.5-(y+.5)/n))
            for x in range(n):
                i=y*w+col*n+x
                loc,normal,idx,_=tree.ray_cast(start+right*(span*((x+.5)/n-.5)),look)
                if idx is not None:
                    mask[i]=1
                    f=faces[idx]
                    a,b,c=(pts[j]-loc for j in f)
                    weights=(b.cross(c).length,c.cross(a).length,a.cross(b).length)
                    if not sum(weights):continue
                    avg=sum((normals[j]*v for j,v in zip(f,weights)),Vector()).normalized()
                    value=int(58+152*max(0,min(1,avg.dot(light))))
                    color(i,(value+9,value+4,value))
                    k=min(1,sum(angles[j]*v for j,v in zip(f,weights))/sum(weights)/45)
                    color(i+2*w*n,(int(33+217*k),int(141-73*k),int(187-145*k)))
                    color(i+w*n,(255,165,66) if base is not None and not base[i] else (222,229,237))
                elif base is not None and base[i]:color(i+w*n,(65,186,235))
    return image,mask,stats(angles)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--mesh',action='append',required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--poses',type=Path)
    p.add_argument('--mirror-x',type=float)
    p.add_argument('--size',type=int,default=240)
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
    if not 64<=args.size<=640: p.error('Use size 64 through 640')
    objects=[bpy.context.scene.objects[name] for name in args.mesh]
    if len(set(objects))!=len(objects) or any(o.type!='MESH' for o in objects):p.error('Choose distinct mesh objects')
    tests=json.loads(args.poses.read_text(encoding='utf-8-sig')) if args.poses else []
    if not isinstance(tests,list) or len(tests)>24:p.error('Expected an array of at most 24 poses')
    rest,faces,edges,tris=snapshot(objects)
    lo,hi=(Vector([op(v[j] for v in rest) for j in range(3)]) for op in (min,max))
    center=(lo+hi)*.5
    span=max(hi.z-lo.z,math.hypot(hi.x-lo.x,hi.y-lo.y))*1.18
    if span<=0:p.error('Collapsed mesh')
    result=dict(meshes=args.mesh,vertices=len(rest),triangles=len(tris),center=list(center),span=span,
                units='world Blender units',views=[0,45,90,180],poses=[])
    if args.mirror_x is not None:
        result.update(mirror_x=args.mirror_x,reflection_distance=symmetry(rest,args.mirror_x))
    args.out.mkdir(parents=True,exist_ok=False)
    base=None
    for num,test in enumerate([{'name':'as loaded'}]+tests):
        if set(test)-{'name','keys','bones'}:raise ValueError('Unknown pose fields')
        changes=[]
        try:
            for obj,params in test.get('keys',{}).items():
                ob=bpy.context.scene.objects[obj]
                if ob not in objects:raise ValueError('Key target must be selected')
                for name,val in params.items():
                    key=ob.data.shape_keys.key_blocks[name]
                    if not key.slider_min<=val<=key.slider_max:raise ValueError('Key outside slider limits')
                    changes.append((key,'value',key.value))
                    key.value=val
            for obj,params in test.get('bones',{}).items():
                for name,rot in params.items():
                    bone=bpy.context.scene.objects[obj].pose.bones[name]
                    changes.append((bone,'matrix_basis',bone.matrix_basis.copy()))
                    bone.matrix_basis=bone.matrix_basis @ Euler(tuple(map(math.radians,rot)),'XYZ').to_matrix().to_4x4()
            pts,f,e,tri=snapshot(objects) if num else (rest,faces,edges,tris)
            if len(pts)!=len(rest) or f!=faces or e!=edges:raise ValueError('Topology changed in pose '+str(num))
            row=metrics(pts,edges,rest)
            data,mask,angles=draw(pts,tri,edges,center,span,args.size,base)
            if base is None:base=mask
            row.update(request=test,normal_angle_degrees=angles,changed_pixels=sum(a!=b for a,b in zip(mask,base)),
                       possible_crop=any(abs((v-center).z)>=span*.5 or math.hypot(v.x-center.x,v.y-center.y)>=span*.5 for v in pts))
            if num and row['displacement']['maximum']<1e-7:row['warning']='No measurable movement. Inspect drivers, weights or empty keys.'
            png(args.out/f'{num:02d}.png',4*args.size,3*args.size,data)
            result['poses'].append(row)
        finally:
            for ob,attr,val in reversed(changes):setattr(ob,attr,val)
            bpy.context.view_layer.update()
    with (args.out/'report.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2,allow_nan=False)
    print('Foundry reports written:',len(result['poses']))

if __name__=='__main__':main()
