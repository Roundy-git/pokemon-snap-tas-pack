from B import *
import pickle,time,random
import numpy as np
w=int(sys.argv[1]); random.seed(w+int(sys.argv[2])); PT=pickle.load(open('path32.p','rb')); e=Biz('t46_%d'%w,secs=80); e.step(); t0=time.time(); H=[];N=0
wr=lambda a:(a+np.pi)%(2*np.pi)-np.pi
par=pickle.load(open('T15.p','rb')); a,m,gap,ln=17,14,13,73; on=set(range(a,a+m))|set(range(a+m+gap,a+ln+gap)); N0=140; k1=[70,78,82,86][w]
e.load('/srv/bz/w/T15.State')
def st(): return {k[1]:v for k,v in stars(e).items() if k[0]==121}
for n in range(N0): e.step('R' if n in on else '',-100 if 50<=n<k1 else 0,100 if 50<=n<78 else 0)
e.save('/srv/bz/w/H%d.State'%w); s=st(); idx=lambda k,p:int(np.linalg.norm(PT[k]-np.array(p),axis=1).argmin()); i0={k:idx(k,s[k]['p']) for k in(2,3)}; y0={k:s[k]['yaw'] for k in(2,3)}
for _ in range(20): e.step()
s=st(); rt={k:wr(s[k]['yaw']-y0[k])/(idx(k,s[k]['p'])-i0[k]) for k in(2,3)}
while time.time()-t0<55:
    N+=1; nf=random.randint(4,38); d=random.randint(0,min(nf,14)); sx,sy=random.randint(-127,127),random.randint(-100,127); L=nf+22; e.load('/srv/bz/w/H%d.State'%w)
    for i in range(L): e.step('B' if i==nf else '',sx if nf-d<=i<nf else 0,sy if nf-d<=i<nf else 0)
    s=st()
    for k in(2,3):
        if k in s:
            j=idx(k,s[k]['p']); x=wr(s[k]['yaw']-y0[k]-rt[k]*(j-i0[k]))
            if abs(x)>.03: H.append((k,round(float(np.degrees(x)),1),nf,d,sx,sy,j))
print(w,N,{k:round(float(np.degrees(v)),2) for k,v in rt.items()},H[:9],len(H)); pickle.dump((k1,H,rt,i0,y0),open('t46_%d.p'%w,'wb')); e.close()
