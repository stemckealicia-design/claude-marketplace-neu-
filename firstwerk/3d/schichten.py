import sys; sys.path.insert(0,sys.argv[1]); from lib import *
i,scale,smp,out=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
# Schicht i einzeln, gleiche orthografische Kamera
s=reset(1500,1100,smp,transparent=True,world=(.75,.82,.86),ws=.5,scale=scale); sun((-.55,-.35,.75),3.4,1.5,(1,.93,.83))
p=math.radians(24); cp,sp=math.cos(p),math.sin(p)
u=V((1,0,0)); v=V((0,-cp,-sp)); n=V((0,-sp,cp)); W,L=4.2,3.2
O=u*(-W/2)-v*(L/2)
cam(V((9,-13,9.5)),V((0,0,0)),ortho=6.1)
c=s.camera; bpy.context.view_layer.update(); mw=c.matrix_world.inverted(); q=(mw@(n*1.0))-(mw@V((0,0,0))); print('NORMAL_px_bei1500',q.x/6.1*1500,-q.y/6.1*1500)
def wd(a,b):
    def f(N,l,bs):
        c=ramp(N,l,rnd(N),[(0,a),(1,b)]); g=noise(N,l,5,8,(.4,7,7) if DIR else (8,.4,.4))
        l.new(mixc(N,l,.55,c,ramp(N,l,g,[(.3,(.7,)*3),(.65,(1.15,)*3)]),'MULTIPLY'),bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.7; bump(N,l,bs,g,.25,.004)
    return mat('w',f)
if i==0: # Innenbekleidung: Bretter quer
    DIR=1; mb=MB(); k=0
    while k<L-.01: mb.box(O+v*(k+.003),u*W,v*.154,n*.024,R.random()); k+=.16
    mb.obj(wd((.60,.42,.25),(.74,.56,.36)),.002)
if i==1: # Dampfbremse mit Klebestoessen
    boxo(O,u*W,v*L,n*.012,plain((.10,.24,.42),.32,bs=.5,scale=3),.002)
    for y in(1.05,2.15): boxo(O+v*y+n*.012,u*W,v*.07,n*.004,plain((.75,.76,.74),.4),0)
if i==2: # Sparren und Daemmung
    DIR=0; mb=MB(); xs=[0,.80,1.66,2.52,3.38,W-.08]
    for x in xs: mb.box(O+u*x,u*.08,v*L,n*.24,R.random())
    mb.obj(wd((.55,.37,.20),(.70,.50,.30)),.004)
    def wool(N,l,b):
        l.new(ramp(N,l,noise(N,l,9,10,(1,3,3)),[(.3,(.42,.30,.14)),(.7,(.72,.56,.31))]),b.inputs['Base Color']); b.inputs['Roughness'].default_value=1; bump(N,l,b,noise(N,l,20,10),.9,.03)
    wm=mat('wool',wool)
    for a,b in zip(xs[:-1],xs[1:]):
        k=0
        while k<L-.02: boxo(O+u*(a+.085)+v*(k+.004)+n*.01,u*(b-a-.09),v*1.055,n*.215,wm,.012); k+=1.067
if i==3: # Holzfaser-Unterdeckplatte
    mb=MB(); y=0;r=0
    def hf(N,l,b):
        l.new(mixc(N,l,1,ramp(N,l,noise(N,l,30,8),[(.3,(.30,.17,.085)),(.7,(.44,.27,.15))]),ramp(N,l,rnd(N),[(0,(.9,)*3),(1,(1.1,)*3)]),'MULTIPLY'),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; bump(N,l,b,noise(N,l,60,6),.4,.005)
    while y<L-.01:
        x=-(r%2)*.95; h=min(.6,L-y)
        while x<W:
            a,b=max(0,x),min(W,x+1.9); mb.box(O+u*(a+.003)+v*(y+.003),u*(b-a-.006),v*(h-.006),n*.08,R.random()); x+=1.9
        y+=.6;r+=1
    mb.obj(mat('hf',hf),.004)
if i==4: # Konter- und Traglattung
    DIR=0; mb=MB()
    for x in(0,.80,1.66,2.52,3.38,W-.06): mb.box(O+u*x,u*.06,v*L,n*.04,R.random())
    mb.obj(wd((.50,.33,.17),(.66,.46,.27)),.003); DIR=1; mb=MB(); y=.02
    while y<L-.03: mb.box(O+v*y+n*.04,u*W,v*.05,n*.03,R.random()); y+=.34
    mb.obj(wd((.52,.35,.18),(.68,.48,.28)),.003)
if i==5:
    def clay(N,l,b):
        c=ramp(N,l,rnd(N),[(0,(.36,.095,.045)),(1,(.54,.175,.09))]); l.new(mixc(N,l,.6,c,ramp(N,l,noise(N,l,6,7),[(.3,(.75,)*3),(.7,(1.2,)*3)]),'MULTIPLY'),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55; bump(N,l,b,noise(N,l,40,6),.2,.003)
    ob=pantiles(O,u,v,n,W,L,mat('c',clay)); ob.modifiers.new('s','SOLIDIFY').thickness=.014
render(out)
