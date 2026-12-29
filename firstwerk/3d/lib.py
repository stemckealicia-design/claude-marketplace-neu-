import bpy, math, random, sys, os
import numpy as np
from mathutils import Vector as V, Matrix
S=os.path.dirname(os.path.abspath(__file__))
def reset(w,h,samples,transparent=False,world=(.62,.72,.80),ws=.75,scale=100):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'
    r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=scale
    c=s.cycles; c.device='CPU'; c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    c.use_denoising=True; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.caustics_reflective=False;c.caustics_refractive=False
    r.film_transparent=transparent; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if transparent else 'RGB'
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True
    b=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground')
    b.inputs[0].default_value=(*world,1); b.inputs[1].default_value=ws
    if not wd.node_tree.nodes.get('World Output'):
        o=wd.node_tree.nodes.new('ShaderNodeOutputWorld'); wd.node_tree.links.new(b.outputs[0],o.inputs[0])
    return s
def sun(d,strength=4,angle=1.2,color=(1,.93,.82)):
    l=bpy.data.lights.new('sun','SUN'); l.energy=strength; l.angle=math.radians(angle); l.color=color
    o=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(o)
    o.rotation_euler=V(d).to_track_quat('Z','Y').to_euler(); return o
def area(loc,target,size,energy,color=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.size=size;l.energy=energy;l.color=color
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(V(loc)-V(target)).to_track_quat('Z','Y').to_euler();return o
def cam(loc,target,lens=50,ortho=None,sx=0,sy=0,dof=None,f=4):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    c.lens=lens; c.shift_x=sx;c.shift_y=sy; c.clip_end=500
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    if dof: c.dof.use_dof=True;c.dof.focus_distance=dof;c.dof.aperture_fstop=f
    bpy.context.scene.camera=o; return o
def mat(name,build):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links
    b=next((x for x in n if x.type=='BSDF_PRINCIPLED'),None)
    if not b:
        b=n.new('ShaderNodeBsdfPrincipled'); o=n.new('ShaderNodeOutputMaterial'); l.new(b.outputs[0],o.inputs[0])
    build(n,l,b); return m
def ramp(n,l,src,stops):
    r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for el,(p,c) in zip(e,stops): el.position=p; el.color=(*c,1) if len(c)==3 else c
    l.new(src,r.inputs[0]); return r.outputs[0]
def noise(n,l,scale,detail=5,stretch=(1,1,1),rough=.6):
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch
    l.new(tc.outputs['Object'],mp.inputs[0]); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale
    t.inputs['Detail'].default_value=detail; t.inputs['Roughness'].default_value=rough; l.new(mp.outputs[0],t.inputs['Vector']); return t.outputs[0]
def rnd(n):
    a=n.new('ShaderNodeAttribute'); a.attribute_name='rnd'; return a.outputs['Fac']
def mixc(n,l,f,a,b,mode='MIX'):
    m=n.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type=mode
    fs=[i for i in m.inputs if i.type=='VALUE'][0]; ca,cb=[i for i in m.inputs if i.type=='RGBA'][:2]
    for v,s in((f,fs),(a,ca),(b,cb)):
        if hasattr(v,'links'): l.new(v,s)
        elif isinstance(v,(int,float)): s.default_value=v
        else: s.default_value=(*v,1)
    return [o for o in m.outputs if o.type=='RGBA'][0]
def bump(n,l,b,h,strength=.3,dist=.01):
    p=n.new('ShaderNodeBump'); p.inputs['Strength'].default_value=strength; p.inputs['Distance'].default_value=dist
    l.new(h,p.inputs['Height']); l.new(p.outputs[0],b.inputs['Normal'])
def slate_mat(a=(.03,.042,.052),c=(.085,.1,.118),rough=.42,moss=0):
    def f(n,l,b):
        col=ramp(n,l,rnd(n),[(0,a),(.75,tuple((x+y)/2 for x,y in zip(a,c))),(1,c)])
        nz=noise(n,l,3,8); col=mixc(n,l,.55,col,ramp(n,l,nz,[(.3,(.55,.55,.55)),(.7,(1.35,1.35,1.35))]),'MULTIPLY')
        if moss:
            mk=ramp(n,l,noise(n,l,1.1,9,rough=.72),[(.62-moss*.22,(0,0,0)),(.70-moss*.18,(1,1,1))])
            col=mixc(n,l,mk,col,ramp(n,l,noise(n,l,30,4),[(.3,(.05,.07,.015)),(.7,(.17,.19,.05))]))
        l.new(col,b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough if not moss else .85
        bump(n,l,b,noise(n,l,14,10,(1,.5,.5)),.5,.012)
    return mat('slate',f)
def plain(col,rough=.6,metal=0,bs=0,scale=40,var=0):
    def f(n,l,b):
        b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
        if var: l.new(mixc(n,l,1,col,ramp(n,l,rnd(n),[(0,(1-var,)*3),(1,(1+var,)*3)]),'MULTIPLY'),b.inputs['Base Color'])
        if bs: bump(n,l,b,noise(n,l,scale,6),bs,.01)
    return mat('p',f)
def metal(kind,age=None):
    C={'copper':((.80,.36,.20),1,.27),'zinc':((.40,.44,.47),.85,.42),'black':((.055,.062,.068),.6,.42),'brown':((.16,.066,.038),.75,.38),'alu':((.62,.64,.65),1,.35)}
    def f(n,l,b):
        if kind=='patina' or age is not None:
            t=2 if age is None else age   # 0 frisch, 1 braun, 2 gruen
            streak=noise(n,l,2.2,8,(3,.35,.35)); fine=noise(n,l,9,9)
            fresh=ramp(n,l,fine,[(.3,(.74,.31,.17)),(.7,(.84,.40,.23))])
            brown=ramp(n,l,streak,[(.3,(.055,.024,.017)),(.7,(.17,.072,.042))])
            green=ramp(n,l,fine,[(.25,(.10,.27,.22)),(.55,(.20,.45,.37)),(.8,(.36,.60,.50))])
            k1=max(0,min(1,t)); k2=max(0,min(1,t-1))
            def mask(k,src):
                w=.22; p=.30+(1-k)*.45
                if k<=0: return 0.
                if k>=1: return 1.
                return ramp(n,l,src,[(max(0,p-w/2),(0,0,0)),(min(1,p+w/2),(1,1,1))])
            c=mixc(n,l,k1**.8,fresh,brown); mk=mask(k2,streak); c=mixc(n,l,mk,c,green)
            l.new(c,b.inputs['Base Color'])
            m0=1-.45*k1
            mm=mixc(n,l,mk,(m0,)*3,(.05,)*3); rr=mixc(n,l,mk,(.24+.2*k1,)*3,(.78,)*3)
            l.new(mm,b.inputs['Metallic']); l.new(rr,b.inputs['Roughness'])
        else:
            c,m,r=C[kind]; nz=noise(n,l,1.6,7,(2.5,.5,.5))
            l.new(mixc(n,l,1,mixc(n,l,1,c,ramp(n,l,nz,[(.3,(.72,)*3),(.7,(1.18,)*3)]),'MULTIPLY'),ramp(n,l,rnd(n),[(0,(.88,)*3),(1,(1.1,)*3)]),'MULTIPLY'),b.inputs['Base Color'])
            b.inputs['Metallic'].default_value=m
            l.new(ramp(n,l,noise(n,l,5,6),[(.3,(r-.08,)*3),(.7,(r+.12,)*3)]),b.inputs['Roughness'])
        bump(n,l,b,noise(n,l,1.3,2),.25,.05)
    return mat(kind,f)
class MB:
    def __init__(s): s.v=[];s.f=[];s.r=[]
    def prism(s,pts,h,r=.5):
        "pts: untere Punkte, h: Vektor nach oben"
        k=len(s.v);n=len(pts);s.v+=[tuple(p) for p in pts]+[tuple(V(p)+h) for p in pts]
        s.f.append(tuple(range(k+n,k+2*n)));s.f.append(tuple(range(k+n-1,k-1,-1)))
        for i in range(n): j=(i+1)%n; s.f.append((k+i,k+j,k+n+j,k+n+i))
        s.r+=[r]*(n+2)
    def box(s,o,a,b,c,r=.5):
        o,a,b,c=map(V,(o,a,b,c)); s.prism([o,o+a,o+a+b,o+b],c,r)
    def grid(s,P,r=.5):
        k=len(s.v);m=len(P);n=len(P[0])
        for q in P: s.v+=[tuple(p) for p in q]
        for i in range(m-1):
            for j in range(n-1): s.f.append((k+i*n+j,k+i*n+j+1,k+(i+1)*n+j+1,k+(i+1)*n+j)); s.r.append(r)
    def obj(s,m,bevel=0,smooth=False,name='o'):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); me.update()
        a=me.attributes.new('rnd','FLOAT','FACE'); a.data.foreach_set('value',np.array(s.r,dtype=np.float32))
        me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
        if bevel:
            b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=2; b.limit_method='ANGLE'
        if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
        return o
R=random.Random(7)
def slates(o,u,v,n,W,L,m,tw=.25,ex=.18,th=.009,keep=None,jit=1,style='slate',lift=0):
    "o: linke obere Ecke; u quer, v abwaerts, n normal"
    o,u,v,n=V(o),V(u),V(v),V(n); mb=MB(); rows=int(math.ceil(L/ex)); 
    for i in range(rows):
        y1=min(L+.02,(i+1)*ex); y0=max(0,y1-ex*2.1); off=(i%2)*tw/2
        x=-off
        while x<W-1e-3:
            a=max(0,x)+.002; b=min(W,x+tw)-.002; x+=tw
            if b-a<.03: continue
            if keep and not keep((a+b)/2,y1-ex/2): continue
            r=R.random(); d=(R.random()-.5)*.012*jit; t=th*(1+.6*R.random()*jit); lf=.0025+R.random()*.006*jit+lift
            k=4 if style=='slate' else 1
            bot=[(b+(a-b)*q/k, y1+d+(R.random()-.5)*.007*jit) for q in range(k+1)]
            pts=[(a,y0),(b,y0)]+bot
            def P(px,py): 
                q=(py-y0)/(y1-y0) if y1>y0 else 1
                return o+u*px+v*py+n*(q*(th*2+lf)+.001)
            mb.prism([P(*p) for p in pts],n*t,r)
    return mb.obj(m,name='slates')
def pantiles(o,u,v,n,W,L,m,tw=.22,ex=.34,keep=None):
    o,u,v,n=V(o),V(u),V(v),V(n); mb=MB(); rows=int(math.ceil(L/ex)); cols=int(W/tw+.5); tw=W/cols
    prof=[]
    for i in range(13):
        t=i/12; z=.052*math.sin(math.pi*min(1,max(0,(t-.52)/.48)))+.012*math.cos(math.pi*2*t)*(t<.52)
        prof.append((t,z))
    for i in range(rows):
        y1=min(L+.03,(i+1)*ex); y0=max(0,y1-ex*1.12)
        for c in range(cols):
            if keep and not keep((c+.5)*tw,y1-ex/2): continue
            r=R.random();j=(R.random()-.5)*.006
            top=[o+u*((c+t*1.02)*tw)+v*y0+n*(z+.004) for t,z in prof]
            bot=[o+u*((c+t*1.02)*tw)+v*(y1+j)+n*(z+.034) for t,z in prof]
            low=[o+u*((c+t*1.02)*tw)+v*(y1+j)+n*(z+.010) for t,z in prof]
            mb.grid([top,bot],r); mb.grid([bot,low],r)
    ob=mb.obj(m,name='tiles',smooth=False); return ob
def seam(o,u,v,n,W,L,m,sp=.53,h=.034,w=.011,keep=None,cross=0,th=.012):
    o,u,v,n=V(o),V(u),V(v),V(n); mb=MB(); c=max(1,round(W/sp)); sp=W/c
    for i in range(c): mb.box(o+u*(i*sp),u*sp,v*L,n*th,R.random())
    for i in range(c+1):
        x=min(max(i*sp-w/2,0),W-w); mb.box(o+u*x,u*w,v*(L+.01),n*(h+th),.6)
    return mb.obj(m,bevel=.003,name='seam')
def boxo(o,a,b,c,m,bevel=.004): 
    mb=MB(); mb.box(o,a,b,c); return mb.obj(m,bevel)
def tube(pts,r,m,half=False,res=6):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True
    s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new('t',c); c.materials.append(m); bpy.context.collection.objects.link(o)
    for p in c.splines: p.use_smooth=True
    return o
def gutter(p,u,L,r,m,ends=True):
    "halbrunde Rinne entlang u, Achse p"
    p,u=V(p),V(u); mb=MB(); f=u.cross(V((0,0,1))).normalized(); z=V((0,0,1)); P=[]
    prof=[(math.cos(a)*r,-math.sin(a)*r) for a in np.linspace(0,math.pi,17)]
    # Wulst
    prof=[(r+.02*math.cos(a),.012+.012*math.sin(a)) for a in np.linspace(-1.2,3.6,7)][::-1]+prof
    for x in (0,L): P.append([p+u*x+f*a+z*b for a,b in prof])
    mb.grid(P,.5); o=mb.obj(m,smooth=True,name='gutter')
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.004; return o
def render(path):
    bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True); print('OK',path)
