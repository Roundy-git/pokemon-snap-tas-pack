from it1 import *; import time; from multiprocessing import Pool
# joint search with real bob/phase from T and one simulated apple. args secs g1 g2
SEC=float(sys.argv[1]); G1,G2=map(float,sys.argv[2:4]); V=4.1; N=110; T0=float(sys.argv[4]) if len(sys.argv)>4 else 0; r=RAIL[:,1:]
def bob(T): a=np.radians(1.498*T); return 99.93+39.87*np.sin(a)+3.4*np.cos(a)
def path(z0,T,v=V):
    t=np.arange(N); z=z0-v*t; Y=np.stack([np.interp(z,r[:,2],r[:,0]),np.interp(z,r[:,2],r[:,1])+bob(T-t),z],1); W=np.zeros_like(Y); W[:,2]=v; Y=np.ascontiguousarray(Y); L.seteye(Y.ctypes.data_as(dp),W.ctypes.data_as(dp),N); return Y
def ev(c,a):  # c=[aLOW,z,T,tt,ty,tp,yaw,pitch]
    c[0]=round(c[0]); c[2]=round(np.clip(c[2]-c[0],3400,3494)+c[0])
    tf=c[3]+max(0,c[5]-.163)/.025+5; c[1]=max(c[1],-2637+.31*(c[0]-tf)+V*tf)
    T=int(c[2]); path(c[1],T); q=np.zeros(11); q[:3]=c[0]+G1+G2,c[0]+G2,c[0]; 
    q[3]=np.interp(c[1],r[:,2],np.arange(len(r))); q[4]=bob(T); q[5:7]=c[6:8]; q[7]=[2,10,18,26][int(c[8])%4]
    n,d,h,f=items(q,[[int(c[3]),c[4],c[5],0]]); q[8:]=np.maximum(d,0); v,x,w=score(a,q); return v,x,q,d,h,f,w
def f(k):
    rng=np.random.default_rng(k); t0=time.time(); B=[]
    O=pickle.load(open('gB.p','rb')); S=[(x[2],x[3]) for g in O.values() for x in g]+[(x[2],x[3]) for g in pickle.load(open('g965.p','rb')).values() for x in g]
    P=[]
    while time.time()-t0<SEC*.5:
        a,q=S[int(rng.integers(len(S)))]; Ts=[T for T in range(int(q[2])+3446,int(q[2])+3490) if abs(bob(T)-q[4])<18]
        if not Ts: continue
        T=int(rng.choice(Ts)); c=np.array([q[2]+rng.normal()*2,eye(q)[2]+-30+rng.uniform(0,80),T,0,0,0,q[5],q[6],round((q[7]-2)/8)%4]); path(c[1],T); qq=[c[0]+G1+G2,c[0]+G2,c[0]]; b=(1e9,)
        for j in range(4000):
            th=[int(rng.integers(20,100)),rng.uniform(-.3,.5),rng.uniform(-.2,1.1),0]; n,d,h,_=items(qq,[th])
            if n: 
                e=np.abs(d-q[8:]).sum()
                if e<b[0]: b=(e,th)
        if b[0]>1e8: continue
        c[3:6]=b[1][:3]; v=ev(c,a)[0]; P.append((v,a,c))
    P.sort(key=lambda x:-x[0]); P=P[:12]; n=0; t1=time.time()
    while time.time()-t0<SEC:
        fr=(time.time()-t1)/(SEC*.5+1e-9); i=int(len(P)*rng.random()**1.5); v0,a,c0=P[i]; c,cv=c0.copy(),v0
        for it in range(150):
            z=c.copy(); s=10**(-2*rng.random())
            for j,sg in enumerate((6,40,8,0,.08,.08,.05,.05,0)):
                if sg and rng.random()<.35: z[j]+=rng.normal()*sg*s
            if rng.random()<.15: z[2]+=int(rng.integers(-3,4))
            if rng.random()<.15: z[3]=np.clip(z[3]+int(rng.integers(-3,4)),18,105)
            z[0]=np.clip(z[0],300,600); z[8]=rng.integers(4) if rng.random()<.1 else z[8]; v=ev(z,a)[0]
            if v>cv or rng.random()<math.exp((v-cv)/(8*(1-fr)+.01)): c,cv=z,v
            if cv>P[i][0]: P[i]=(cv,a,c.copy())
        P.sort(key=lambda x:-x[0])
    return P[:5]
if __name__=='__main__':
    with Pool(4) as p: R=sum(p.map(f,range(4)),[])
    R.sort(key=lambda x:-x[0]); pickle.dump(R,open('j6_%g_%g_%g.p'%(G1,G2,T0),'wb'))
    for v,a,c in R[:3]: x=ev(c,a); print(round(v),x[1],'main',a,'aLOW',round(c[0],1),'z',round(c[1]),'T',int(c[2]),'T0',int(c[2]-c[0]),'off',round(bob(c[2])),'ph',int(x[2][7]),'throw',c[3:6].round(3).tolist(),'aim',c[6:8].round(3).tolist(),'dips',x[3].round().tolist(),x[4],x[5],'clr',x[6][:,3].tolist())
