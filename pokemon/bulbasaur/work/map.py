from B import *
from PIL import Image,ImageDraw
X0,X1,Z0,Z1,S=-600,5200,-5000,0,5
W,Hh=(X1-X0)//S,(Z1-Z0)//S; im=Image.new('RGB',(W,Hh)); px=im.load(); ty={}
for i in range(0,W):
    for j in range(0,Hh):
        t,h=gnd(X0+i*S,Z0+j*S); ty[t]=ty.get(t,0)+1
        c=int(max(0,min(200,h/4+40)))
        px[i,j]=(40,60,140) if t==0x337FB2 else (110,40,40) if t in(0x007F66,0x00FF00,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2) or t<0 else (c//2,c+50,c//2)
print({hex(k&0xffffffff):v for k,v in ty.items()})
d=ImageDraw.Draw(im); f=lambda x,z:((x-X0)/S,(z-Z0)/S)
for l in(0,1): d.line([f(*rail(k*.01,l)) for k in range(290)],fill=(255,255,255))
for k in range(0,29): a=f(*rail(k*.1,.5)); d.text(a,'%.1f'%(k*.1),fill=(255,255,0))
for n,x,z in(('A',600,-2747),('B',930,-3470),('C',1368,-4224)): a=f(x,z); d.ellipse([a[0]-4,a[1]-4,a[0]+4,a[1]+4],fill=(255,0,255)); d.text(a,n,fill=(255,255,255))
im.save('/tmp/map.png')
