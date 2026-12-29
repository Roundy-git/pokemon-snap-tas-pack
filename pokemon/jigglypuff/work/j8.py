# exact states from the ride (rec file) -> best cart spot and aim for each photo step
import sys; sys.path[:0]=['/srv/dt','/srv/jp']
from jg import *; from lib import *; from search import *; from ph import fast; from multiprocessing import Pool
R=pickle.load(open('/srv/dt/st/'+sys.argv[1],'rb')); z=pickle_load(sys.argv[2])[1]; dT=int(sys.argv[3])
# bob by tick, road by m
q=cpy(z); VT={}
while q.t+dT<5010: co.step(q,0,0,0); VT[q.t+dT]=q.vib
q=cpy(z); RO=[]
while not(q.blk==4 and q.m>.46): co.step(q,0x10,0,0); RO.append((q.blk,q.m,*q.pos[:])) if q.blk==4 else 0
RO=np.array([r[1:] for r in RO])
def eyeT(m,T): return np.array([np.interp(m,RO[:,0],RO[:,1]),np.interp(m,RO[:,0],RO[:,2])+100+VT[T],np.interp(m,RO[:,0],RO[:,3])])
A={'8f850':(5,12,26,160),'89bc0':(3,0,24,120)}
def mons(M):
    M=sorted(M,key=lambda m:m[2]!='8f850'); o=[]
    for m in M: a=A[m[2]]; p=m[4]; off=(1000,0,6000) if p[2]>3000 else (0,0,0); o.append(dict(id=39,anim=a[0],time=round(m[3]*2)/2%a[3],pos=(p[0]-off[0],p[1],p[2]-off[2]),yaw=m[5],spec=a[1],pose=a[2]))
    return o
def val(px,tot): px=min(px,768); return 0 if px<4 or tot<=0 else min(1,px/tot)*(200+800*(px-4)/764)
def run(a):
    T,sd,secs=a; g=np.random.default_rng(sd+T); Q=mons(R[T][-1]); t0=time.time(); B=(0,); n9=0
    s,mt=compose('cave',4,Q,eyeT(.4,T)); 
    def f(v):
        e=eyeT(v[0],T); r=fast(s,e,at_of(e,v[1],v[2]),mt)
        if r.idx!=0 or not r.framed: return (-1,0,None)
        return (.6*r.total+.4*(5200+2*val(r.clr[0],r.tot[0])+val(r.clr[1],r.tot[1])+val(r.clr[2],r.tot[2])),r.total,tuple(r.clr[:3]))
    H={}
    while time.time()-t0<secs:
        v=np.array([g.uniform(.384,.42),0,g.uniform(-.05,.03)]); v[1]=-1.37+(.4-v[0])*2.5+g.normal()*.02; c=f(v)
        for i in range(500):
            tt=12*(1-i/500)**1.5+.3; w=v+g.normal(size=3)*np.array([.004,.012,.012])*g.choice([.1,.4,1])*(g.random(3)<.6); w[0]=np.clip(w[0],.38,.425); d=f(w)
            if d[1]>=6580: H[tuple(np.round(w,4))]=d
            if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/tt): v,c=w,d
            if c[0]>B[0]: B=(*c,v.round(5).tolist())
    return T,B,H
if __name__=='__main__':
    Ts=[int(x) for x in sys.argv[4].split(',')]; secs=float(sys.argv[5])
    with Pool(4) as p: X=p.map(run,[(T,sd,secs) for T in Ts for sd in range(int(sys.argv[6]))],chunksize=1)
    D={}
    for T,B,H in X: D.setdefault(T,[[],{}]); D[T][0].append(B); D[T][1].update(H)
    for T in D: b=max(D[T][0],key=lambda b:b[0]); print(T,b,'bob',round(VT[T],1),'6580 aims',len(D[T][1]),list(D[T][1].items())[:3])
    pickle.dump(D,open('/srv/dt/st/j8_%s'%sys.argv[1],'wb'))
