# synthetic states on the real stopping line. seed n json{z,cx,t,beat,px,py ranges}
from s1 import *; from hm import ground
import random,json; random.seed(int(sys.argv[1])); C=dict(z=[734,752],cx=[-2121,-2106],t=[0.5,8],beat=[37,43],px=[33,40],py=[15.5,19.5],out='syn'); C.update(json.loads(sys.argv[3]) if len(sys.argv)>3 else {}); U=lambda k:random.uniform(*C[k]); ph=[];K=[]
for i in range(int(sys.argv[2])):
    z=U('z'); X=-1882-.53*(z-724); g=ground(X,z)[0]; x=U('cx'); E=eye_at(x); t=U('t')%50; b=U('beat'); px=U('px'); py=U('py'); at,_=aim_px(E,(X,g+66,z),px,py)
    ph.append(setpk(setpk(setf(base,8,*E,*at),0,X,g,z,5.08,t=b),1,t=t)); K.append((z,x,t,b,px,py))
r=prun(ph); pickle.dump([(a['score'],a['same'],k) for k,a in zip(K,r)],open(f'/tmp/w/syn_{C["out"]}_{sys.argv[1]}.p','wb'))
