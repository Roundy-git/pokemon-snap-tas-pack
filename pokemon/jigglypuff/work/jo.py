# joint free search: python3 jo.py kinds5 kinds6 secs ; kinds: 3 dance,4 hit
import sys; from mod import *; from lib import *; from search import *; import tb,time
from multiprocessing import Pool
M,EX,EZ,Y0,Y1=pickle.load(open('/srv/jp/eyes.p','rb'))
N={5:160,3:120,4:100,1:180,2:120}; PO={5:26,3:24,4:25,1:0,2:0}
def eye(m,f): return np.array([np.interp(m,M,c) for c in(EX,Y0,EZ)])+np.array([0,f*np.interp(m,M,Y1-Y0),0])
def val(px,tot): px=min(px,768); return 0 if px<4 or tot<=0 else min(1,px/tot)*(200+800*(px-4)/764)
def ev(v,k5,k6):
    e=eye(v[6],v[7]); mm=[]
    for i,(k,an) in enumerate((('s',5),('5',k5),('6',k6))):
        p,y=tb.P(k,v[2*i+1]); mm.append(dict(id=39,anim=an,time=float(round(v[2*i])%N[an]) if True else 0,pos=p,yaw=y,spec=12 if i==0 else 0,pose=PO[an]))
    s,m=compose('cave',4,mm,e); q=fast(s,e,at_of(e,v[8],v[9]),m)
    if q.idx!=0 or q.framed==0 : return -1,q.total,None
    return 2*val(q.clr[0],q.tot[0])+val(q.clr[1],q.tot[1])+val(q.clr[2],q.tot[2])+5200,q.total,(list(q.clr)[:3],list(q.tot)[:3])
V0=np.array([49.5,120,10,50,5,50,.4019,0,-1.3524,.00094])
def run(a):
    seed,k5,k6,secs=a; g=np.random.default_rng(seed); v=V0.copy()
    v[0]=g.choice([49,24,18,50]); v[1]=g.choice([0,146,120]); v[2]=g.integers(0,N[k5]); v[4]=g.integers(0,N[k6]); v[3]=g.uniform(38,62); v[5]=g.uniform(38,62)
    c=ev(v,k5,k6); b=(c,v); t=time.time(); T0=25
    sg=np.array([3,8,3,6,3,6,.01,.15,.02,.015])
    while time.time()-t<secs:
        T=T0*(1-(time.time()-t)/secs)+.5; w=v.copy(); k=g.random(10)<.25; k[g.integers(10)]=True
        w+=k*g.normal(size=10)*sg*g.choice([.2,1,2]); 
        if g.random()<.05: i=g.choice([0,2,4]); w[i]=g.integers(0,N[[5,k5,k6][i//2]])
        w[6]=np.clip(w[6],.36,.48); w[7]=np.clip(w[7],0,1); w[0]%=160; w[2]%=N[k5]; w[4]%=N[k6]
        d=ev(w,k5,k6)
        if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/T): v,c=w,d
        if d[0]>b[0][0]: b=(d,w)
    return b
if __name__=='__main__':
    k5,k6,secs=map(int,sys.argv[1:4])
    with Pool(4) as p: R=p.map(run,[(i,k5,k6,secs) for i in range(4)],chunksize=1)
    R.sort(key=lambda r:-r[0][0])
    for r in R[:5]: print(round(r[0][0]),r[0][1:],r[1].round(3).tolist())
    pickle.dump(R,open('/srv/jp/jo_%d%d.p'%(k5,k6),'wb'))
