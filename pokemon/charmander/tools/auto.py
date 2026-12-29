from nav2 import *
from tab import table
YW=np.arange(-math.pi,math.pi,.03); PW=np.arange(-.68,.6,.025)
class Au(H):
    def __init__(s,tag,state,secs=300,G=(-7640,800)):
        super().__init__(tag,state,secs); s.D=field(*G); s.G=G; s.pe=None; s.on=Au.look; s.look()
    def look(s):
        E=np.array(cart(s.e)['eye']); T=s.T()
        if s.pe is not None and T>s.pe[1]: s.cv=(E-s.pe[0])/(T-s.pe[1])
        elif s.pe is None: s.cv=np.zeros(3)
        s.pe=(E,T); s.eggon=any(q['id']==600 and q['y']>0 for q in pokes(s.e,(600,)))
        s.egg=s.eggon
    def dist(s,x,z): return fv(s.D,x,z) if okp(x,z) else (2000+.5*math.hypot(x-s.G[0],z-s.G[1]))
    def pred(s,q,t):
        it=items(s.e)
        if hex(q['anim'])[-5:]=='76030' and it:
            a=min(it,key=lambda i:math.hypot(i['p'][0]-q['x'],i['p'][2]-q['z']))['p']; d=math.hypot(a[0]-q['x'],a[2]-q['z'])
            if d<650: m=min(max(0,d-45),2.64*t)/max(d,1); return q['x']+m*(a[0]-q['x']),q['z']+m*(a[2]-q['z'])
        return q['x'],q['z']
    def choose(s,val=None,lead=20):
        E,cv=s.pe[0]+s.cv*lead,s.cv; S=EG if s.egg else []
        T=table(list(E),tuple(cv),S,YW,PW,tmax=130); T=T[T[:,6]>0]; C=[(q['beh'],)+s.pred(q,80) for q in s.ch()]
        ds=np.array([s.dist(a[3],a[5]) for a in T]); g=np.zeros(len(T))
        for b,x,z in C:
            d=s.dist(x,z); r=np.hypot(T[:,3]-x,T[:,5]-z); w=(r<560)&np.array([rr<560 and los((x,z),(a[3],a[5])) for rr,a in zip(r,T)])
            g+=np.where(w,np.maximum(d-ds,-60 if d<200 else -400),0)
        if val is not None: g+=val(T,C)
        y0=aim(s.e)[1]; g-=np.abs((T[:,0]-y0+math.pi)%(2*math.pi)-math.pi)*40+T[:,2]*.5
        k=int(np.argmax(g)); return g[k],T[k],C
    def go(s,a,wait=True):
        """turn to aim a (table row), re-solving for the target with the current eye"""
        tx,tz=a[3],a[5]
        for _ in range(3):
            S=EG if s.egg else []
            so=solve(list(s.pe[0]+s.cv*8),tx,tz,tuple(s.cv),S)
            if not so: return None
            so=[q for q in so if q[0]<40] or so[:1]; so.sort(key=lambda q:abs(wr(q[1]-aim(s.e)[1]))*60+q[3]); s.turn(so[0][1],so[0][2],tol=.006,mx=60)
        while s.T()-getattr(s,'lt',-99)<47: s.step()
        A_=aim(s.e); s.lt=s.T(); r,o,h,f=fly(list(s.pe[0]),vel(s.pe[0],A_[1],A_[2],s.cv),0,EG if s.egg else []); s.step('A'); 
        print('  T%d p%.3f apple -> (%d,%d) wanted (%d,%d) in %d'%(s.T(),gpp(s),o[0],o[2],tx,tz,r),flush=True); return o,s.T()+r
def gpp(s): c=cart(s.e); return c['blk']+c['p']
