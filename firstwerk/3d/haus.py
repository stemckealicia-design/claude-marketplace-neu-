import sys; sys.path.insert(0,sys.argv[1]); from lib import *
which,scale,smp,out=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
def clay(a,b,rough=.6,moss=0):
    def f(N,l,bs):
        c=ramp(N,l,rnd(N),[(0,a),(1,b)]); c=mixc(N,l,.6,c,ramp(N,l,noise(N,l,5,7),[(.3,(.72,)*3),(.7,(1.2,)*3)]),'MULTIPLY')
        if moss:
            c=mixc(N,l,.75,c,ramp(N,l,noise(N,l,2.2,9,(2,.5,.5)),[(.3,(.25,.24,.22)),(.75,(1.1,1.05,1))]),'MULTIPLY')
            mk=ramp(N,l,noise(N,l,1.5,10,rough=.75),[(.50,(0,0,0)),(.60,(1,1,1))])
            c=mixc(N,l,mk,c,ramp(N,l,noise(N,l,24,4),[(.3,(.045,.06,.018)),(.7,(.17,.18,.06))]))
        l.new(c,bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=rough; bump(N,l,bs,noise(N,l,35,6),.25,.004)
    return mat('clay',f)
def wood(a,b,rough=.75):
    def f(N,l,bs):
        c=ramp(N,l,rnd(N),[(0,a),(1,b)]); g=noise(N,l,6,9,(8,8,.35))
        l.new(mixc(N,l,.65,c,ramp(N,l,g,[(.3,(.68,)*3),(.65,(1.15,)*3)]),'MULTIPLY'),bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=rough; bump(N,l,bs,g,.3,.005)
    return mat('wood',f)
def roofmat(k):
    return {'schiefer':lambda:slate_mat((.028,.038,.047),(.10,.115,.13)),'ziegel':lambda:clay((.40,.115,.055),(.58,.20,.105)),'alt':lambda:clay((.24,.085,.05),(.40,.17,.10),.9,1),
     'biber':lambda:clay((.27,.065,.032),(.47,.155,.075)),'anthrazit':lambda:clay((.03,.033,.036),(.06,.064,.068),.35),'zink':lambda:metal('zinc'),'schwarz':lambda:metal('black'),
     'kupfer':lambda:metal('x',age=.0),'braun':lambda:metal('x',age=.9),'patina':lambda:metal('x',age=1.93),'alu':lambda:metal('alu')}[k]()
def cover(k,o,u,v,n,W,L,m,keep=None):
    if k=='schiefer': return slates(o,u,v,n,W,L,m,.25,.165,keep=keep)
    if k=='biber': return biber(o,u,v,n,W,L,m)
    if k in('ziegel','anthrazit'): return pantiles(o,u,v,n,W,L,m)
    if k=='alt': return pantiles(o,u,v,n,W,L,m,keep=lambda a,b:R.random()>.012)
    return seam(o,u,v,n,W,L,m,sp=.53)
def biber(o,u,v,n,W,L,m,tw=.18,ex=.155):
    o,u,v,n=map(V,(o,u,v,n)); mb=MB(); rows=int(math.ceil(L/ex))
    for i in range(rows):
        y1=(i+1)*ex; y0=max(0,y1-ex*2.1); x=-(i%2)*tw/2
        while x<W-1e-3:
            a,b=max(0,x)+.0015,min(W,x+tw)-.0015; x+=tw
            if b-a<.03: continue
            w=b-a; c=(a+b)/2; pts=[(a,y0),(b,y0)]+[(c+w/2*math.cos(t),y1-.055+.055*math.sin(t)) for t in np.linspace(0,math.pi,8)]
            j=R.random()*.004
            mb.prism([o+u*p+v*q+n*(.026*(q-y0)/(y1-y0)+.001+j) for p,q in pts],n*.013,R.random())
    return mb.obj(m,name='biber')
WM={'putz':lambda:plain((.74,.73,.69),.9,bs=.25,scale=60),'altputz':None,'laerche':lambda:wood((.40,.22,.11),(.58,.36,.20)),'grau':lambda:wood((.42,.40,.36),(.60,.57,.51)),'dunkel':lambda:wood((.022,.021,.02),(.05,.047,.043)),
 'schiefer':lambda:slate_mat((.028,.038,.047),(.10,.115,.13)),'schwarz':lambda:metal('black'),'zink':lambda:metal('zinc')}
def altputz():
    def f(N,l,b):
        l.new(ramp(N,l,noise(N,l,.9,9,(2,2,.5)),[(.3,(.30,.28,.23)),(.6,(.55,.52,.45)),(.8,(.60,.58,.52))]),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; bump(N,l,b,noise(N,l,30,8),.4,.01)
    return mat('ap',f)
WM['altputz']=altputz
def wall(kind,o,u,W,hf,wins,m):
    "o unten links, u quer; hf(x)=Hoehe; wins (x,z,w,h)"
    o,u=V(o),V(u); z=V((0,0,1)); nn=u.cross(z)
    base=plain((.02,.022,.024),.7) if kind not in('putz','altputz') else m
    # Traegerflaeche mit Oeffnungen: vertikale Streifen
    def strips(xs,t,off,mm,gap=0,b=0,ins=0):
        mb=MB()
        for x0,x1 in zip(xs[:-1],xs[1:]):
            if x1-x0<.004: continue
            xc=(x0+x1)/2; segs=[(0,None)]
            for a,zz,w,h in wins:
                if x1>a+1e-3 and x0<a+w-1e-3:
                    s2=[]
                    for p,q in segs:
                        Q=q if q is not None else 99
                        if zz>p: s2.append((p,min(zz,Q)))
                        if zz+h<Q: s2.append((zz+h,q))
                    segs=s2
            r=R.random()
            for p,q in segs:
                hl=(hf(x0) if q is None else q); hr=(hf(x1) if q is None else q)
                pts=[o+u*(x0+gap)+z*p,o+u*(x1-gap)+z*p,o+u*(x1-gap)+z*hr,o+u*(x0+gap)+z*hl]
                mb.prism([k+nn*(off+ins*R.random()) for k in pts],nn*t,r)
        return mb.obj(mm,b)
    cuts=sorted(set([0,W,W/2]+[c for a,_,w,_ in wins for c in(a,a+w)]))
    strips(cuts,.2,-.2,base)
    if kind in('laerche','grau','dunkel'): 
        n=round(W/.12); strips([W*i/n for i in range(n+1)],.025,.01,m,.004,.002,.003)
    elif kind in('schwarz','zink'):
        n=round(W/.42); strips([W*i/n for i in range(n+1)],.006,.01,m,0); mb=MB()
        for i in range(n+1):
            x=min(W*i/n,W-.012)
            segs=[(0,hf(x))]
            for a,zz,w,h in wins:
                if a<x+.006<a+w: segs=[s for p,q in segs for s in((p,zz),(zz+h,q)) if s[1]-s[0]>.02]
            for p,q in segs: mb.box(o+u*x+z*p+nn*.016,u*.012,z*(q-p),nn*.03)
        mb.obj(m,.002)
    elif kind=='schiefer':
        H=max(hf(0),hf(W/2),hf(W))
        def keep(x,y):
            zz=H-y
            if zz>min(hf(max(0,x-.1)),hf(min(W,x+.1)))-.02: return False
            return not any(a-.06<x<a+w+.06 and b-.05<zz<b+h+.05 for a,b,w,h in wins)
        slates(o+z*H+nn*.01,u,V((0,0,-1)),nn,W,H,m,.2,.14,keep=keep)
    fm=plain((.018,.02,.022),.4); gl=plain((.05,.07,.08),.04)
    for a,zz,w,h in wins:
        p=o+u*a+z*zz-nn*.12
        boxo(p,u*w,z*h,nn*.01,gl,0)
        k=max(1,round(w/1.15))
        for i in range(k+1): boxo(p+u*(i*(w-.055)/k),u*.055,z*h,nn*.06,fm,.003)
        for t in(0,h-.055): boxo(p+z*t,u*w,z*.055,nn*.06,fm,.003)
        # Laibung
        for q,uu,zz_ in((p,u*.02,z*h),(p+u*(w-.02),u*.02,z*h),(p+z*(h-.02),u*w,z*.02),(p,u*w,z*.02)): boxo(q,uu,zz_,nn*(.17),fm,0)
def haus(L,B,H,pitch,roof,wk,front=[],gable=[],ov=.45,vg=.35,cu='kupfer',dormers=[],chim=None,wk2=None,sag=0,th=.22,gut=True):
    p=math.radians(pitch); cp,sp=math.cos(p),math.sin(p); rise=B/2*math.tan(p); rz=H+rise
    rm=roofmat(roof); wm=WM[wk](); wg=WM[wk2]() if wk2 else wm; me=roofmat(cu); dk=plain((.03,.031,.032),.5)
    wall(wk,(-L/2,0,0),(1,0,0),L,lambda x:H+ .0,front,wm)
    wall(wk2 or wk,(L/2+.006,0,0),(0,1,0),B,lambda x:H+min(x,B-x)*math.tan(p),gable,wg)
    boxo((-L/2+.03,B-.2,0),(L-.26,0,0),(0,.17,0),(0,0,H),wm,0); boxo((-L/2+.03,.21,0),(.17,0,0),(0,B-.25,0),(0,0,H),wm,0)
    SL=(B/2+ov)/cp
    for sgn in(1,-1):
        u=V((sgn,0,0)); v=V((0,-sgn*cp,-sp)); n=V((0,-sgn*sp,cp)); o=V((-sgn*(L/2+vg),B/2,rz+.06/cp)); W=L+2*vg
        boxo(o,u*W,v*SL,n*th,dk if roof not in('schwarz',) else rm,.004)
        o2=o+n*(th+.005)
        cover(roof,o2,u,v,n,W,SL,rm)
        isM=roof not in('schiefer','ziegel','biber','anthrazit','alt'); bm=rm if isM else (me if roof!='alt' else plain((.16,.15,.14),.8))
        for x in(-.012,W-.02): boxo(o+u*x-n*.03,u*.032,v*SL,n*(th+(.10 if roof in('ziegel','anthrazit','alt') else .05)),bm,.003)
        if gut:
            e=o+v*SL+n*(th-.09); c=e+V((0,-sgn*.09,0)); gutter(c if sgn>0 else c+V((-W,0,0)) if 0 else c,u,W,.075,bm)
    # First
    top=rz+.06/cp+(th+.01)/cp
    if roof in('ziegel','anthrazit','alt','biber'):
        k=-L/2-vg; m2=rm
        while k<L/2+vg-.05:
            mb=MB(); q=[]
            for x,rr in((k,.115),(min(k+.40,L/2+vg+.02),.125)): q.append([V((x,B/2+rr*math.cos(t),top-.085+rr*.95*math.sin(t))) for t in np.linspace(-.25,math.pi+.25,12)])
            mb.grid(q,R.random()); mb.obj(m2,smooth=True).modifiers.new('s','SOLIDIFY').thickness=.014; k+=.36
    else:
        fm_=rm if roof!='schiefer' else me
        for sgn in(1,-1): boxo((-L/2-vg-.015,B/2,top+.012),(L+2*vg+.03,0,0),(0,-sgn*cp*.2,-sp*.2),(0,-sgn*sp*.012,cp*.012),fm_,.002)
    if gut:
        gx=L/2-.12; gm=rm if roof not in('schiefer','ziegel','biber','anthrazit','alt') else (me if roof!='alt' else plain((.16,.15,.14),.8))
        ez=H-ov*math.tan(p)+.12
        tube([(gx,-ov-.08,ez),(gx,-ov-.08,ez-.1),(gx,-.08,ez-.45),(gx,-.08,0)],.045,gm)
    for d in dormers:
        x,w,d0,h=d; y=B/2-d0*cp; zb=rz-d0*sp+.2; yr=min(B/2,y+(h+.15)/math.tan(p)); fr=me
        gl=plain((.05,.07,.08),.04); f=plain((.018,.02,.022),.4)
        zt=zb+h
        mb=MB()
        for xx in(x,x+w-.05): mb.prism([V((xx,y,zb-.1)),V((xx,y,zt)),V((xx,yr,zt+.1)),V((xx,yr,zt-.3))],V((.05,0,0)),.5)
        mb.obj(fr,.003); boxo((x+.04,y+.06,zb-.1),(w-.08,0,0),(0,.03,0),(0,0,h+.1),gl,0)
        k=max(1,round(w/.8))
        for i in range(k+1): boxo((x+i*(w-.06)/k,y,zb),(.06,0,0),(0,.06,0),(0,0,h),f,.003)
        for t in(0,h-.06): boxo((x,y,zb+t),(w,0,0),(0,.06,0),(0,0,.06),f,.003)
        a=V((x-.1,yr+.05,zt+.17)); b=V((x-.1,y-.2,zt+.0)); vv=b-a; Lk=vv.length; vv.normalize(); nn=V((1,0,0)).cross(vv); nn=nn if nn.z>0 else -nn
        seam(a,(1,0,0),vv,nn,w+.2,Lk,fr,sp=.4,h=.025); boxo(b-V((0,.012,.1)),(w+.2,0,0),(0,.015,0),(0,0,.12),fr,.002)
        boxo((x-.12,y-.03,zb-.03),(w+.24,0,0),(0,-.22*cp,-.22*sp),(0,-.012*sp,.012*cp),fr,.002)
    if chim:
        x,d0,w,h=chim; y=B/2-d0*cp; zb=rz-d0*sp; mb=MB(); nr=int((h+.6)/.085); col=plain((.10,.104,.108),.75,bs=.3,var=.2) if roof!='alt' else plain((.33,.16,.11),.9,bs=.6,var=.35)
        for i in range(nr):
            for s in range(4):
                mb.box((x+s*w/4+.004,y,zb-.4+i*.085),(w/4-.008,0,0),(0,.02,0),(0,0,.077),R.random())
                mb.box((x+w-.02,y+s*.16+.004,zb-.4+i*.085),(.02,0,0),(0,.152,0),(0,0,.077),R.random())
        mb.obj(col,.002); boxo((x+.01,y+.01,zb-.4),(w-.02,0,0),(0,.62,0),(0,0,nr*.085),plain((.2,.2,.19),.9),0)
        boxo((x-.05,y-.05,zb-.4+nr*.085),(w+.1,0,0),(0,.74,0),(0,0,.045),me if roof!='alt' else plain((.35,.34,.31),.95),.004)
        if roof!='alt': boxo((x-.03,y-.02,zb-.05),(w+.06,0,0),(0,.02,0),(0,0,.3),me,.002)
    return rz
def boden(col,rough=.9):
    mb=MB(); P=[]
    prof=[(-80,0),(26,0)]+[(26+14*math.sin(t),14-14*math.cos(t)) for t in np.linspace(.1,math.pi/2,12)]+[(40,80)]
    for y,z in prof: P.append([V((-90,y,z)),V((90,y,z))])
    mb.grid(P); return mb.obj(plain(col,rough),smooth=True)
def licht(d=(-.55,-.55,.62),st=4.4,ang=1.6): sun(d,st,ang,(1,.91,.79))
F=[(1.0,.0,1.0,2.25),(2.9,.75,1.5,1.5),(5.6,0,2.6,2.25)]
G=[(1.0,.75,1.3,1.5),(4.2,.0,2.0,2.25),(2.75,3.3,1.9,1.5)]
if which.startswith('mat_'):
    k=which[4:]; reset(1800,1200,smp,world=(.70,.79,.84),ws=.62,scale=scale); boden((.33,.42,.41)); licht()
    haus(9.4,7.2,2.75,44,k,'putz',F,G,dormers=[(-2.6,2.4,2.9,.95)],chim=(2.3,1.3,.7,1.35),cu='zink' if k in('biber','ziegel','zink') else 'kupfer')
    cam((10.8,-17.5,11.2),(.65,1.8,2.45),lens=50)
elif which in('alt','neu'):
    reset(1800,1200,smp,world=(.70,.79,.84),ws=.62,scale=scale); boden((.40,.43,.42)); licht((-.62,-.42,.62))
    a=which=='alt'
    haus(9.0,7.6,3.1,47,'alt' if a else 'schiefer','altputz' if a else 'grau',[(1.1,.8,1.1,1.45),(3.4,.8,1.1,1.45),(6.4,.8,1.1,1.45)],[(1.3,.8,1.1,1.45),(5.1,.8,1.1,1.45),(3.2,3.7,1.15,1.4)],dormers=[(-.9,1.7,3.1,1.0)] if a else [(-2.7,2.5,3.1,1.05),(1.2,2.5,3.1,1.05)],chim=(2.75 if a else -.35,1.0,.62,1.2),cu='braun' if a else 'kupfer')
    cam((9.2,-13.8,9.6),(.35,1.6,3.85),lens=48)
elif which=='p1':
    reset(2000,1125,smp,world=(.70,.78,.84),ws=.6,scale=scale); boden((.20,.30,.27)); licht((-.5,-.6,.6))
    haus(15.5,6.4,2.7,40,'schwarz','schwarz',[(1.2,.05,3.4,2.3),(6.3,.9,1.0,1.1),(9.2,.05,4.6,2.3)],[(1.0,0.05,4.4,2.45)],ov=.06,vg=.06,wk2='laerche',gut=False,cu='schwarz')
    cam((15.5,-19.5,6.3),(1.3,1.0,1.9),lens=52)
elif which=='p2':
    reset(1200,1500,smp,world=(.72,.78,.82),ws=.62,scale=scale); boden((.36,.105,.05)); licht((-.5,-.6,.62))
    w=[(1.0,.8+i*2.9,1.05,1.75) for i in range(2)]+[(3.4,.8+i*2.9,1.05,1.75) for i in range(2)]
    haus(5.6,7.6,5.9,56,'schiefer','schiefer',w,[(1.4,.8,1.05,1.75),(5.1,.8,1.05,1.75),(1.4,3.7,1.05,1.75),(5.1,3.7,1.05,1.75),(3.25,6.7,1.1,1.75)],ov=.2,vg=.12,dormers=[(-1.35,2.7,3.9,1.35)],chim=(1.75,1.2,.6,1.2))
    cam((14,-20,10.5),(0,1.6,5.35),lens=58)
elif which=='p3':
    reset(1500,1200,smp,world=(.70,.78,.84),ws=.62,scale=scale); boden((.52,.44,.27)); licht((-.6,-.45,.6))
    haus(12.5,8.4,2.9,48,'biber','dunkel',[(1.5,0,3.2,2.4),(7.4,.9,1.2,1.2)],[(2.6,0.05,3.2,2.5),(3.4,3.9,1.6,1.7)],ov=.55,vg=.4,cu='zink')
    cam((14.5,-17,9),(1.2,1.4,3.1),lens=52)
elif which=='p4':
    reset(2000,1125,smp,world=(.72,.78,.82),ws=.62,scale=scale); boden((.17,.21,.24)); licht((-.55,-.5,.62))
    haus(12,7.4,2.5,24,'patina','laerche',[(.6,.02,4.6,2.36),(5.8,.02,5.4,2.36)],[(.8,.02,2.6,2.3),(4.0,.02,2.6,2.3)],ov=1.15,vg=1.0,cu='patina',th=.16)
    cam((13,-17,9.4),(.9,1.0,1.8),lens=45)
elif which.startswith('pat'):
    a={'pat0':0,'pat1':.45,'pat2':1.0,'pat3':1.5,'pat4':1.86}[which]
    reset(2000,1200,smp,world=(.66,.76,.84),ws=.75,scale=scale); bpy.context.scene.cycles.max_bounces=12; bpy.context.scene.cycles.transmission_bounces=8; licht((-.75,.35,.5),5,1.2)
    m=metal('x',age=a); th=math.radians(28); v=V((0,-math.cos(th),-math.sin(th))); n=V((0,-math.sin(th),math.cos(th))); u=V((1,0,0))
    seam(V((-3.2,2.6,1.4)),u,v,n,6.4,6.5,m,sp=.53,h=.05,w=.016)
    boxo(V((-3.2,2.6,1.4))+v*2.95+n*.0,u*6.4,v*.02,n*.016,m,.002)
    # Tropfen
    rr=random.Random(3); wt=bpy.data.materials.new('w'); wt.use_nodes=True; N=wt.node_tree.nodes; l=wt.node_tree.links; N.clear()
    ou=N.new('ShaderNodeOutputMaterial'); mx=N.new('ShaderNodeMixShader'); tr=N.new('ShaderNodeBsdfTransparent'); gls=N.new('ShaderNodeBsdfAnisotropic') if hasattr(bpy.types,'ShaderNodeBsdfAnisotropic') else N.new('ShaderNodeBsdfGlossy'); gls.inputs['Roughness'].default_value=.02; tr.inputs[0].default_value=(.80,.84,.86,1)
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.32; l.new(lw.outputs['Fresnel'],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(gls.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],ou.inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1); s0=bpy.context.object; s0.data.polygons.foreach_set('use_smooth',[True]*len(s0.data.polygons)); s0.data.materials.append(wt); s0.location=(0,0,-50)
    rot=Matrix((u,-v,n)).transposed()
    for i in range(0):
        x=rr.uniform(-2,2); 
        if abs(((x+3.2)/.5333)%1-.5)>.44: continue
        y=rr.uniform(.9,5.2); r=rr.choice([.006,.008,.01,.013,.017,.022])*rr.uniform(.8,1.2)
        o=bpy.data.objects.new('d',s0.data); bpy.context.collection.objects.link(o); o.visible_shadow=False; o.matrix_world=Matrix.Translation(V((-0,2.6,1.4))+u*x+v*y+n*.012)@rot.to_4x4()@Matrix.Diagonal((r,r*rr.uniform(1,1.5),r*.5,1))
    c0=V((0,2.6,1.4))+v*2.9; cam(c0+V((1.25,-1.75,1.25)),c0+V((.05,-.05,0)),lens=46,dof=2.5,f=5)
if which=='first':
    reset(2400,1350,smp,transparent=True,world=(.50,.60,.70),ws=.55,scale=scale); sun((.75,.55,.30),7,1.0,(1,.74,.50))
    q=math.sqrt(.5); u=V((1,0,0)); Z=V((0,0,1)); cu=metal('copper'); X=-3; W=34
    for sg in(1,-1):
        v=V((0,-sg*q,-q)); n=V((0,-sg*q,q)); uu=u*sg; o=V((X if sg>0 else X+W,0,0))
        slates(o,uu,v,n,W,11,slate_mat((.028,.038,.047),(.10,.115,.13)),.25,.165); boxo(o-n*.2,uu*W,v*11,n*.19,plain((.02,.02,.02)))
        for k in range(W): boxo(V((X+k*1.0+.002,0,.09)),u*.996,v*.24,n*.008,cu,.002); boxo(V((X+k-.012,0,.09)),u*.024,v*.245,n*.026,cu,.002)
    tube([(X,0,.09),(X+W,0,.09)],.045,cu)
    f=bpy.data.fonts.load(S+'/sgx.ttf'); c=bpy.data.curves.new('L','FONT'); c.body='FIRSTWERK'; c.font=f; c.extrude=.075; c.bevel_depth=.008; c.space_character=1.03; c.materials.append(cu)
    ob=bpy.data.objects.new('L',c); bpy.context.collection.objects.link(ob); bpy.context.view_layer.update(); k=8.6/ob.dimensions.x; ob.scale=(k,k,k); ob.rotation_euler=(math.radians(90),0,0); ob.location=(.2,0,.15)
    cam((-1.35,-3.3,1.55),(3.6,0,.62),lens=27,sy=0,dof=4.6,f=4)
if len(sys.argv)>6:
    x0,y0,x1,y1=map(float,sys.argv[6].split(',')); r_=bpy.context.scene.render; r_.use_border=True; r_.use_crop_to_border=True
    r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=x0,x1,1-y1,1-y0
render(out)
