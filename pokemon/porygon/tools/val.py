import sys,json
from h1 import *
def one(a):
    nm,d,sd,sec=a; rnd=random.Random(sd); L.setwho(1); L.setsep(0); t0=time.time(); B2=(-1e9,)
    P={k:v for k,v in zip('123',d['q'])}; ph={k:P[k]/122 if False else P[k][3] for k in P}
    m0=d['m']
    while time.time()-t0<sec:
        def mk(z): 
            dt=z[4]/122.
            r=[z[0],z[1],z[2],z[3]]
            for k in '123': x=P[k]; r+=[x[0],x[1],x[2],min(.99,max(0,x[3]+dt))]
            return r
        def ff(z): return sc(mk(z))
        lo=[m0+.008,d['c']-.05,.0,.05,-1]; hi=[m0+.03,1,.35,.35,5]; sg=[.005,.05,.05,.05,1.5]
        B=-1e9
        for k in range(80):
            z=[rnd.uniform(a,b) for a,b in zip(lo,hi)]; s=ff(z)
            if s>B: B,V=s,z
        C,W=B,V
        for k in range(700):
            t=10**(-1.5*rnd.random()); z=[min(b,max(a,w+(g*t*rnd.gauss(0,1) if rnd.random()<.6 else 0))) for w,g,a,b in zip(W,sg,lo,hi)]; s=ff(z)
            if s>C or rnd.random()<math.exp((s-C)/(30*(1-k/700)+.1)):
                C,W=s,z
                if s>B: B,V=s,z
        r=score(mk(V))
        if r[1]>B2[0]: B2=(r[1],[round(x,3) for x in V],[o[2:4] for o in r[2]])
    return nm,B2,[[round(x,2) for x in v] for v in d['q']],round(m0,4)
if __name__=='__main__':
    J=[]
    for f in sys.argv[2:]:
        for l in open(f):
            if l.startswith('VAL '): d=json.loads(l[4:]); J.append((d['nm'],d,1,float(sys.argv[1])))
    with Pool(4) as p:
        for r in p.imap(one,J,chunksize=1): print(*r,flush=True)
