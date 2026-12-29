from s1 import *
import random; random.seed(int(sys.argv[1])); ph=[];m=[]
for i in range(3000):
    x=random.uniform(-2126,-2096); t=random.uniform(0,8); px,py=random.uniform(4,60),random.uniform(5,44); E=eye_at(x)
    at,_=aim_px(E,M2C,px,py); ph.append(setpk(setf(hid,8,*E,*at),1,t=t)); m.append((x,t,px,py))
r=prun(ph,n=4); pickle.dump((m,[(a['clr'][1],a['tot'][1]) for a in r]),open('/tmp/w/vis3_%s.p'%sys.argv[1],'wb'))
