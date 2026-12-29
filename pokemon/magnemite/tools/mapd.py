import numpy as np,pickle
from PIL import Image,ImageDraw
z=np.load('/tmp/mg/g5.npz'); H,T,xs,zs=z['H'],z['T'],z['xs'],z['zs']
bad={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
B=np.isin(T,list(bad)); g=np.clip((H+50)/500,0,1)*255; im=np.stack([g,g,g],-1).astype('u1'); im[B]=im[B]//2+np.array([110,0,0],'u1')
lv=np.floor(H/20); ed=(lv[1:,1:]!=lv[:-1,1:])|(lv[1:,1:]!=lv[1:,:-1]); im[1:,1:][ed]=(im[1:,1:][ed]*.6).astype('u1')
im=Image.fromarray(im).resize((len(xs)*4,len(zs)*4),0); d=ImageDraw.Draw(im)
P=lambda x,z:((x-xs[0])/20*4,(z-zs[0])/20*4)
o=pickle.load(open('/tmp/w/bz/g1.p','rb'))
for s,_ in o:
    if s['k'] in(4,5): x,y,q=s['eye']; x-=4000*(s['k']==4); a,b=P(x,q); d.ellipse((a-2,b-2,a+2,b+2),fill=(255,255,0))
for n,(x,q) in enumerate(((-1063,-1115),(-1682,-885),(-499,-437),(-954,-684))): a,b=P(x,q); d.ellipse((a-6,b-6,a+6,b+6),outline=(0,255,255),width=3); d.text((a+8,b),'M%d'%(n+1),fill=(0,255,255))
for v in range(-3000,1801,500): a,_=P(v,-3000); d.text((a,2),str(v),fill=(0,255,0)); _,b=P(-3200,min(v,2000)); d.text((2,b),str(v),fill=(0,255,0))
im.save('/tmp/mg/map.png')
