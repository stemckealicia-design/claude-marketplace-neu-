import os, sys
from PIL import Image
Q=sys.argv[1]+'/'; O='../assets/img/'; Image.MAX_IMAGE_PIXELS=None
import numpy as np; from PIL import ImageFilter, ImageDraw
RUHE={'F_d.png':[(.0,.09,.50,.165,.45),(.0,.19,.52,.315,.45),(.0,.34,.48,.445,.5),(.0,.545,.49,.65,.5),(.0,.715,.53,.80,.8),(.0,.893,.62,.965,.85)],
 'F_m.png':[(.0,.05,1,.17,.5),(.0,.258,.98,.36,.5),(.0,.37,.98,.475,.5),(.0,.515,.98,.62,.5),(.0,.752,.84,.86,.8),(.0,.905,1,.965,.85)]}
def ruhe(i,src):
    'Kontrast der Textur unter den Textfeldern weich zuruecknehmen'
    m=Image.new('L',(i.width//8,i.height//8),0); d=ImageDraw.Draw(m); 
    for a,b,c,e,k in RUHE[src]: d.rectangle([a*m.width-20,b*m.height,c*m.width,e*m.height],fill=int(255*k))
    m=m.filter(ImageFilter.GaussianBlur(9)).resize(i.size,Image.BICUBIC)
    w=i.resize((i.width//24,i.height//24),Image.BOX).filter(ImageFilter.GaussianBlur(2)).resize(i.size,Image.BICUBIC); w.putalpha(i.getchannel('A')); return Image.composite(w,i,m)
def ex(src,dst,w=None,q=80,box=None):
    if not os.path.exists(Q+src): print('fehlt',src); return
    i=Image.open(Q+src)
    if src in RUHE and not box: i=ruhe(i,src)
    if box: i=i.crop([int(b*d) for b,d in zip(box,(i.width,i.height)*2)])
    if w and i.width!=w: i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    i.save(O+dst,quality=q,method=6) if dst.endswith('webp') else i.convert('RGB').save(O+dst,quality=86)
    print(dst,i.size,os.path.getsize(O+dst)//1024,'KB')
ex('F_d.png','haus-d.webp',q=74); ex('F_d.png','haus-d-1400.webp',1400,q=76); ex('F_m.png','haus-m.webp',q=74)
ex('F_d.png','gaube.webp',1300,82,(.52,.285,1,.285+.48*2400/4977)); ex('F_d.png','traufe.webp',1200,82,(.5,.60,1,.60+.5*2400/4977))
for i in range(6): ex(f'F_L{5-i}.png',f'lage-{i}.webp',q=82)
for i in range(5): ex(f'F_pat{i}.png',f'pat-{i}.webp',q=80)
for k in 'schiefer ziegel biber zink kupfer'.split():
    ex(f'F_mat_{k}.png',f'mat-{k}.webp',q=80); ex(f'F_mat_{k}.png',f'm-{k}.webp',96,80,(.47,.36,.53,.45))
for k in 'alt neu p1 p2 p3 p4 first'.split(): ex(f'F_{k}.png',f'{k}.webp',q=80)
for k in 'alt-detail schieferwand'.split(): ex(f'F_{k}.png',f'{k}.webp',1300,82)
ex('F_pat1.png','falz.webp',1200,82,(.2,0,.8,1))
