from s1 import *
import random; random.seed(4); A=(-2089,374,1313); ph=[];K=[]
P5=sorted((s['eye'] for s in L if s['blk'] or 1),key=lambda e:e[0]); P5=[[-2708,213,1541],[-2615,218,1508],[-2491,227,1422],[-2407,243,1329],[-2369,257,1277],[-2306,287,1179]]+[e for e in P5 if -2300<e[0]<-2030]; print('path',[round(v) for v in P5[0]],[round(v) for v in P5[-1]],len(P5))
def eye(x):
    for a,b in zip(P5,P5[1:]):
        if a[0]<=x<=b[0]: k=(x-a[0])/max(1e-6,b[0]-a[0]); return [a[i]+k*(b[i]-a[i]) for i in range(3)]
for i in range(2000):
    x=random.uniform(-2700,-2250); E=eye(x); 
    if i%2: # Meowth 2 only
        at,_=aim_px(E,M2C,random.uniform(10,54),random.uniform(8,40)); ph.append(setpk(setf(hid,8,*E,*at),1,t=random.uniform(0,50))); K.append(('M2 alone',x))
    else: # dancing ledge Meowth in the middle, Meowth 2 real
        at,_=aim_px(E,(A[0],A[1]+50,A[2]),random.uniform(24,40),random.uniform(20,28)); ph.append(setpk(setpk(setf(base,8,*E,*at),0,*A,math.atan2(E[0]-A[0],E[2]-A[2]),t=random.choice([37,38,113])),1,t=random.uniform(0,50))); K.append(('ledge',x))
r=prun(ph,n=4); D={}
for (n,x),a in zip(K,r):
    E=eye(x); D.setdefault((n,round(x/50)*50),[]).append((a['score'],a['same'],a['clr'][1],a['clr'][0],a['tot'][1],math.dist(E,A)))
for k,v in sorted(D.items()): print(k,len(v),'best score',max(q[0] for q in v),'max bonus',max(q[1] for q in v),'M2 clear max',max(q[2] for q in v),'M2 total max',max(q[4] for q in v),'front clr max',max(q[3] for q in v),'dist %d'%min(q[5] for q in v))
