from s1 import *; from hm import ground
import random; random.seed(int(sys.argv[1])); ph=[];K=[]
for i in range(int(sys.argv[2])):
    X0,Z0=random.choice([(-1883,737),(-1880,727),(-1906,672),(-1912,662),(-1878,742)]); mx=(random.choice([31.5,34.6]) if Z0>700 else random.choice([25,29])); x=random.uniform(-2122,-2111); E=eye_at(x)
    X=X0+random.gauss(0,3); Z=Z0+random.gauss(0,3); g=ground(X,Z)[0]; Y=5.05+math.atan2(E[0]-X,E[2]-Z)-math.atan2(-2118+1883,791-737)
    at,_=aim_px(E,(X,g+66,Z),mx+random.gauss(0,1),16+random.gauss(0,1.2)); t=random.uniform(1.5,7.5)
    ph.append(setpk(setpk(setf(base,8,*E,*at),0,X,g,Z,Y,t=40+random.gauss(0,2)),1,t=t)); K.append(((X0,Z0),mx))
r=prun(ph,n=4); D={}
for k,a in zip(K,r):
    for q in((k[0],'any'),('any',k[1])): D.setdefault(q,[]).append((a['score'],a['same']))
for k,v in sorted(D.items(),key=str): s=[x[0] for x in v]; print(k,len(v),'bonus %.0f'%(sum(x[1] for x in v)/len(v)),{t:'%.1f%%'%(100*sum(x>=t for x in s)/len(s)) for t in(4400,4450,4470,4490,4500,4510)})
