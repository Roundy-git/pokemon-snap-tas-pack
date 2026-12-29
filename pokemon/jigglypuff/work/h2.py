# dancers restarted by hits: dance frame free against the place on the path
import sys; A_=list(sys.argv); sys.argv=['x','rec_b4.p','b4','0']
from j12 import *
L=pickle.load(open('/srv/jp/long.p','rb'))
SS=[dict(id=39,anim=5,spec=12,pose=26,time=(round(r[5]*2)/2+h)%160,pos=tuple(r[1:4]),yaw=r[4]) for r in L['s'] for h in (0,.5)]
def cyc(k,n):   # one round of the path on stage
    R=[r for r in L[k] if r[0]>600]; return R[:n]
C5,C6=cyc('5',233),cyc('6',228)
near=lambda C:[i for i,r in enumerate(C)]
def dn(C,i,t): r=C[i]; return dict(id=39,anim=3,spec=0,pose=24,time=float(t)/2,pos=tuple(r[1:4]),yaw=r[4])
def run(a):
    sd,secs=a; g=np.random.default_rng(sd); t0=time.time(); OUT=[]; HI={}
    while time.time()-t0<secs:
        tr=[int(g.integers(len(SS))),int(g.integers(len(C5))),int(g.integers(240)),int(g.integers(len(C6))),int(g.integers(240))]; mem={}
        def f(tr,v):
            k=tuple(tr)
            if k not in mem or abs(mem[k][0]-v[0])>.003:
                if len(mem)>60: mem.clear()
                mem[k]=(v[0],compose('cave',4,[SS[tr[0]],dn(C5,tr[1],tr[2]),dn(C6,tr[3],tr[4])],eyeT(v[0],4980)))
            s,mt=mem[k][1]; e=eyeT(v[0],4980); r=fast(s,e,at_of(e,v[1],v[2]),mt)
            if r.idx!=0 or not r.framed: return (0,0,None)
            return (.6*r.total+.4*(5200+2*val(r.clr[0],r.tot[0])+val(r.clr[1],r.tot[1])+val(r.clr[2],r.tot[2])),r.total,tuple(r.clr[:3]))
        v=np.array([g.uniform(.385,.415),0,g.uniform(-.03,.01)]); v[1]=-1.304+(v[0]-.388)*-4.5+g.normal()*.02; c=f(tr,v); b=(c,tr,v); n=2600
        for i in range(n):
            tt=40*(1-i/n)**2+.4; t2=list(tr); w=v.copy()
            if g.random()<.5:
                j=int(g.integers(5)); M=[len(SS),len(C5),240,len(C6),240][j]; t2[j]=int(g.integers(M)) if g.random()<.3*(1-i/n) else (t2[j]+int(g.integers(-4,5)))%M
            else: w=v+g.normal(size=3)*np.array([.004,.012,.012])*g.choice([.05,.2,.6,1.5])*(g.random(3)<.6); w[0]=np.clip(w[0],.375,.43)
            d=f(t2,w)
            if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/tt): tr,v,c=t2,w,d
            if d[0]>b[0][0]: b=(d,t2,w)
        OUT.append((b[0][1],round(b[0][0],1),b[0][2],b[1],[SS[b[1][0]]['time'],b[1][2]/2,b[1][4]/2],b[2].round(4).tolist()))
    return OUT
if __name__=='__main__':
    with Pool(4) as P: X=sum(P.map(run,[(int(A_[2])+i,float(A_[1])) for i in range(4)]),[])
    X.sort(key=lambda x:(-x[0],-x[1])); print(len(X)); [print(*x) for x in X[:12]]; pickle.dump(X,open('st/h2_%s.p'%A_[2],'wb'))
