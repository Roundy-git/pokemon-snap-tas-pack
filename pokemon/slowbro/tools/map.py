import sys; sys.path.insert(0,'/tmp/w'); from ai import *
from PIL import Image,ImageDraw,ImageFont
import pickle,glob
X0,X1,Z0,Z1=30,95,-62,20; S=14
def raster(): 
    g=20
    i0,i1,j0,j1=int((Z0-z0)/st),int((Z1-z0)/st),int((X0-x0)/st),int((X1-x0)/st)
    t=ty[i0:i1,j0:j1]; im=np.zeros(t.shape+(3,),'u1'); im[:]=(196,190,180)
    im[t==0x337fb2]=(150,195,225); im[al[i0:i1,j0:j1]==1]=(176,208,150); im[t==0x7f4c00]=(222,184,120)
    return Image.fromarray(im).resize(((X1-X0)*S,(Z1-Z0)*S),Image.LANCZOS)
I=raster(); d=ImageDraw.Draw(I,'RGBA'); f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
P=lambda x,z:((x-X0)*S,(z-Z0)*S)
for n,c in(('A',(200,60,60,90)),('B',(90,60,190,90))):
    o=np.load('traj_%s.npy'%n)[:14]
    for tr in o: d.line([P(*q) for q in tr[:300]],fill=c,width=2)
for fn in glob.glob('b3_h*.p'):
    for k,t in pickle.load(open(fn,'rb')).items():
        q=[P(r[1],r[3]) for r in t if r[1]]; d.line(q,fill=(20,20,20,255),width=4)
for (x,z),t in(((47.78,-38.34),'1st Slowbro\nappears here'),((54.82,-15.46),'2nd Slowbro\nappears here')):
    a,b=P(x,z); d.ellipse((a-8,b-8,a+8,b+8),fill=(200,0,0,255)); d.multiline_text((a-150,b+6),t,fill=(0,0,0,255),font=f(16))
a,b=P(52.87,-20.26); d.ellipse((a-7,b-7,a+7,b+7),fill=(0,60,200,255)); d.text((a-150,b-10),"Roundy's cart",fill=(0,40,140,255),font=f(16))
a,b=P(54.1,-36.77); d.ellipse((a-6,b-6,a+6,b+6),fill=(255,255,255,255),outline=(0,0,0,255)); d.text((a+12,b+12),"back Slowbro in the 4,890",fill=(0,0,0,255),font=f(16))
y=(Z1-Z0)*S-130; d.rectangle((8,y,520,y+122),fill=(255,255,255,235))
for i,(c,t) in enumerate((((222,184,120),'bank'),((176,208,150),'open hill, nothing stops Slowbro'),((196,190,180),'cliff, blocks Slowbro'),((90,60,190),'simulated walks, 5 min each (red = 1st, purple = 2nd)'),((20,20,20),'walks from the real game (BizHawk)'))): d.rectangle((16,y+8+i*22,34,y+22+i*22),fill=c); d.text((42,y+6+i*22),t,fill=(0,0,0),font=f(14))
I.save('/tmp/w/map.png'); print(I.size)
