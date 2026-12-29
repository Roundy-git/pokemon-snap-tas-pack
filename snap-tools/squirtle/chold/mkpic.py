import pickle; from oraclev import *; from ren import ren; from g11 import ok
from PIL import Image,ImageDraw,ImageFont
P=[base]
for t in('VR4_15','VR9_4'):
    L=[p for p in pickle.load(open(f'/tmp/w/{t}.ph','rb')) if ok(p)]; r=prun(L); P.append(L[max(range(len(r)),key=lambda i:r[i]['score'])])
r=prun(P); T=['Your WR','Emulator run, all 5 in frame','Emulator run, 4 in frame']
for p in r: print(p['score'],p['same'],p['clr'][:5],p['tot'][:5])
I=[i.crop((266,102,547,312)).resize((562,420),Image.LANCZOS) for i in ren(P)]
o=Image.new('RGB',(562*3+20,480),'white'); d=ImageDraw.Draw(o); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
for k,i in enumerate(I): o.paste(i,(572*k,60)); d.text((572*k+8,17),f"{T[k]}: {r[k]['score']}",fill='black',font=f)
o.save('/tmp/w/sh/real5500.png')
