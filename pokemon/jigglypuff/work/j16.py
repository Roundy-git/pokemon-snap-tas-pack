# exact photo states: free cart spot + aim, for each photo step; optional shifts of the cart only
import sys; A16=list(sys.argv); sys.argv=['x','rec_b4.p','b4','0']
from j12 import *
import math
D=pickle.load(open('st/odd.p','rb')); D={round(k[0]):v for k,v in D.items()}
def monr(o): return [dict(id=39,anim=x[0],spec=x[1],pose=x[2],time=x[3],pos=tuple(x[4:7]),yaw=x[7]) for x in o]
def run(a):
    k,sd,secs=a; g=np.random.default_rng(sd*77+k); M=monr(D[k][2]); T=D[k][0]+1; T=min(T,5009); s,mt=compose('cave',4,M,eyeT(.39,T)); B=(0,); H=[]; t0=time.time()
    def f(v):
        e=eyeT(v[0],T); r=fast(s,e,at_of(e,v[1],v[2]),mt)
        if r.idx!=0 or not r.framed: return (-1,0,None)
        return (.6*r.total+.4*(5200+2*val(r.clr[0],r.tot[0])+val(r.clr[1],r.tot[1])+val(r.clr[2],r.tot[2])),r.total,tuple(r.clr[:3]))
    while time.time()-t0<secs:
        v=np.array([g.uniform(.378,.418),0,g.uniform(-.05,.02)]); v[1]=-1.304+(v[0]-.388)*-5+g.normal()*.02; c=f(v)
        for i in range(400):
            tt=9*(1-i/400)**1.5+.3; w=v+g.normal(size=3)*np.array([.004,.012,.012])*g.choice([.05,.2,.6])*(g.random(3)<.6); w[0]=np.clip(w[0],.375,.425); d=f(w)
            if d[1]>=6580: H.append((d,w.round(5).tolist()))
            if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/tt): v,c=w,d
            if c[0]>B[0]: B=(*c,v.round(5).tolist())
    return k,len(H),B,H[:400]
if __name__=='__main__':
    with Pool(4) as P: X=P.map(run,[(k,s,float(A16[1])) for k in (51,52,53,54,55,56) for s in range(2)],chunksize=1)
    for x in X: print(*x[:3],x[3][:2])
    pickle.dump(X,open('st/j16.p','wb'))
