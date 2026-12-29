import pickle,math
from oraclev import *; from ren import ren
B=pickle.load(open('/tmp/w/pl2_60.p','rb')); seen=[]; P=[]
for b in B:
    AP,E,yaw,pit,ts,d=b[1]; S=[(a[0]-50*math.sin(t),a[1]-50*math.cos(t)) for a,t in AP]
    if any(max(min(math.dist(x,y) for y in q) for x in S)<45 for q in seen): continue
    seen.append(S); P.append(b[3]); print(b[0],b[2]['same'],b[2]['clr'][:5],'eye',[round(v) for v in E],'D',[round(v) for v in d]); 
    for (a,t),s in zip(AP,S): print('     apple',a,'stand',[round(v) for v in s],'comes from',[round(a[0]-250*math.sin(t)),round(a[1]-250*math.cos(t))])
    if len(P)>=4: break
from PIL import Image
I=[i.convert('RGB').crop((266,102,547,312)) for i in ren(P)]; o=Image.new('RGB',(281*len(I),210)); [o.paste(i,(281*k,0)) for k,i in enumerate(I)]; o.resize((o.width*3//2,315)).save('/tmp/w/sh/plan.png'); print(prun(P)[0]['score'])
