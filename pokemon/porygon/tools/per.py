import sys; A=sys.argv[1:]
from ra import *
from gmap import ground
import random
F,T,sd=A[0],int(A[1]),int(A[2]); FREE=A[3]; SEC=float(A[4])
import time
p=pickle.load(open(F,'rb'))[T]; W=(2000.,0.,2500.)
def ent(p):
    o=[]
    for i in range(12):
        u=struct.unpack('>I5f',p[0x20+24*i:0x38+24*i])
        if u[0]!=0xffffffff and u[0]>>19==137: o.append((i,u))
    return o
E0=ent(p); w0=struct.unpack('>3f',p[8:20])
if sd==0:
    for i,u in E0: print(i,hex(u[0]),[round(float(x),2) for x in u[1:]])
# identify by z: P2 highest y
k2=max(E0,key=lambda e:e[1][3])[0]; rest=[e for e in E0 if e[0]!=k2]; k3=max(rest,key=lambda e:e[1][2])[0]; k1=[e[0] for e in rest if e[0]!=k3][0]
y0,t0=ya(p); rnd=random.Random(sd)
def mk(v):
    q=p; 
    for k,(dx,dz,dy,dt) in ((k1,v[4:8]),(k2,v[8:12]),(k3,v[12:16])):
        u=dict(E0)[k]; x,z=u[2]+dx,u[4]+dz
        y=u[3]
        if dx or dz:
            a=ground(x+OX,z+OZ); b=ground(u[2]+OX,u[4]+OZ)
            if a is None or b is None: return None
            y=u[3]+a[0]-b[0]
        q=q[:0x20+24*k]+struct.pack('>I5f',u[0],max(0,u[1]+dt),x,y,z,u[5]+dy)+q[0x38+24*k:]
    e=(w0[0]+v[2],w0[1],w0[2]+v[3]); yy,pt=y0+v[0],t0+v[1]
    return setf(q,8,*e,e[0]+20*math.cos(pt)*math.sin(yy),e[1]+20*math.sin(pt),e[2]+20*math.cos(pt)*math.cos(yy))
OX,OZ=OFF=eval(A[5]) if len(A)>5 else (2000,2500)
SG=[.03,.03,8,12, 6,6,.15,2, 25,25,.4,8, 8,8,.3,5]; ok={'v':(0,1),'e':(2,3),'1':(4,5,6),'a':(7,),'2':(8,9,10,11),'3':(12,13,14),'c':(15,)}
idx=[i for c in FREE for i in ok[c]]
v=[0.]*16; r=prun([mk(v)])[0]; B=r['score']; b=(B,r); base=B; n=0; t1=time.time()
while time.time()-t1<SEC:
    V=[]
    for j in range(16):
        s=10**(-1.0*rnd.random()); V.append([x+(SG[i]*s*rnd.gauss(0,1) if i in idx and (rnd.random()<.5 or i<2) else 0) for i,x in enumerate(v)])
    V=[z for z in V if mk(z)]; R=prun([mk(z) for z in V]); n+=len(V)
    for z,r in zip(V,R):
        s=r['score']+.1*(r['clr'][0]>0)
        if s>=b[0]: b=(s,r); v=z
r=b[1]; print(FREE,sd,'base',base,'->',r['score'],r['same'],r['clr'][:3],r['tot'][:3],'n',n,[round(v[i],2) for i in idx],flush=True)
