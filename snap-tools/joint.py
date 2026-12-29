from s1 import *; from hm import ground
import random; random.seed(int(sys.argv[1])); ph=[];m=[]
S=[(-1888,736),(-1884,729),(-1882,724),(-1876,715),(-1872,707)]
for i in range(1700):
    x=random.uniform(-2120,-2106); t=random.uniform(1.5,6.5); E=eye_at(x); X,Z=random.choice(S); g=ground(X,Z)[0]; yaw=random.choice([2.92,5.16]); b=random.choice([38,41,44,109,113,117,148.5,0.5])
    p=setpk(setpk(setf(base,8,*E),0,X,g,Z,yaw,t=float(b)),1,t=t); lo=66 if yaw<3 else 66
    at,_=aim_px(E,(X,g+66,Z),random.gauss(30.5,2.5),random.gauss(17.8,1.5)); ph.append(setf(p,20,*at)); m.append((x,t,(X,Z),yaw,b))
r=prun(ph,n=4); pickle.dump((m,[(a['score'],a['same'],a['clr'][:2],a['tot'][:2]) for a in r]),open('/tmp/w/joint_%s.p'%sys.argv[1],'wb'))
