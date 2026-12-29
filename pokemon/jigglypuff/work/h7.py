# reachable combinations: exact path places from real photos, singer by block entry, dancers' poses by one hit each
import sys; A_=list(sys.argv); sys.argv=['x','rec_b4.p','b4','0']
from j12 import *
MODE=A_[3] if len(A_)>3 else 'both'
D3=sorted(pickle.load(open('st/odd3.p','rb')).values(),key=lambda v:v[2][1][3]); TK=[int(4979+2*(v[2][1][3]-10)) for v in D3]
SG={}
for f in ('odd','odd2','odd3'):
    for v in pickle.load(open('st/%s.p'%f,'rb')).values(): SG[int(round(v[2][0][3]))]=v[2][0]
KS=sorted(SG)
def mk(x,t=None,**k): return dict(id=39,anim=x[0],spec=x[1],pose=x[2],time=float(x[3] if t is None else t),pos=tuple(x[4:7]),yaw=x[7])
def mons3(tr): 
    k,s,j6,t5,t6=tr; k6=min(max(k+j6,0),len(D3)-1); 
    return [mk(SG[KS[s]]),mk(D3[k][2][1],None if MODE=='d6' else t5/2),mk(D3[k6][2][2],None if MODE=='d5' else t6/2)]
def run(a):
    sd,secs=a; TOP=[x for x in sum([pickle.load(open('st/h5_%s.p'%q,'rb')) for q in ('both','d5','d6')],[]) if x[1]>6573 and x[2] and 1]; TOP=[x for x in TOP if x in pickle.load(open('st/h5_both.p','rb'))]; g=np.random.default_rng(sd); t0=time.time(); OUT=[]
    while time.time()-t0<secs:
        x=TOP[0] if g.random()<.5 else TOP[g.integers(len(TOP))]; tr=list(x[5]); mem={}
        def f(tr,v):
            k=tuple(tr)
            if k not in mem or abs(mem[k][0]-v[0])>.003:
                if len(mem)>60: mem.clear()
                mem[k]=(v[0],compose('cave',4,mons3(tr),eyeT(v[0],TK[tr[0]])))
            s,mt=mem[k][1]; e=eyeT(v[0],TK[tr[0]]); r=fast(s,e,at_of(e,v[1],v[2]),mt)
            if r.idx!=0 or not r.framed: return (0,0,None)
            return (.6*r.total+.4*(5200+2*val(r.clr[0],r.tot[0])+val(r.clr[1],r.tot[1])+val(r.clr[2],r.tot[2])),r.total,tuple(r.clr[:3]))
        v=np.array(x[4]); c=f(tr,v); b=(c,tr,v); n=2000
        for i in range(n):
            tt=10*(1-i/n)**2+.4; t2=list(tr); w=v.copy()
            if g.random()<.45:
                j=int(g.integers(5)); d_=int(g.choice([-2,-1,1,2]))
                if j==0: t2[0]=min(max(t2[0]+d_,0),len(D3)-1)
                elif j==1: t2[1]=min(max(t2[1]+d_,0),len(KS)-1)
                elif j==2: t2[2]=min(max(t2[2]+d_,-3),3)
                else: t2[j]=int(g.integers(240)) if g.random()<.03 else (t2[j]+d_)%240
            else: w=v+g.normal(size=3)*np.array([.004,.012,.012])*g.choice([.05,.2,.6,1.5])*(g.random(3)<.6); w[0]=np.clip(w[0],.375,.43)
            d=f(t2,w)
            if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/tt): tr,v,c=t2,w,d
            if d[0]>b[0][0]: b=(d,t2,w)
        k,s,j6,t5,t6=b[1]; OUT.append((b[0][1],round(b[0][0],1),b[0][2],dict(T=TK[k],sing=KS[s],j6=j6,t5=t5/2,t6=t6/2),b[2].round(4).tolist(),b[1]))
    return OUT
if __name__=='__main__':
    with Pool(4) as P: X=sum(P.map(run,[(int(A_[2])+i,float(A_[1])) for i in range(4)]),[])
    X.sort(key=lambda x:(-x[0],-x[1])); print(MODE,len(X)); [print(*x[:5]) for x in X[:16]]; pickle.dump(X,open('st/h7.p','wb'))
