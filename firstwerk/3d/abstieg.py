import sys; sys.path.insert(0,sys.argv[1]); from lib import *
kind,scale,smp,out=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
D=kind=='d'
W=10. if D else 4.4
SL=13. if D else 18.5     # Sparrenlaenge
MET=3.3 if D else 4.6     # Metallband unten
H=5.6 if D else 8.2       # Traufhoehe
GR=3.6 if D else 6.2      # Boden
px=2400 if D else 1080
q=math.sqrt(.5); e=math.radians(35); se,ce=math.sin(e),math.cos(e)
u=V((1,0,0)); v=V((0,-q,-q)); n=V((0,-q,q))
rz=H+SL*q; ry=SL*q                       # First
LH=1.22 if D else .56
top=ry*se+(rz+LH+.35)*ce; bot=-GR*se
hh=top-bot; py=int(px*hh/W)
print('SIZE',px,py,'first%',(top-(ry*se+rz*ce))/hh,'metall%',(top-((MET*q)*se+(H+MET*q)*ce))/hh,'traufe%',(top-H*ce)/hh,'boden%',(top-.55*se)/hh)
s=reset(px,py,smp,True,ws=.5,scale=scale)
mid=(top+bot)/2
# Kamera orthografisch
look=V((0,ce,-se)); up=V((0,se,ce)); c0=up*mid
cam(c0-look*60,c0,ortho=max(W,hh))
s.camera.data.sensor_fit='AUTO'
sA=sun((-.80,.17,.55),9.5,.7,(1,.90,.76)); sB=sun((-.62,-.50,.70),4.6,.7,(1,.90,.76))
X=-W/2-.6; WW=W+1.2
sl=slate_mat()
cu=metal('copper'); br=metal('x',age=.92); dk=plain((.02,.022,.025),.5); zn=metal('black')
o=V((X,ry,rz))
dx=(1.55,4.05) if D else None; dy=(5.4,8.0)
slates(o,u,v,n,WW,SL-MET,sl,tw=.25,ex=.165)
boxo(o-n*.2,u*WW,v*SL,n*.19,dk)
# First: Kupferhaube mit Falz
mb=MB(); 
for k in range(int(WW/1.0)+1):
    x=X+k*1.0
    mb.prism([V((x,ry,rz+.075)),V((x,ry,rz+.075))+v*.24,V((x+.995,ry,rz+.075))+v*.24,V((x+.995,ry,rz+.075))],n*.008,R.random())
    mb.box(V((x-.012,ry,rz+.075)),u*.024,v*.245,n*.026,.5)
mb.obj(cu,.002)
tube([(X,ry,rz+.075),(X+WW,ry,rz+.075)],.045,cu)
# Buchstaben
def letters(text,h,x0,x1,m):
    f=bpy.data.fonts.load(S+'/sgx.ttf'); c=bpy.data.curves.new('L','FONT'); c.body=text; c.font=f; c.extrude=.085*h/1.2+.02; c.bevel_depth=.008; c.bevel_resolution=2; c.space_character=1.03
    ob=bpy.data.objects.new('L',c); bpy.context.collection.objects.link(ob); c.materials.append(m)
    bpy.context.view_layer.update(); w=ob.dimensions.x; bb=ob.bound_box; k=(x1-x0)/w
    ob.scale=(k,k,k); ob.rotation_euler=(math.radians(90),0,0); ob.location=(x0-bb[0][0]*k,ry,rz+.135); print('LETTER',ob.dimensions.y*k)
letters('FIRSTWERK',LH,-W/2*.915,W/2*.915,cu)
for k in range(24 if D else 14): # Stuetzen
    pass
# Firsthaken / Dachhaken
hm=plain((.08,.085,.09),.35,.8)
hk=[(.4,2.6),(-3.9,8.6)] if D else [(1.5,3.4),(1.5,10.6)]
for hx,hy in hk:
    p=V((hx,ry,rz))+v*hy+n*.03; mb=MB(); mb.box(p,u*.03,v*.42,n*.008); mb.box(p+v*.40,u*.03,v*.008,n*.10); mb.box(p+v*.36+n*.1,u*.03,v*.05,n*.008); mb.obj(hm,.002)
# Schneefang
yb=SL-MET-.55
for r in (.12,.22): tube([V((X,ry,rz))+v*yb+n*r,V((X+WW,ry,rz))+v*yb+n*r],.016,hm)
k=X+.35
while k<X+WW:
    p=V((k,ry,rz))+v*(yb-.25); mb=MB(); mb.box(p+n*.03,u*.012,v*.3,n*.23); mb.obj(hm); k+=.9
if D:
    # Schleppgaube mit Kupferdeckung
    a,b=dx; y0,y1=dy
    f0=V((0,ry,rz))+v*y1; zt=f0.z+1.45; yf=f0.y
    back=ry-(rz-(zt+.0))  # y wo Dach Hoehe zt erreicht
    pit=.16
    yb2=(yf+ (0)); 
    # Wangen + Front
    fr=metal('black')
    mb=MB()
    zr=zt+.55; yr=ry-(rz-zr)
    for x in (a,b-.06): mb.prism([V((x,yf,f0.z-.1)),V((x,yf,zt)),V((x,yr,zr)),V((x,yr,zr-.1))],u*.06,.4)
    mb.obj(fr,.003)
    g=plain((.03,.05,.06),.04,.0); fm=plain((.018,.02,.022),.4)
    boxo((a+.05,yf+.05,f0.z-.05),(b-a-.1,0,0),(0,.05,0),(0,0,1.5),g,0)
    nseg=3; ww=(b-a)
    for i in range(nseg+1): boxo((a+i*(ww-.07)/nseg,yf,f0.z),(.07,0,0),(0,.07,0),(0,0,1.45),fm)
    for z in (f0.z,zt-.07): boxo((a,yf,z),(ww,0,0),(0,.07,0),(0,0,.07),fm)
    dv=(V((0,yf-.22,zt+.0))-V((0,yr,zr))); Lk=dv.length; dv.normalize(); dn=u.cross(dv); dn=dn if dn.z>0 else -dn
    seam((a-.12,yr,zr),u,dv,dn,ww+.24,Lk,cu,sp=.44,h=.03)
    boxo((a-.12,yf-.235,zt-.11),(ww+.24,0,0),(0,.02,0),(0,0,.14),cu,.002)
    # Einfassung
    boxo(V((a-.22,ry,rz))+v*(y1)+n*.03,u*(ww+.44),v*.30,n*.012,cu,.002)
# Kamin
cx=(3.05 if D else .85); cy=(3.35 if D else 6.6); cw=.95 if D else .8
base=V((cx,ry,rz))+v*cy
mb=MB()
rows=20
for i in range(rows):
    for sx in range(4):
        ww=cw/4; mb.box((cx+sx*ww+.004,base.y,base.z-.3+i*.11),(ww-.008,0,0),(0,.8,0),(0,0,.102),R.random())
mb.obj(plain((.10,.105,.11),.75,bs=.4,var=.25),.003)
boxo((cx+.01,base.y+.01,base.z-.3),(cw-.02,0,0),(0,.7,0),(0,0,rows*.11),plain((.16,.16,.155),.9),0)
zt=base.z-.3+rows*.11
boxo((cx-.07,base.y-.07,zt),(cw+.14,0,0),(0,.95,0),(0,0,.05),cu)
boxo((cx-.03,base.y-.025,base.z-.05),(cw+.06,0,0),(0,.02,0),(0,0,.24),cu,.002)
boxo(V((cx-.16,ry,rz))+v*(cy)+n*.03,u*(cw+.32),v*.26,n*.012,cu,.002)
# Metallband
om=V((X,ry,rz))+v*(SL-MET); seam(om-n*.02+v*.06,u,v,n,WW,MET+.02,br,sp=.53,h=.036)
boxo(om+n*.012-v*.0,u*WW,v*.12,n*.03,cu,.003)
# Rinne + Fallrohr
E=V((X,0,H)); gutter(E+V((0,-.03,-.05)),u,WW,.125,cu)
k=X+.2
while k<X+WW: 
    boxo((k,-.17,H-.03),(.03,0,0),(0,.2,0),(0,0,.006),cu,0); k+=.7
fx=(4.35 if D else 1.75); wy=.55
tube([(fx,-.05,H-.16),(fx,-.05,H-.3),(fx,.38,H-.62),(fx,wy-.09,H-.72),(fx,wy-.09,-.1)],.055,cu)
for z in np.arange(.8,H-.8,1.6): tube([(fx,wy-.09,z),(fx,wy-.09,z+.04)],.066,cu)
# Untersicht + Wand
boxo((X,-.02,H-.17),(WW,0,0),(0,wy+.3,0),(0,0,.06),plain((.38,.33,.27),.7))
mb=MB(); x=X; bw=.118
wins=[(1.0,1.45,.95,2.05),(2.9,1.45,.95,2.05)] if D else [(-1.35,4.9,.9,1.75),(.35,4.9,.9,1.75)]
while x<X+WW:
    segs=[(0.,H-.1)]
    for a,z,w,h in wins:
        if x+bw>a and x<a+w:
            ns=[]
            for p,r_ in segs:
                if z>p: ns.append((p,z))
                if z+h<r_: ns.append((z+h,r_))
            segs=ns
    rr=R.random()
    for p,r_ in segs: mb.box((x+.004,wy+R.random()*.004,p+.12),(bw-.008,0,0),(0,.03,0),(0,0,r_-p-(.12 if p==0 else 0)),rr)
    x+=bw
def larch(N,l,b):
    c=ramp(N,l,rnd(N),[(0,(.46,.43,.39)),(.5,(.56,.53,.48)),(1,(.66,.62,.55))])
    g=noise(N,l,6,9,(9,1,.35)); c=mixc(N,l,.6,c,ramp(N,l,g,[(.3,(.72,.71,.70)),(.65,(1.12,1.11,1.09))]),'MULTIPLY')
    l.new(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.8; bump(N,l,b,g,.35,.006)
mb.obj(mat('larch',larch),.003)
boxo((X,wy+.045,0),(WW,0,0),(0,.2,0),(0,0,H),dk,0)
def glas(N,l,b):
    c=ramp(N,l,noise(N,l,.55,1,(1,1,1)),[(.38,(.05,.08,.10)),(.62,(.34,.42,.46))]); l.new(c,b.inputs['Base Color']); b.inputs['Metallic'].default_value=.9; b.inputs['Roughness'].default_value=.04
gl=mat('glas',glas); fm=plain((.02,.022,.024),.4)
for a,z,w,h in wins:
    boxo((a,wy+.12,z),(w,0,0),(0,.02,0),(0,0,h),gl,0)
    for (ox,oz,ww_,hh_) in ((0,0,.055,h),(w-.055,0,.055,h),(0,0,w,.055),(0,h-.055,w,.055),(w/2-.03,0,.06,h)): boxo((a+ox,wy+.03,z+oz),(ww_,0,0),(0,.1,0),(0,0,hh_),fm)
    boxo((a-.05,wy-.07,z-.03),(w+.1,0,0),(0,.16,0),(0,0,.022),cu,.002)
# Sockel + Pflaster
boxo((X,wy-.0,-.1),(WW,0,0),(0,.1,0),(0,0,.24),plain((.22,.225,.225),.9,bs=.3))
mb=MB(); y=wy
i=0
while y>-GR-1:
    x=X-(i%3)*.2; d=.42
    while x<X+WW: 
        wd=.6; mb.box((x+.006,y-d+.006,-.06),(wd-.012,0,0),(0,d-.012,0),(0,0,.06+R.random()*.006),R.random()); x+=wd
    y-=d; i+=1
def pfl(N,l,b):
    base=mixc(N,l,1,(.37,.375,.36),ramp(N,l,rnd(N),[(0,(.82,)*3),(1,(1.14,)*3)]),'MULTIPLY')
    base=mixc(N,l,.5,base,ramp(N,l,noise(N,l,20,6),[(.3,(.75,)*3),(.7,(1.15,)*3)]),'MULTIPLY')
    tc=N.new('ShaderNodeTexCoord'); vm=N.new('ShaderNodeVectorMath'); vm.operation='DISTANCE'; l.new(tc.outputs['Object'],vm.inputs[0]); vm.inputs[1].default_value=(fx-.5,-1.1,0)
    ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; l.new(noise(N,l,.9,5),ad.inputs[0]); ad.inputs[1].default_value=3.2; l.new(vm.outputs['Value'],ad.inputs[2])
    dv=N.new('ShaderNodeMath'); dv.operation='MULTIPLY'; dv.inputs[1].default_value=.2; l.new(ad.outputs[0],dv.inputs[0])
    wet=ramp(N,l,dv.outputs[0],[(.50,(1,1,1)),(.56,(0,0,0))])
    l.new(mixc(N,l,wet,base,mixc(N,l,1,base,(.30,.32,.35),'MULTIPLY')),b.inputs['Base Color'])
    l.new(mixc(N,l,wet,(.85,)*3,(.06,)*3),b.inputs['Roughness']); bump(N,l,b,noise(N,l,25,6),.2,.006)
mb.obj(mat('pfl',pfl),.006)
boxo((X,-GR-2,-.2),(WW,0,0),(0,GR+4,0),(0,0,.15),plain((.12,.12,.115),.9),0)
lo=bpy.data.collections.new('lo'); hi=bpy.data.collections.new('hi')
for ob in list(bpy.context.scene.objects):
    if ob.type not in('MESH','CURVE','FONT'): continue
    bpy.context.view_layer.update(); z=max((ob.matrix_world@V(c)).z for c in ob.bound_box)
    (lo if z<H+.05 else hi).objects.link(ob)
for ob in list(lo.objects):
    pass
sA.light_linking.receiver_collection=hi; sB.light_linking.receiver_collection=lo
print('low',len(lo.objects),'high',len(hi.objects))
render(out)
