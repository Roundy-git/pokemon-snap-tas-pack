# throw one apple on a cart snap with real inputs only. thr(e,T,r): T landing point, r spot
from snaplib import *
sys.path.insert(0,'/srv/bz'); from biz import Biz
def hd(m,j=1):
    a,b=lpos(j,m),lpos(j,m+.01); return math.atan2(b[0]-a[0],b[2]-a[2])
def S1(e,s,lo=(-1,-3000)):
    q=[(p['P'][0]+s['W'][0],p['P'][2]+s['W'][2],p['Y'],p['ud'][32]) for p in pokes(e,(79,80))]; q=[r for r in q if r[1]<-3000]; return q[0] if q else None
class Th:
    def __init__(t,tag,src,log,secs): t.e=Biz(tag,secs=secs); t.e.step(); t.load(src,log)
    def load(t,src,log): t.e.load('/srv/bz/w/%s.State'%src); t.e.c={}; t.e.log=list(log)
    def coarse(t,T,r,nf=34,verb=0):
        e=t.e; x=y=0.; k=0
        while 1:
            s=st(e); left=(r['m']-s['p'])/.000622
            if left<nf: return s
            cp=s['lat']; E,Q,PV=snap(r,cp); sol=aim(E,PV,T)
            if not sol: T=(T[0]+6,T[1]+4); e.step('',0,0); k+=1; continue
            p,yw,_=min(sol,key=lambda q:abs(q[0]))[:3]; yn=yw-(hd(r['m'])-hd(s['p'])); cy,cpit=cur(e,s['E']); ey,ep=wrap(yn-cy),p-cpit
            wx=max(-70,min(70,-ey*220)); wx=math.copysign(max(7,abs(wx)),wx); rx=getS(e).rx
            if abs(ey)<.12 and abs(rx)<=50: wx=math.copysign(17,rx)*(1 if abs(rx)>30 else 1)
            elif abs(ey)<.12: wx=max(-15,min(15,wx))
            wy=max(-70,min(70,ep*170)); wy=0 if abs(ep)<.006 else math.copysign(max(7,abs(wy)),wy)
            x+=max(-14,min(14,wx-x)); y+=max(-14,min(14,wy-y)); e.step('',int(x) if abs(x)>=6 else 0,int(y) if abs(y)>=6 and wy else 0)
            t.want=(p,yw); k+=1
            if verb and k%8==0: print('  c',s['T'],round(s['p'],4),'ey',round(ey,3),'ep',round(ep,3),'rx',rx,'left',round(left))
    def fine(t,T,r,adj=(0,0),ytol=.006):
        """pick a small-stick script that lands the cart exactly on the spot with the right view"""
        e=t.e; s=st(e); q=getS(e); E,Q,PV=snap(r,s['lat']); sol=aim(E,PV,T); p,yw,_=min(sol,key=lambda a:abs(a[0])); yn=yw-(hd(r['m'])-hd(s['p'])); cy,cpit=cur(e,s['E'])
        gt=q.yaw+KRX*q.rx-wrap(yn-cy)+adj[0]; R=[]
        for sd in range(6):
            R+=search2(q,r['j'],r['lv'],r['m'],gt,ytol,iters=300000,seed=sd+1)
            if len(R)>5: break
        R=sorted(R,key=lambda a:abs(a[0]-gt)); return gt,q,s,R,(p,yw,cpit)
    def shoot(t,xs,watch=170):
        e=t.e; n0=[o for o,_ in items(e)]
        for x in xs[:-1]: e.step('',x,0)
        g=getS(e); e.step('A',xs[-1],0); s=st(e); pv=[e.rf(0x80382ca0+4*i) for i in range(3)]; a=cur(e,s['E']); e.step('A'); v=None; last=None; it=None
        E=[s['E'][i]+s['W'][i] for i in range(3)]; t.after=len(e.log); hit=None
        for i in range(watch):
            e.step(); s=st(e); I=[(o,p) for o,p in items(e) if o not in n0]
            if I and it is None: it=I[0][0]
            d=dict(items(e))
            if it in d:
                u=e.w(it+0x58); f=e.rd(u,4); P=[d[it][k]+s['W'][k] for k in range(3)]
                if v is None: v=[e.rf(u+8+4*k) for k in range(3)]
                if f[3]&2 and hit is None: hit=(round(P[0]),round(P[2]),i)
                if last and math.dist(P,last)<.02 and hit: return dict(rest=P,hit=hit,n=i,v=v,pv=pv,aim=a,m=g.m,E=E)
                last=P
        return dict(rest=last,hit=hit,n=i,v=v,pv=pv,aim=a,m=g.m,E=E)
