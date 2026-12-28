# The pragmatic lisp logo, flat and in 3D, from one set of outlines.
#
# Write ../logo.svg, ../logo-small.svg and ../logo-on-light.svg:
#
#   python3 assets/logo/3d/logo.py
#
# Write logo.png (transparent), logo.glb and logo.usdz beside this file, or into
# OUT. Needs Blender 5.2:
#
#   blender -b --factory-startup -P assets/logo/3d/logo.py -- [OUT] [SIZE]
#
# Add --straight to write only logo-straight.png, seen from the front.
#
# y points up, and the logo is a little over three units tall.
import math, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
IVORY,RUST,AMBER='#F4F1EA','#B64B28','#E19748'
def rgb(h): return [int(h[i:i+2],16) for i in(1,3,5)]
def mix(a,b,t): return '#%02X%02X%02X'%tuple(round(x+(y-x)*t) for x,y in zip(rgb(a),rgb(b)))
SLATE='#3A414D'  # stands in for ivory on a light ground
RAMP={SLATE:('#6A7484','#1B1F26'),IVORY:('#FFFFFF','#A9AFBC'),RUST:('#E8693C','#7A2A16'),AMBER:('#FFC46B','#B96F27')}
def shade(base,n):
    "facet colour from its normal, lit from the upper left"
    l=(-.55,.72,.42); d=sum(a*b for a,b in zip(n,l)); d0=.42; hi,lo=RAMP[base]
    return mix(base,hi,min(1,(d-d0)/.42)) if d>d0 else mix(base,lo,min(1,(d0-d)/.75))
def normal(p):
    n=[0,0,0]
    for i,a in enumerate(p):
        b=p[(i+1)%len(p)]
        n[0]+=(a[1]-b[1])*(a[2]+b[2]); n[1]+=(a[2]-b[2])*(a[0]+b[0]); n[2]+=(a[0]-b[0])*(a[1]+b[1])
    s=math.sqrt(sum(x*x for x in n)) or 1; s=-s if n[2]<0 else s
    return [x/s for x in n]
def roof(outline,ridge,faces,color,h=.2,z=0,depth=.24):
    "faces index outline points 0..n-1, then ridge points n.."
    V=[(x,y,0) for x,y in outline]+[(x,y,h) for x,y in ridge]
    F=[(f,shade(color,normal([V[i] for i in f]))) for f in faces]
    return dict(V=V,n=len(outline),F=F,color=color,z=z,depth=depth)
def star_roof(outline,apex,color,**k):
    n=len(outline); return roof(outline,[apex],[(i,(i+1)%n,n) for i in range(n)],color,**k)
def strip(a,b,color,m=.5,**k):
    "two edges sharing their end points, with a ridge between them"
    n=len(a); mid=[tuple(p*(1-m)+q*m for p,q in zip(a[i],b[i])) for i in range(1,n-1)]
    out=list(a)+list(reversed(b[1:-1])); N=len(out); B=lambda i:0 if i==0 else n-1 if i==n-1 else N-i; M=lambda i:N+i-1
    f=[(0,1,M(1)),(B(1),0,M(1)),(n-2,n-1,M(n-2)),(n-1,B(n-2),M(n-2))]
    for i in range(1,n-2): f+=[(i,i+1,M(i+1),M(i)),(M(i),M(i+1),B(i+1),B(i))]
    return roof(out,mid,f,color,**k)
def arc(cx,cy,r,a0,a1,n): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def crescent(R,half,r2,n,flip=False,cx=0):
    "a parenthesis: outer circle R through +-half degrees, inner edge a circle of radius r2 through the same tips"
    tx,ty=R*math.cos(math.radians(half)),R*math.sin(math.radians(half)); c=tx-math.sqrt(r2*r2-ty*ty); g=math.degrees(math.asin(ty/r2))
    s=-1 if flip else 1; f=lambda P:[(s*(x+cx),y) for x,y in P]
    return f(arc(0,0,R,half,-half,n)),f(arc(c,0,r2,g,-g,n))
def logo():
    # a lambda between parentheses, with a guiding star beside its neck
    a,b=crescent(1.62,64,2.75,5); c,d=crescent(1.62,64,2.75,5,True)
    g=lambda P:[(.86*x-.04,.86*y) for x,y in P]
    lam=roof(g([(-.80,1.08),(-.34,1.08),(.05,.34),(.84,-1.08),(.36,-1.08),(-.19,-.06),(-.48,-1.08),(-.95,-1.08),(-.38,.27)]),g([(-.40,.66),(-.10,.14),(.42,-.72),(-.58,-.62)]),
        [(0,1,9),(1,2,10,9),(2,3,11,10),(3,4,11),(4,5,10,11),(5,6,12,10),(6,7,12),(7,8,10,12),(8,0,9,10)],IVORY,h=.2,depth=.3,z=.05)
    s=[]
    for i in range(8):
        t=math.radians(90-45*i); q=.20 if i%2 else (.60 if i%4==0 else .43); s.append((.52+q*math.cos(t),.46+q*math.sin(t)))
    return [strip(a,b,RUST),strip(c,d,RUST),lam,star_roof(s[::-1],(.52,.46),AMBER,h=.24,z=.14,depth=.3)]
def flat():
    path=lambda P: 'M'+' '.join('%.1f,%.1f'%p for p in P)+'Z'
    parts=logo(); al=[v[:2] for q in parts for v in q['V'][:q['n']]]
    x0,x1=min(p[0] for p in al),max(p[0] for p in al); y0,y1=min(p[1] for p in al),max(p[1] for p in al)
    for name,small,light in(('logo',0,0),('logo-small',1,0),('logo-on-light',0,1)):
        s=(1024-(24 if small else 80))/max(x1-x0,y1-y0); T=lambda p:(512+(p[0]-(x0+x1)/2)*s,512-(p[1]-(y0+y1)/2)*s)
        o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">','  <title>pragmatic lisp</title>']
        for q in parts:
            swap=light and q['color']==IVORY
            o.append('  <path fill="%s" d="%s"/>'%(SLATE if swap else q['color'],path([T(v) for v in q['V'][:q['n']]])))
            for F,c in [] if small else q['F']:
                if swap: c=shade(SLATE,normal([q['V'][i] for i in F]))
                o.append('  <path fill="%s" stroke="%s" stroke-width="1" stroke-linejoin="round" d="%s"/>'%(c,c,path([T(q['V'][i]) for i in F])))
        with open(os.path.join(HERE,'..',name+'.svg'),'w') as f: f.write('\n'.join(o)+'\n</svg>\n')
try: import bpy
except ImportError: flat(); sys.exit()
# --- 3D, inside Blender ----------------------------------------------------
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
straight='--straight' in args; args=[a for a in args if a!='--straight']
out=os.path.join(os.path.abspath(args[0]) if args else HERE,'logo-straight' if straight else 'logo')
res=int(args[1]) if len(args)>1 else 1400
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    g=sum(c)/3; c=[min(1,max(0,g+(x-g)*1.28)) for x in c]  # the lights wash colour out, so start richer
    return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
mats={}
def mat(h,rough=.32,glow=0):
    k=(h,rough,glow)
    if k not in mats:
        m=bpy.data.materials.new(h); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=rough
        b.inputs['Coat Weight'].default_value=.2; b.inputs['Coat Roughness'].default_value=.12
        if glow: b.inputs['Emission Color'].default_value=lin(h); b.inputs['Emission Strength'].default_value=glow
        mats[k]=m
    return mats[k]
root=bpy.data.objects.new('logo',None); sc.collection.objects.link(root)
def build(q):
    V,n,t=q['V'],q['n'],q['depth']/2
    v=[(x,y,z+t) for x,y,z in V]+[(x,y,-t) for x,y,_ in V[:n]]; m0=len(V); f=[]; mi=[]; names=[]
    def add(face,c):
        if c not in names: names.append(c)
        f.append(face); mi.append(names.index(c))
    for F,c in q['F']: add(F,c)
    for i in range(n): add((i,(i+1)%n,m0+(i+1)%n,m0+i),q['color'])
    add(tuple(m0+i for i in range(n)),q['color'])
    m=bpy.data.meshes.new('roof'); m.from_pydata(v,[],f)
    for c in names: m.materials.append(mat(c))
    for p,k in zip(m.polygons,mi): p.material_index=k
    import bmesh
    b=bmesh.new(); b.from_mesh(m); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(m); b.free()
    o=bpy.data.objects.new('roof',m); o.location.z=q['z']; o.parent=root; sc.collection.objects.link(o)
    b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=.15
for q in logo(): build(q)
rot=(0,0,0) if straight else (math.radians(-14),math.radians(-24),0); lens=70; dist=11.5
root.rotation_euler=rot
bpy.context.view_layer.update()
cam=bpy.data.cameras.new('c'); cam.lens=lens; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
co.location=(0,0,dist)
def area(loc,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.size=size; l.energy=e; l.color=col; o=bpy.data.objects.new('l',l); o.location=loc
    o.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
area((-4,5,6),3.5,520); area((6,1,5),4,210,(.85,.92,1)); area((0,-6,3),4,110,(1,.9,.8)); area((3,5,-5),3,300)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=.32
sc.render.engine='CYCLES'; sc.cycles.samples=96; sc.cycles.use_denoising=True
try:
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=True
    sc.cycles.device='GPU'
except Exception as e: print('CPU',e)
sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'
sc.render.resolution_x=sc.render.resolution_y=res; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
# frame the logo: fit its projected bounds
from bpy_extras.object_utils import world_to_camera_view as wv
dg=bpy.context.evaluated_depsgraph_get(); pts=[]
for o in root.children:
    e=o.evaluated_get(dg); m=e.to_mesh(); pts+=[e.matrix_world@v.co for v in m.vertices]; e.to_mesh_clear()
for _ in range(3):
    bpy.context.view_layer.update(); q=[wv(sc,co,p) for p in pts]; xs=[p.x for p in q]; ys=[p.y for p in q]
    cam.shift_x+=(min(xs)+max(xs))/2-.5; cam.shift_y+=(min(ys)+max(ys))/2-.5
    cam.lens*=.84/max(max(xs)-min(xs),max(ys)-min(ys))
sc.render.filepath=out+'.png'
bpy.ops.render.render(write_still=True)
if straight: sys.exit()
bpy.ops.object.select_all(action='DESELECT')
for o in root.children: o.select_set(True); bpy.context.view_layer.objects.active=o
bpy.ops.object.convert(target='MESH')
root.rotation_euler=(math.pi/2,0,0)  # upright in glTF and USD viewers
bpy.ops.object.select_all(action='DESELECT'); root.select_set(True)
for o in root.children: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=out+'.glb',export_apply=True,use_selection=True)
bpy.ops.wm.usd_export(filepath=out+'.usdz',selected_objects_only=True)
