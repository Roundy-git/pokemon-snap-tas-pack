from it1 import *; import time,os
from multiprocessing import Pool
# best throw + aim on the real eye path. args file secs tmin tmax pmax
tr,last,rec,a,log=pickle.load(open(sys.argv[1],'rb')); SEC=float(sys.argv[2]); t0,t1,PM=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
from f2 import ages; A,_,_p=ages(rec); ph=int(_p)//2; Q0=[A['HL'][0],A['HR'][0],A['LOW'][0]]; EY=np.array(struct.unpack('>3f',rec[8:20]))-[1000,0,6000]
t=np.array([x[0] for x in tr],float); P=np.array([x[1:] for x in tr]); P=P-[1000,0,6000]; k=np.argmin(abs(P[:,2]-EY[2])); Tc=t[k]
u,ix=np.unique(t,return_index=True); P=P[ix]; g=Tc-np.arange(100.); z=np.interp(g,u,P[:,2]); v0=(P[k-5 if k>5 else 0,2]-P[0,2])/(u[k-5]-u[0]); z=np.where(g<u[0],P[0,2]-v0*(u[0]-g),z)
r=RAIL[:,1:]; DZ=float(os.environ.get('DZ','0')); DT=int(os.environ.get('DT','0')); Q0=[x+DT for x in Q0]; ph=ph+DT; Tc=Tc+DT; g=g+DT; z=z+DZ; EY=EY+[0,0,DZ]
def bob(T): a=np.radians(1.498*T); return 99.93+39.87*np.sin(a)+3.4*np.cos(a)
Y=np.ascontiguousarray(np.stack([np.interp(z,r[:,2],r[:,0]),np.interp(z,r[:,2],r[:,1])+bob(g),z],1)); W=np.zeros_like(Y); W[:,2]=v0; 
def ini(): L.seteye(Y.ctypes.data_as(dp),W.ctypes.data_as(dp),100)
def ev(c,a=2):
    q=np.zeros(11); q[:3]=Q0; q[3]=np.interp(EY[2],r[:,2],np.arange(len(r))); q[4]=EY[1]-np.interp(EY[2],r[:,2],r[:,1]); q[5:7]=c[3:5]; q[7]=ph
    n,d,h,f=items(q,[[int(c[0]),c[1],c[2],0]]); q[8:]=np.maximum(d,0); v,x,w=score(a,q); return v,x,q,d,h,f,w
PT=float(os.environ.get('PT','0'))
def cp(c): c[2]=min(c[2],PM,.0146*(Tc-c[0]-PT)); return c
def f(s):
    ini(); rng=np.random.default_rng(s); T0=time.time(); P=[]
    while time.time()-T0<SEC*.4:
        c=np.array([rng.integers(t0,t1+1),rng.uniform(-.05,.2),rng.uniform(.1,PM),rng.uniform(.05,.2),rng.uniform(.38,.52)]); cp(c); n,d,h,_=items(Q0,[[c[0],c[1],c[2],0]])
        if n<2 or not(h[0] and h[2]): continue
        P.append((ev(c)[0],c)); P.sort(key=lambda x:-x[0]); P=P[:25]
    while time.time()-T0<SEC and P:
        i=int(len(P)*rng.random()**1.5); c=P[i][1].copy(); 
        for _ in range(60):
            z=c.copy(); s=10**(-2*rng.random()); 
            for j,sg in enumerate((3,.05,.05,.05,.05)):
                if rng.random()<.4: z[j]+=rng.normal()*sg*(s if j else 1)
            z[0]=np.clip(round(z[0]),t0,t1); cp(z); v=ev(z)[0]
            if v>P[i][0]: P[i]=(v,z); c=z
        P.sort(key=lambda x:-x[0])
    return P[:4]
if __name__=='__main__':
    ini(); print('ages',Q0,'ph',ph,'Tc',Tc,'v',round(v0,2),'eye err',np.round(Y[0]-EY,1),'off',round(bob(Tc)))
    with Pool(int(os.environ.get('NP','4'))) as p: R=sum(p.map(f,range(int(os.environ.get('NP','4')))),[])
    R.sort(key=lambda x:-x[0])
    pickle.dump(R,open(sys.argv[1]+".fit%g"%DZ,"wb"))
    for v,c in R[:1]: 
        x=ev(c); ro=np.mean([ev(c+[0,a,b,0,0])[1] for a in(-.015,0,.015) for b in (-.015,0,.015)]); print(round(v),x[1],'T throw',Tc-c[0],DZ,c[1:].round(3).tolist(),'dips',x[3].round().tolist(),x[4],x[5],'clr',x[6][:,3].tolist(),'avg near',round(ro))
