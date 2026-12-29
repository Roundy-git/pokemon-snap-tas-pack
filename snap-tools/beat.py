from s1 import *
import random; random.seed(6); P=pickle.load(open('/tmp/w/keep/b6_b.p','rb'))['photos']
p=min(P,key=lambda p:abs(struct.unpack('>f',p[8:12])[0]+2112)); print('t,yaw',[(round(struct.unpack('>f',q[8:12])[0]),round(getpk(q,0)[0]),round(getpk(q,0)[4],2)) for q in P],'roundy',getpk(base,0)[0],getpk(base,0)[4])
E=struct.unpack('>3f',p[8:20]); q=getpk(p,0)[1:4]; ph=[];m=[]
for t in range(0,96,4):
    for s in range(14):
        at,_=aim_px(E,(q[0],q[1]+66,q[2]),random.gauss(31,2),random.gauss(18.5,1.5)); ph.append(setpk(setf(p,20,*at),0,t=float(t))); m.append(('beat',t))
t0=getpk(p,0)[0]
for t in range(0,50,3):
    for s in range(14):
        at,_=aim_px(E,(q[0],q[1]+66,q[2]),random.gauss(31,2),random.gauss(18.5,1.5)); ph.append(setpk(setf(p,20,*at),1,t=float(t))); m.append(('m2',t))
r=prun(ph,n=3); D={}
for k,a in zip(m,r): D.setdefault(k,[]).append((a['score'],a['same']))
for k,v in D.items(): s=sorted(x[0] for x in v); print(k,'med',s[7],'max',s[-1],'>=4400',sum(x>=4400 for x in s),'/14 mean bonus',round(sum(x[1] for x in v)/14))
