from s1 import *
import random; random.seed(int(sys.argv[1])); ph=[];m=[]
for i in range(2300):
    x=random.uniform(-2122,-2098); t=random.choice([random.uniform(0,6),random.uniform(0,50)]); px,py=random.uniform(1,63),random.uniform(1,47); E=eye_at(x)
    at,_=aim_px(E,M2C,px,py); ph.append(setpk(setf(hid,8,*E,*at),1,t=t)); m.append((x,t,px,py))
r=prun(ph,n=4); pickle.dump((m,[(a['clr'][1],a['tot'][1]) for a in r]),open('/tmp/w/vis2_%s.p'%sys.argv[1],'wb'))
