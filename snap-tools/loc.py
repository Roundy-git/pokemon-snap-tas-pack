# local cloud round given states: seed n X Z, states list
from s1 import *; from hm import ground
import random,json; random.seed(int(sys.argv[1])); n=int(sys.argv[2]); X,Z=map(float,sys.argv[3:5]); g=ground(X,Z)[0]
for S in json.loads(sys.argv[5]):
    ph=[];K=[]
    for i in range(n):
        x,t,b,px,py=[c+random.gauss(0,s) for c,s in zip(S,(1,2,.7,1.2,1.0))]; E=eye_at(x); at,_=aim_px(E,(X,g+66,Z),px,py); t%=50
        ph.append(setpk(setpk(setf(base,8,*E,*at),0,X,g,Z,5.08,t=b),1,t=t)); K.append((x,t,b,px,py))
    r=prun(ph); O=sorted(((a['score'],*[round(v,1) for v in k]) for k,a in zip(K,r)),reverse=True); print(S,{t:sum(o[0]>=t for o in O) for t in(4400,4430,4450,4470,4490,4500,4510,4520)},O[:3],flush=True)
