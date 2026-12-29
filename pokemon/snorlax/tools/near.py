from arm1 import turn
from sl import *
import random; random.seed(77)
J=[('yours',sv[0xcc80:0xcc80+0x3a0])]+[('yours',pickle.load(open('/tmp/w/fin_Cj11.p','rb'))[0])]*1+[('new',pickle.load(open(f'/tmp/w/fin_Cn{i}.p','rb'))[0]) for i in(4,5,15)]
P=[p for _,p in J];G=[(k,0,i) for i,(k,_) in enumerate(J)]
for i,(k,p) in enumerate(J):
    for R in(.02,.05,.1,.25,.5):
        for _ in range(75 if k=='yours' else 50):
            th=random.uniform(0,2*math.pi); P.append(turn(p,R*math.cos(th),R*math.sin(th))); G.append((k,R,i))
r=prun(P); pickle.dump((G,[a['score'] for a in r]),open('/tmp/w/near.p','wb'))
for k in('yours','new'):
    for R in(0,.02,.05,.1,.25,.5): v=[a['score'] for a,g in zip(r,G) if g[:2]==(k,R)]; print(k,R,len(v),'4060+ %.2f'%(sum(s>=4060 for s in v)/len(v)),'4080',sum(s>=4080 for s in v))
