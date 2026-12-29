from s1 import *; from hm import ground
import random; random.seed(int(sys.argv[1])); ph=[];m=[]; reach=pickle.load(open('/tmp/w/reach.p','rb'))
while len(ph)<1750:
    x=random.uniform(-2120,-2100); t=random.uniform(1.5,6.5); E=eye_at(x); X,Z=random.choice(reach); X+=random.uniform(-10,10); Z+=random.uniform(-10,10)
    d=math.hypot(X-E[0],Z-E[2]); a1=math.atan2(X-E[0],Z-E[2]); a2=math.atan2(-450-E[0],160-E[2]); sep=math.degrees(a2-a1)
    if not(200<d<275 and -2<sep<24): continue
    g=ground(X,Z)[0]; yaw=random.uniform(0,6.283); b=random.choice([38,41,113,0.5])
    p=setpk(setpk(setf(base,8,*E),0,X,g,Z,yaw,t=float(b)),1,t=t)
    at,_=aim_px(E,(X,g+66,Z),random.gauss(30.5,2),random.gauss(17.8,1.5)); ph.append(setf(p,20,*at)); m.append((x,t,(X,Z),yaw,b,d,sep))
r=prun(ph,n=4); pickle.dump((m,[(a['score'],a['same'],a['clr'][:2],a['tot'][:2]) for a in r]),open('/tmp/w/j2_%s.p'%sys.argv[1],'wb'))
