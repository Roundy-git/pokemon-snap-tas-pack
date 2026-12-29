# fixed front spot, wide cart/idle/aim search: seed n X Z face json
from s1 import *; from hm import ground
import random,json; random.seed(int(sys.argv[1])); X,Z,F=map(float,sys.argv[3:6]); C=dict(cx=[-2150,-2080],t=[0,50],beat=[37,43],px=[24,44],py=[14,20]); C.update(json.loads(sys.argv[6]) if len(sys.argv)>6 else {}); U=lambda k:random.uniform(*C[k]); ph=[];K=[]; g=ground(X,Z)[0]; print('ground',g)
for i in range(int(sys.argv[2])):
    x=U('cx'); E=eye_at(x); t=U('t')%50; b=U('beat'); px=U('px'); py=U('py'); at,_=aim_px(E,(X,g+66,Z),px,py)
    ph.append(setpk(setpk(setf(base,8,*E,*at),0,X,g,Z,F,t=b),1,t=t)); K.append((x,t,b,px,py))
t0=time.time(); r=prun(ph); O=sorted(((a['score'],a['same'],*[round(v,1) for v in k]) for k,a in zip(K,r)),reverse=True); pickle.dump(O,open(f'/tmp/w/sy2_{sys.argv[1]}.p','wb')); print(len(O),time.time()-t0,{t:sum(o[0]>=t for o in O) for t in(4400,4430,4450,4470,4490,4510)}); [print(o) for o in O[:8]]
