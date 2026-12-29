from s1 import *
import random; random.seed(1); ph=[];m=[]
def add(side,px,py):
    x=random.uniform(-2120,-2100); t=random.uniform(0,8); E=eye_at(x); at,_=aim_px(E,M2C,px,py); ph.append(setpk(setf(hid,8,*E,*at),1,t=t)); m.append((side,x,t,px,py))
for k in range(450):
    add('L',random.uniform(-3,2),random.uniform(6,42)); add('R',random.uniform(62,67),random.uniform(6,42)); add('T',random.uniform(6,58),random.uniform(-4,3)); add('B',random.uniform(6,58),random.uniform(45,52))
r=prun(ph,n=4); R=[(a['clr'][1],a['tot'][1]) for a in r]; pickle.dump((m,R,ph),open('/tmp/w/crop.p','wb'))
D={}
for k,b in zip(m,R):
    v=k[4] if k[0] in'TB' else k[3]; D.setdefault((k[0],math.floor(v)),[]).append((bonus(*b) if b[1] else 0,)+b)
for k,v in sorted(D.items()): print(k,len(v),'mean',round(sum(q[0] for q in v)/len(v)),'max',max(v),'>=100:',sum(q[0]>=100 for q in v))
