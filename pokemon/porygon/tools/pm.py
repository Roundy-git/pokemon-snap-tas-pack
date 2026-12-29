from gmap import *
from PIL import Image,ImageDraw
import math
BAD={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
x0,x1,z0,z1=500,6500,500,7000; S=6
W=(x1-x0)//S;H=(z1-z0)//S; im=Image.new('RGB',(W,H)); px=im.load(); cnt={}
for i in range(W):
    for j in range(H):
        g=ground(x0+i*S,z0+j*S)
        if g is None: continue
        c=g[1]; cnt[c]=cnt.get(c,0)+1; px[i,j]=((c>>16),(c>>8)&255,c&255)
d=ImageDraw.Draw(im)
def P(x,z,c,t=''): X,Y=(x-x0)/S,(z-z0)/S; d.ellipse([X-4,Y-4,X+4,Y+4],fill=c); d.text((X+6,Y-5),t,fill='white')
for a,b,t in(((1822,1503),(1958,1623),'P1'),((3737,3819),(3704,3635),'P2'),((1750,2996),(1848,2813),'P3')): P(*a,'red',t); P(*b,'yellow',t+'j')
for k in range(0,11): d.text((k*1000/S-x0/S,2),str(k*1000),fill='white'); d.text((2,(k*1000-z0)/S),str(k*1000),fill='white'); d.line([0,(k*1000-z0)/S,W,(k*1000-z0)/S],fill=(60,60,60)); d.line([(k*1000-x0)/S,0,(k*1000-x0)/S,H],fill=(60,60,60))
im.save('gm.png'); print({hex(k):(v,k in BAD) for k,v in cnt.items()})
