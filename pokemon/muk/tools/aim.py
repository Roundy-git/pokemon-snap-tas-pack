import sys; sys.path[:0]=['/tmp/w/emu']
from oracle import *; import numpy as np, math,time,pickle
def reaim(p,y,pi):
    E=struct.unpack('>3f',p[8:20]); return setf(p,20,E[0]+20*math.cos(pi)*math.sin(y),E[1]+20*math.sin(pi),E[2]+20*math.cos(pi)*math.cos(y))
def sm(z):
    f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
    k=int(np.argmax(z['clr'])) if 1 else 0; o=sum(1000*f(c)*c/t for i,(c,t) in enumerate(zip(z['clr'],z['tot'])) if t>0 and i!=k and c>=4)
    return z['score']-0 if z['score']<3900 else min(z['clr'][k],768)/768*2000+2000+o
def opt(ps,secs=60,n=3,y0=2.888,p0=-.188,w=(.03,.02),pop=240,seed=0):
    rng=np.random.default_rng(seed); B={k:[] for k in ps}; t=time.time(); r=0
    while time.time()-t<secs:
        J=[]
        ks=sorted(ps,key=lambda k:-(B[k][0][1] if B[k] else 9e9)); ks=ks if r<2 else ks[:max(3,len(ks)//(r))]
        for k in ks:
            for _ in range(max(12,pop//len(ks))):
                if not B[k] or rng.random()<.1: q=(y0+rng.normal()*w[0],p0+rng.normal()*w[1])
                else: b=B[k][min(len(B[k])-1,int(rng.exponential(4)))]; g=10**(-2.3*rng.random()); q=(b[2]+rng.normal()*w[0]*g*.6,b[3]+rng.normal()*w[1]*g*.6)
                J.append((k,q))
        R=prun([reaim(ps[k],*q) for k,q in J],n=n)
        for (k,q),z in zip(J,R): B[k].append((z['score'],sm(z),q[0],q[1],[c for c,t in zip(z['clr'],z['tot']) if t>0],[t for t in z['tot'] if t>0]))
        for k in ps: B[k].sort(key=lambda x:-x[1]); B[k]=B[k][:60]
        r+=1
    return B,r
if __name__=='__main__':
    ps={}
    for f in sys.argv[2:]:
        for T,p in list(pickle.load(open(f,"rb")).items())[:int(os.environ.get("NP","99"))]: ps[(f,T)]=p
    B,r=opt(ps,float(sys.argv[1])); print('rounds',r)
    for k in sorted(ps,key=lambda k:-max(B[k])[0]): b=max(B[k]); print(k,b[0],"max",flush=True) if 0 else print(k,b[0],round(b[1]),[round(v,4) for v in b[2:4]],b[4:],'n',sum(x[0]>=b[0] for x in B[k]))
