from s1 import *; from hm import ground
import random; random.seed(int(sys.argv[1])); ph=[];m=[]
for i in range(2000):
    x=random.uniform(-2120,-2106); t=random.uniform(2,6); E=eye_at(x); X,Z=random.choice([(-1910,776),(-1904,765),(-1899,756),(-1895,748),(-1889,743),(-1886,734),(-1882,725)]); g=ground(X,Z)[0]
    yaw=math.atan2(E[0]-X,E[2]-Z)+random.uniform(-.3,.6); b=random.choice([37,39,111,114])
    p=setpk(setpk(setf(base,8,*E),0,X,g,Z,yaw,t=float(b)),1,t=t)
    at,_=aim_px(E,(X,g+66,Z),random.gauss(30.5,2),random.gauss(17.8,1.5)); ph.append(setf(p,20,*at)); m.append((x,t,(X,Z),yaw,b))
r=prun(ph,n=4); pickle.dump((m,[(a['score'],a['same'],a['clr'][:2],a['tot'][:2]) for a in r]),open('/tmp/w/j4_%s.p'%sys.argv[1],'wb'))
