# same as j8 but dancers taken from a shifted step: which hit shifts open a 6580 pocket
import sys; TT=sys.argv; sys.argv=['x','rec_b4.p','b4','0']
from j8 import *; import j8
def rn(a):
    T,d5,d6,sd,secs=a; r=[x for x in R[T][-1] if x[2]=='8f850']
    D=lambda k:[x for x in R[T+k][-1] if x[2]!='8f850']
    # dancer5 = lower z spot
    o5=min(D(d5),key=lambda m:m[4][2]); o6=max(D(d6),key=lambda m:m[4][2])
    Q=mons(r+[o5,o6]); g=np.random.default_rng(sd+T*7+d5*31+d6*101); t0=time.time(); B=(0,); n=0; h=None
    s,mt=compose('cave',4,Q,eyeT(.4,T))
    def f(v):
        e=eyeT(v[0],T); r=fast(s,e,at_of(e,v[1],v[2]),mt)
        if r.idx!=0 or not r.framed: return (-1,0,None)
        return (.6*r.total+.4*(5200+2*val(r.clr[0],r.tot[0])+val(r.clr[1],r.tot[1])+val(r.clr[2],r.tot[2])),r.total,tuple(r.clr[:3]))
    while time.time()-t0<secs:
        k=g.integers(3)
        v=np.array([[.388,-1.316,-.009],[.394,-1.308,-.007],[.3995,-1.33,-.018]][k])+g.normal(size=3)*np.array([.003,.008,.008]); c=f(v)
        for i in range(400):
            tt=8*(1-i/400)**1.5+.3; w=v+g.normal(size=3)*np.array([.004,.012,.012])*g.choice([.05,.2,.6])*(g.random(3)<.6); w[0]=np.clip(w[0],.38,.425); d=f(w)
            if d[1]>=6580: n+=1; h=(d[2],w.round(5).tolist())
            if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/tt): v,c=w,d
            if c[0]>B[0]: B=(*c,v.round(5).tolist())
    return n,B[0],T,d5,d6,B,h
if __name__=='__main__':
    secs=float(TT[1]); T=[int(x) for x in TT[2].split(',')]; s5=eval(TT[3]); s6=eval(TT[4])
    J=[(t,a,b,0,secs) for t in T for a in s5 for b in s6 if t+a in R and t+b in R]
    with Pool(4) as p: X=p.map(rn,J,chunksize=1)
    X.sort(key=lambda x:(-x[0],-x[1]))
    for x in X[:14]: print(x)
