# seed hunt from the video's setup
from s1 import *; from hm import ground
import random; random.seed(9); ph=[];g0=[]
for i in range(600):
    x=-2118+random.gauss(0,2); E=eye_at(x); X=-1883+random.gauss(0,3); Z=737+random.gauss(0,3); g=ground(X,Z)[0]; at,_=aim_px(E,(X,g+66,Z),34.6+random.gauss(0,1),16+random.gauss(0,1)); t=random.uniform(0,9); b=40+random.gauss(0,2)
    ph.append(setpk(setpk(setf(base,8,*E,*at),0,X,g,Z,5.05,t=b),1,t=t)); g0.append((x,t,b,None))
A=[]
for p,g,a in zip(ph,g0,prun(ph,n=4)):
    o=sorted([i for i in range(12) if a['tot'][i]],key=lambda i:-a['tot'][i])[:2]
    if len(o)==2 and a['score']>=4380: c=(a['clr'][o[0]],a['tot'][o[0]],a['clr'][o[1]],a['tot'][o[1]]); A.append((a['score']+c[2]/c[3],(a['score'],a['same'])+c,g,p))
pickle.dump(A,open('/tmp/w/huntw.p','wb')); print(len(A))
