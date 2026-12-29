from s1 import *; import random
sd=int(sys.argv[1]); N=int(sys.argv[2]); random.seed(sd); ph=[];K=[]
for i in range(N):
    x=random.uniform(-2145,-2024); E=eye_at(x); t=random.uniform(0,50); t3=random.uniform(0,50)
    at,_=aim_px(E,M2C,random.uniform(6,26),random.uniform(4,14)); ph.append(setpk(setpk(setf(hid,8,*E,*at),1,t=t),6,t=t3)); K.append((x,t,t3))
r=prun(ph); pickle.dump([(k,a['clr'][1],a['tot'][1],a['clr'][6],a['tot'][6]) for k,a in zip(K,r)],open(f'/tmp/w/map2_{sd}.p','wb'))
