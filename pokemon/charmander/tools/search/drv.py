from rr import *
from lp import *
def vdirT(E,a): return a[1],a[2]
def throw(P,a):
    """a=(T,yaw,pit). throw so that the apple appears at step T"""
    T=int(a[0]); er=P.aimat(a[1],a[2],T-1); A_=aim(P.e); n0=len(items(P.e)); P.step('A'); P.lt=P.T()
    while len(items(P.e))<=n0 and P.T()-P.lt<4: P.step()
    v=vel(P.pe[0],a[1],a[2],P.cv); print('   throw T%d (plan %d) aim err %.3f %.3f'%(P.lt,T,*er),'items',n0,len(items(P.e)),'nodes p%.4f'%gp(P),flush=True); return er
def state(P): return capS(P),P.T(),gp(P),aim(P.e)[1]
def replan(P,rest,secs=20,N=4,hot=60,seed=0,fresh=False):
    s,T,p,y=state(P); lo=P.lt+47; R=multi(s,T,p,None if fresh else [rest],secs,N,hot,seed,1.,lo,y); return R
def throwx(P,a,tag,tries=4,tol=.002):
    """repeat the approach with a corrected target until the aim matches the plan, then throw"""
    pre='/srv/bz/w/%s_pre.State'%tag; P.e.save(pre); n=len(P.inp); lt,vy,pe,cv=P.lt,dict(P.vy),P.pe,P.cv; cy=cp=0; T=int(a[0]); best=None
    for k in range(tries+1):
        if k: P.e.load(pre); P.inp=P.inp[:n]; P.vy=dict(vy); P.pe=pe; P.cv=cv
        if k==tries: cy,cp=best[1:]
        ey,ep=P.aimat(a[1]+cy,a[2]+cp,T-1); ey-=cy; ep-=cp; z=math.hypot(ey,ep)
        if best is None or z<best[0]: best=(z,cy,cp)
        if z<tol or k==tries: break
        cy+=ey*.9; cp+=ep*.9
    n0=len(items(P.e)); P.step('A'); P.lt=P.T()
    while len(items(P.e))<=n0 and P.T()-P.lt<4: P.step()
    it=min(items(P.e),key=lambda q:math.dist(q['p'],P.pe[0])); print('   throw T%d (plan %d) aim err %.4f %.4f tries %d'%(P.lt,T,ey,ep,k),'p%.4f'%gp(P),flush=True); return ey,ep
