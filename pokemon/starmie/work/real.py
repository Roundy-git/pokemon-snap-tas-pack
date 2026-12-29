import sys; sys.path[:0]=['/srv/sim/s','/srv/star']
import numpy as np,pickle,time,os,multiprocessing as mp
from lib import *; from search import *
PT=pickle.load(open('/srv/star/path32.p','rb')); OFF6=np.array([16000,-7000,20000.])
ANI=[(a,float(x)) for a in(0,1) for x in np.arange(0,80,8.)]
def okgap(a,b,free=0):
    if free: return b>=0 and a>=0
    return a>=60 and ((a<=120 and a+b>=120) or b>=60)
def scene(eye,S,an,yaws):
    mons=[]
    for k in range(3):
        if 0<=S[k]<len(PT[k+1]):
            p=PT[k+1][S[k]]-OFF6; mons.append((k,dict(id=121,anim=an[k][0],time=an[k][1],pos=tuple(p),yaw=yaws[k])))
    mons.sort(key=lambda q:np.linalg.norm(np.array(q[1]['pos'])-eye)); return compose(5,6,[q[1] for q in mons],eye),[q[0] for q in mons]
INIT=None;T0=60
def opt(a):
    """anneal: eye index list, start S; returns best"""
    EY,i0,S0,secs,seed,free=a; g=np.random.default_rng(seed); t0=time.time()
    EYr=EY-OFF6
    def face(eye,S): return [float(np.arctan2(*(eye-(PT[k+1][min(max(S[k],0),len(PT[k+1])-1)]-OFF6))[[0,2]])) for k in range(3)]
    best=None; cur=INIT; tr=0
    while time.time()-t0<secs:
        tr+=1
        if cur is None: i=i0;S=list(S0);an=[ANI[g.integers(len(ANI))] for _ in range(3)];dy=[0.,0,0]
        else:
            i,S,an,dy=cur[1],list(cur[2]),list(cur[3]),list(cur[4]); r=g.random()
            if r<.3:
                d=np.linalg.norm(EY-EY[i],axis=1); c=np.where(d<g.choice([20,60,120]))[0]; i=int(g.choice(c))
            elif r<.7:
                q=g.integers(4); d=int(g.integers(-6,7))
                if q==3: S=[x+d for x in S]
                else: S[q]+=d
            elif r<.85: k=g.integers(3); an[k]=ANI[g.integers(len(ANI))]
            else: k=g.integers(3); dy[k]=float(g.uniform(-3.14,3.14)) if g.random()<.5 else dy[k]+float(g.normal(0,.2))
        if min(S)<25 or not okgap(S[0]-S[1],S[1]-S[2],free): 
            if cur is None: return None
            continue
        eye=EYr[i]; f=face(eye,S); (s,m),o=scene(eye,S,an,[x+y for x,y in zip(f,dy)])
        # aims: centre of nearest, shifts toward others
        C=[angles(eye,c) for c in centres(s)]; A=[C[0]]
        for w in(.25,.5):
            for j in range(1,len(C)):
                dd=((C[j][0]-C[0][0]+np.pi)%(2*np.pi)-np.pi); A.append((C[0][0]+w*dd,C[0][1]+w*(C[j][1]-C[0][1])))
        if cur is not None: A.append(cur[5])
        b=(0,0,0)
        for y,p in A:
            for u,v in((0,0),(.06,0),(-.06,0),(0,.06),(0,-.06)) if cur is None or g.random()<.3 else ((0,0),tuple(g.normal(0,.05,2)),tuple(g.normal(0,.012,2)),tuple(g.normal(0,.012,2))):
                if DOWN<p+v<UP:
                    q=fast(s,eye,at_of(eye,y+u,p+v),m); q=(q.total,y+u,p+v)
                    if q>b: b=q
        T=T0*(1-(time.time()-t0)/secs)+1
        if cur is None or b[0]>=cur[0] or g.random()<np.exp((b[0]-cur[0])/T): cur=(b[0],i,S,an,dy,(b[1],b[2]))
        if best is None or b[0]>best[0]: best=(b[0],i,list(S),list(an),list(dy),(b[1],b[2]))
    q=best; eye=EYr[q[1]]; f=face(eye,q[2]); (s,m),o=scene(eye,q[2],q[3],[x+y for x,y in zip(f,q[4])]); z=best_aim(s,m,eye,seeds=[q[5]])
    return (max(z[0],q[0]),*q[1:5],z[1:] if z[0]>=q[0] else q[5],o,tr)
