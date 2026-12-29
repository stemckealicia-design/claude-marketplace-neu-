import numpy as np; from PIL import Image, ImageFilter
W,H=2400,760; rng=np.random.default_rng(11)
def n2(fx,fy,seed):
    r=np.random.default_rng(seed); a=(r.random((fy+3,fx+3))*255).astype('uint8'); return np.asarray(Image.fromarray(a).resize((W+200,H+200),Image.BICUBIC),float)[100:100+H,100:100+W]/255
def fb(fx,fy,seed,o=5): 
    s=sum(n2(fx*2**i,fy*2**i,seed+i)*.55**i for i in range(o)); s-=s.min(); return s/s.max()
def line(amp,y0,seed,f):
    r=np.random.default_rng(seed); x=np.arange(W); y=np.zeros(W)
    for o in range(6):
        k=int(f*2**o)+4; p=r.normal(size=k); xp=np.linspace(-50,W+50,k); g=np.interp(x,xp,p); w=max(3,int(W/(f*2**o)*.35)); ker=np.hanning(2*w+1); g=np.convolve(np.pad(g,w,'edge'),ker/ker.sum(),'valid'); y+=g*.42**o
    return y*amp+y0
yy=np.arange(H)[:,None].astype(float)
col=np.zeros((H,W,3)); alpha=np.zeros((H,W)); mist=np.array([222,230,231.])
L=[(46,300,(188,203,210),3,4,3,.0),(52,365,(168,187,194),21,4,2.2,.15),(44,440,(138,161,168),33,3,1.5,.6),(40,525,(104,130,135),47,3,.9,1)]
fog=fb(4,7,90)
for amp,y0,c,sd,f,blur,tree in L:
    r=line(amp,y0,sd,f)
    if tree:
        t=np.zeros(W); x=0; q=np.random.default_rng(sd+1); dens=np.interp(np.arange(W),np.linspace(0,W,40),q.random(40))
        while x<W:
            h=q.uniform(.35,1)**1.5*24*tree*(.5+dens[min(x,W-1)]); w=h*.24+1.5; a=np.arange(max(0,int(x-w)),min(W,int(x+w)+1)); t[a]=np.maximum(t[a],h*np.clip(1-np.abs(a-x)/w,0,1)**.8); x+=q.integers(2,7)
        r=r-t
    a=np.clip(yy-r[None,:]+.5,0,1); a=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur)),float)/255
    depth=np.clip((yy-y0+20)/230,0,1)**.8; k=np.clip(depth*.75+(fog-.42)*.9*np.clip(depth*3,0,1),0,1)[...,None]
    tex=1+(fb(60,40,sd+70,3)-.5)[...,None]*.10*tree
    lay=np.array(c)[None,None]*tex*(1-k)+mist*k
    col=col*(1-a[...,None])+lay*a[...,None]; alpha=alpha+a*(1-alpha)
im=np.dstack([np.clip(col/np.maximum(alpha,1e-3)[...,None],0,255) if False else np.clip(np.where(alpha[...,None]>0,col/np.maximum(alpha[...,None],.02),mist),0,255),alpha*255]).astype('uint8')
Image.fromarray(im,'RGBA').save('../assets/img/huegel.webp',quality=86,alpha_quality=90,method=6)
# Wolken: weiche Kachel ueber dem Himmelsverlauf
c=fb(3,6,140,6); c2=np.clip((c-.45)*2.2,0,1); fade=np.sin(np.linspace(0,np.pi,H))[:,None]**.7
Image.fromarray(np.dstack([np.full((H,W,3),246),c2*fade*175]).astype('uint8'),'RGBA').resize((1600,506)).save('../assets/img/wolken.webp',quality=70,alpha_quality=70,method=6)
