import sys; P=[float(x) for x in sys.argv[1].split(',')]; dip=float(sys.argv[2]); sys.argv=['x','A','1','1',str(dip)]
from opt import *
rng=np.random.default_rng(1)
for p in P:
    r=[]
    for k in range(20,49,3):
        N=70; X=np.stack([rng.uniform(.645,.68,N),np.full(N,p),np.full(N,dip),np.full(N,k),rng.normal(0,.05,N),rng.normal(-.03,.05,N)],1); s,f,o,t=ev(X); sg=np.array([.012,0,0,0,.03,.03])
        for it in range(10):
            i=np.argsort(-f)[:12]; X=X[i];s=s[i];f=f[i]; Y=X[rng.integers(0,12 if it<5 else 5,40)]+rng.normal(0,1,(40,6))*sg; a,b,_,_=ev(Y); X=np.vstack([X,Y]);s=np.r_[s,a];f=np.r_[f,b]; sg=sg*.8
        i=np.argmax(f); r.append((k,int(s[i]),float(round(X[i][0],3))))
    print(p,dip,r,flush=True)
