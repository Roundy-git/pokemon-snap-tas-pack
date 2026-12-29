import sys; sys.path[:0]=['/tmp/w/emu','/srv/bz/j']
from oracle import *; import numpy as np; import math,time,glob,pickle
def reaim(p,y,pi):
    E=struct.unpack('>3f',p[8:20]); return setf(p,20,E[0]+20*math.cos(pi)*math.sin(y),E[1]+20*math.sin(pi),E[2]+20*math.cos(pi)*math.cos(y))
def sm(z):
    f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
    s=[1000*f(c)*min(1,c/t) if t>0 else 0 for c,t in zip(z['clr'][:2],z['tot'][:2])]; return 2400+2*s[0]+s[1] if z['score']>3500 else z['score']
def opt(ps,secs=45,n=4,y0=-3.081,p0=-.4925,seed=0,w=(.04,.03),pop=220):
    rng=np.random.default_rng(seed); B={k:[] for k in ps}; t=time.time(); r=0
    while time.time()-t<secs:
        J=[]
        for k in ps:
            m=max(12,pop//len(ps))
            for _ in range(m):
                if r==0 or not B[k]: q=(y0+rng.normal()*w[0],p0+rng.normal()*w[1])
                else:
                    b=B[k][min(len(B[k])-1,int(rng.exponential(4)))]; g=10**(-2.3*rng.random()); q=(b[2]+rng.normal()*w[0]*g*.5,b[3]+rng.normal()*w[1]*g*.5)
                J.append((k,q))
        R=prun([reaim(ps[k],*q) for k,q in J],n=n)
        for (k,q),z in zip(J,R): B[k].append((z['score'],sm(z),q[0],q[1],z['clr'][:2],z['tot'][:2]))
        for k in ps: B[k].sort(key=lambda x:-(x[0]*.4+x[1])); B[k]=B[k][:80]
        r+=1
    return B
if __name__=='__main__':
    ps={f[9+0:-3].split('/')[-1]:open(f,'rb').read() for f in sorted(glob.glob(sys.argv[1]))}; B=opt(ps,float(sys.argv[2]),pop=int(sys.argv[3]))
    pickle.dump(B,open(sys.argv[4],'wb'))
    for k in ps: b=max(B[k]); print(k,b[0],round(b[1]),[round(v,4) for v in b[2:4]],b[4:], round(max(x[1] for x in B[k])))
