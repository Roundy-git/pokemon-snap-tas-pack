from rr import *
from herd import *
import cr
def capS(P): return cr.capture(P.e,pokes,items)
def gp(P): c=cart(P.e); return c['blk']+c['p']
def cmpS(s,q):
    """position error of each Charmander between two states"""
    return [round(math.hypot(a['x']-b['x'],a['z']-b['z'])) for a,b in zip(s[0]['c'][:s[0]['n']],q[0]['c'][:q[0]['n']])]
class L(H):
    def __init__(s,tag,state,secs=900): super().__init__('%s_%d'%(tag,__import__('os').getpid()),state,secs); s.lt=-99; s.vy={}; s.pe=None; s.on=L.look; s.look(); s.egg=False
    def look(s):
        E=np.array(cart(s.e)['eye']); T=s.T(); s.cv=(E-s.pe[0])/(T-s.pe[1]) if s.pe is not None and T>s.pe[1] else getattr(s,'cv',np.zeros(3)); s.pe=(E,T)
        from cl import view as _vw
        # is this frame a finished game step? (cart, crowd and apples all moved, and the step counter is not ahead)
        p_=gp(s); it_=items(s.e); fl=tuple(round(q['p'][1],3) for q in it_ if not(q['hdr'][2:4]=='02' or q['hdr'][3]=='2')); w_=getattr(s,'fr',[])
        if w_:
            d=p_-w_[-1][1]; ds=[b[1]-a[1] for a,b in zip(w_[-9:],w_[-8:]) if b[1]-a[1]>1e-5]; u=min(ds) if ds else d; n_=w_[-1][2]+(max(1,round(d/u)) if d>1e-5 and u>1e-5 else 0)
        else: d=0; n_=0
        w_.append((T,p_,n_,fl)); s.fr=w_=w_[-12:]; s.done=len(w_)>3 and d<=1e-5 and T>w_[-2][0] and w_[-2][1]>w_[max(0,len(w_)-5)][1]+1e-5; s.e.clean=s.done; s.frz=len(w_)>5 and w_[-1][1]==w_[-5][1]
        h=getattr(s.e,'vrh',[]); h.append(wr(_vw(s.e)[1]-s.e.rf(0x80366BC0))); s.e.vrh=h[-3:]
        for q in items(s.e):
            v=q['v'][1]; o=q['o']; w=s.vy.get(o)
            if w is not None and v>w+1: cr.BOUNCED.add(o)
            if w is None: cr.BOUNCED.discard(o)
            s.vy[o]=v
        s.vy={q:s.vy[q] for q in s.vy}
    def settle(s,n=8):
        for i in range(n):
            if s.done or s.frz: return True
            s.step()
        return False
    def aimat(s,yaw,pit,T,tol=.0015):
        """turn smoothly, then wait for step T"""
        px=py=0
        while s.T()<T:
            E,y,p=aim(s.e); dy,dp_=wr(yaw-y),pit-p
            x=max(-72,min(72,-dy*900)); v=max(-72,min(72,dp_*900)); x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
            x=0 if abs(dy)<tol else (math.copysign(7,-dy) if abs(x)<7 else x); v=0 if abs(dp_)<tol else (math.copysign(7,dp_) if abs(v)<7 else v)
            s.step('',int(round(x)),int(round(v)))
        E,y,p=aim(s.e); return wr(yaw-y),pit-p
if __name__=='__main__':
    P=L('t1','/srv/bz/w/kick.State',120); P.wait(40); s=capS(P); print('T',P.T(),'p',gp(P)); 
    y0=aim(P.e)[1]; print('aim',aim(P.e)[1:]); 
    # turning speed
    for tgt in(-1.6,-.6):
        T0=P.T()
        while abs(wr(aim(P.e)[1]-tgt))>.02 and P.T()-T0<200: P.aimat(tgt,0,P.T()+2)
        print('turn to',tgt,'took',P.T()-T0,'steps')
    P.aimat(-1.4,-.1,P.T()+60); s=capS(P); T0=P.T(); A_=aim(P.e); cv=P.cv.copy(); E=P.pe[0]; P.step('A'); c1=capS(P); print('T',T0,P.T(),'apples now',int(c1[0]['na']),'before',int(s[0]['na']))
    for n in(1,2,3,4,10,40): 
        while P.T()<T0+n: P.step()
        c=capS(P); q=s.copy(); cr.add(q,E,vel(E,A_[1],A_[2],cv)); cr.run(q,P.T()-T0); k=int(c[0]['na'])-1
        L1=[tuple(np.round(a['p'],1)) for a in c[0]['a'][:c[0]['na']]]; L2=[tuple(np.round(a['p'],1)) for a in q[0]['a'][:q[0]['na']] if a['on']]; print(P.T()-T0,'game',L1,'sim',L2,'crowd err',cmpS(c,q))
    P.e.close()
