import sys,ctypes as C,time,pickle; sys.path[:0]=['/srv/sim/s','/srv/sim']; ARG=sys.argv[1:]; sys.argv=['x']
import an,numpy as np
from an import *
L=C.CDLL('/srv/sim/dm.so')
class DD(C.Structure): _fields_=[(k,C.c_float) for k in 'x y z yaw at ex'.split()]+[(k,C.c_int) for k in 'an st tg turn rt'.split()]
assert C.sizeof(DD)==L.dsize()
INIT=[(-1177,589,1.9),(-884,1004,2.4),(-285,1171,3.4)]
EY=E[::4]; EYE=np.c_[EY[:,0],EY[:,2]]; EB=EY[:,1]
def sim(ap,init=INIT,T=1500):
    v=(DD*3)(); 
    for d,(x,z,y) in zip(v,init): d.x,d.y,d.z,d.yaw,d.tg=x,1000.,z,y,-1
    a=np.array([(int(t),x,z,337.) for t,x,z in ap],np.float32); lg=np.zeros((T,21),np.float32); h=C.c_int(); L.run(co.c,len(a),a.ctypes.data_as(C.c_void_p),v,0,T,lg.ctypes.data_as(C.c_void_p),C.byref(h)); return lg.reshape(T,3,7),h.value
_r=np.load('/srv/sim/reach.npz'); RP,RM=_r['ps'],_r['m']; RU=RM.any(0)
def cell(x,z): return int(round((z-150)/10)),int(round((x+1300)/10))
def rch(x,z): j,i=cell(x,z); return 0<=j<130 and 0<=i<130 and bool(RU[j,i])
def feas(ap,j=None,p=None):
    k=0
    for t,x,z in ap:
        a,b=cell(x,z)
        if not(0<=a<130 and 0<=b<130): return False
        while k<len(RP) and not RM[k,a,b]: k+=1
        if k==len(RP): return False
    return j is None or j-(ap[-1][0]-37)>=(p-RP[k])/.0023+45
def proxy(lg):
    """best step: all eating near the tall frame, side by side from some cart place. returns cost,step,eye"""
    ok=np.all(lg[:,:,5]==4,1); at=lg[:,:,3]; d=np.abs((at-63+42.5)%85-42.5); c=np.where(ok,np.maximum(d-.8,0).sum(1)*3,200+np.where(lg[:,:,5]==4,0,40).sum(1))
    J=np.argsort(c,kind='stable')[:400]; J=J[c[J]<=c[J[0]]+3][:12]; best=(1e9,)
    for j in J:
        P=lg[j,:,:2]; q=P[None]-EYE[:,None]; r=np.hypot(q[...,0],q[...,1]); a=np.arctan2(q[...,0],q[...,1]); m=np.arctan2(np.sin(a).mean(1),np.cos(a).mean(1)); a=np.sort((a-m[:,None]+np.pi)%(2*np.pi)-np.pi,1)
        g=np.minimum(a[:,1]-a[:,0],a[:,2]-a[:,1])*r.mean(1); sp=a[:,2]-a[:,0]
        mr=r.mean(1); w=np.maximum(116-g,0)*.8+np.maximum(sp-.52,0)*200+np.maximum(430-mr,0)*.15+np.maximum(mr-505,0)*.2
        k=int(w.argmin()); v=c[j]+w[k]
        if v<best[0]: best=(float(v),int(j),k,float(c[j]))
    return best
def photo(lg,j,k,n=3,spread=6):
    """real score with best aim from cart places around k; returns (score,p index,bob,yaw,pitch)"""
    M=[dict(id=132,anim=7,time=round(float(np.clip(round(float(q[3])*5)/5,56,67)),1),pose=14,pos=(float(q[0]),1000.,float(q[1])),yaw=float(q[2])) for q in lg[j]]; o=(0,)
    for i in range(max(0,4*k-spread*4),min(len(E),4*k+spread*4+1),n*2):
        for b in(0,25,50,75):
            eye=(float(E[i][0]),float(E[i][1]+b-1),float(E[i][2])); sc,m=compose('cave',1,M,eye); r=best_aim(sc,m,eye,floor=o[0],top=1)
            if r[0]>o[0]: o=(r[0],i,b,r[1],r[2])
    return o
def search(seed,secs,nmin=3,nmax=5,span=600):
    r=np.random.default_rng(seed); t0=time.time(); out=[]
    def rp():
        while 1:
            x,z=r.uniform(-1300,-150),r.uniform(150,1300)
            if rch(x,z): return x,z
    def cost(ap):
        ap=sorted(ap)
        if any(b[0]-a[0]<46 for a,b in zip(ap,ap[1:])) or not feas(ap): return (1e6,)
        lg,h=sim(ap,T=int(ap[-1][0])+460); c=proxy(lg); return (c[0]+30*h,)+c[1:]
    while time.time()-t0<secs:
        n=int(r.integers(nmin,nmax+1)); ap=None
        while ap is None or not feas(ap): ap=[(t,*rp()) for t in np.sort(r.uniform(0,span,n))]
        c=cost(ap); b=(c,ap); N=5000
        for it in range(N):
            f=(1-it/N)**2; q=[tuple(x) for x in ap]; k=r.integers(len(q)); u=r.random(); t,x,z=q[k]
            if u<.4: s=80*f+4; q[k]=(t,x+r.normal()*s,z+r.normal()*s)
            elif u<.8: q[k]=(max(0,t+r.normal()*(60*f+3)),x,z)
            elif u<.9: q[k]=(t,*rp())
            elif u<.95 and len(q)<nmax: q.append((r.uniform(0,span),*rp()))
            elif len(q)>nmin: q.pop(k)
            d=cost(q)
            if d[0]<c[0] or r.random()<np.exp((c[0]-d[0])/(12*f+.3)):
                ap,c=q,d
                if c[0]<b[0][0]: b=(c,ap)
        if b[0][0]>1e5: continue
        out.append(b); out.sort(key=lambda q:q[0][0])
        print(seed,round(time.time()-t0),round(b[0][0],1),b[0][3],len(b[1]),flush=True); pickle.dump(out,open(f'lu_{seed}.p','wb'))
if __name__=='__main__': search(int(ARG[0]),float(ARG[1]))
