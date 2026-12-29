from rng import *
from gw import GW
import pickle,os,sys,time,math
IDLE,WALK=0x801580f0,0x801572a0
def adv(s,n):
    for _ in range(n): s=(s*0x343FD+0x269EC3)&0xffffffff
    return s
def rr(s,n): s=adv(s,1); return s,((s>>16)*n)>>16
def outcome(s):
    s,v=rr(s,200)
    if v<100: return -1,s
    s,v=rr(s,300); return v%3,s
class Ctl:
    """walkers: {beh: GW}; stall: C gap or None. self.st[beh]=[kind,loop,Tstart,x,z,yaw,prev at]"""
    def __init__(c,tag,state,walkers,stall=None):
        c.e=Biz(tag); c.e.step(); c.e.load(state); c.w=walkers; c.tag=tag; c.inp=[]; c.stall=stall; c.sn=0; c.st={}; c.ev=[]; c.pv={}; c.look()
    def T(c): return c.e.w(0x80040CF4)
    def look(c):
        T=c.T(); c.P={q['beh']:q for q in pokes(c.e)}
        for b,q in c.P.items():
            s=c.st.get(b); kind={IDLE:0,WALK:1}.get(q['anim'],2)
            if q['fl']: continue
            if s is None: c.st[b]=[kind,1,T-round(q['at']*2)+1,q['x'],q['z'],q['yaw'],q['at']]; continue
            if kind!=s[0] or q['at']<s[6]-1:
                if kind==1 and s[0]==1 and s[1]==1: s[1]=2
                else: o=c.pv.get(b,q); c.st[b]=[kind,1,T-round(q['at']*2)+1,o['x'],o['z'],o['yaw'],0]; c.ev.append((T,b,kind)); s=c.st[b]
            s[6]=q['at']
        c.pv=c.P
    def next(c,b):
        s=c.st[b]; return s[2]+(72 if s[0]==0 else 144) if s[0]<2 else None
    def step(c,b='',x=0,y=0,raw=False):
        if c.stall and not raw:
            r=c.sn%c.stall
            if r<2: b=(b+' '+('C_Left' if (c.sn//c.stall)%2==0 else 'C_Right')).strip()
            c.sn+=1
        c.e.step(b,x,y); c.inp.append((b,x,y)); c.look()
    def save(c,n): p='/srv/bz/w/%s_%s.State'%(c.tag,n); c.e.save(p); return pickle.dumps((p,c.inp,c.sn,c.st,c.ev,c.stall))
    def load(c,s): p,c.inp,c.sn,c.st,c.ev,c.stall=pickle.loads(s); c.e.load(p); c.look()
    def p(c): return c.e.w(c.e.w(0x80366BAC))+c.e.rf(0x80366BA4)
    def pose(c,b): q=c.P[b]; return (q['x'],q['z'],q['yaw'])
    def val(c,b):
        """expected steps left for walker b, from its current state (assumes good luck later)"""
        g=c.w[b]; s=c.st[b]; T=c.T(); q=c.pose(b); 
        if s[0]==0: return s[2]+72-T+g.val(q)
        if s[0]==2: return 200+g.val(q)
        n=s[2]+144-T; x0,z0,y0=s[3:6]; best=None
        for ch in range(3):
            k,v=g.walk((x0,z0,y0),ch,max(1,T-s[2])); d=math.hypot(v[0]-q[0],v[1]-q[1])
            if best is None or d<best[0]: best=(d,ch)
        if T-s[2]<3: return 9999
        k,v=g.walk((x0,z0,y0),best[1],144); return s[2]-T+k+(72 if k<144 else 0)+g.val(tuple(v))
def drive(c,Tend,lam=8,stop=None,maxn=9,verbose=1):
    """walk on to Tend, choosing R taps before each decision"""
    while c.T()<Tend:
        N={b:c.next(b) for b in c.w if b in c.st and c.next(b)}; T=c.T()
        t0=min(N.values()) if N else Tend
        if t0<T-3:
            for b in list(N):
                if N[b]<T-3: c.st.pop(b,None)
            c.step(); c.step(); continue
        if t0-T>9 or not N:
            for _ in range(min(t0-T-8,Tend-T,20) if N else 5): c.step()
            if stop and stop(c): return
            continue
        # window of decisions close together
        G=sorted((t,b) for b,t in N.items() if t<=t0+7); te=max(G)[0]+4
        # predict
        s0=c.e.w(SEED); cand=[]
        for n in range(maxn+1):
            s=adv(s0,4*n); v=lam*n
            for t,b in G:
                o,s=outcome(s); v+=c.w[b].q(c.pose(b),o)-c.w[b].val(c.pose(b))
            cand.append((v,n))
        cand.sort(); S=c.save('d'); best=None; tried=0
        for v,n in cand[:5]:
            if best and v>=best[0]-3: break
            if tried: c.load(S)
            tried+=1; h=T
            for i in range(60):
                if c.T()>=te: break
                c.step('R' if i<n else '')
            r=lam*n+sum(c.val(b) for t,b in G)
            pr=v+sum(c.w[b].val(c.pose(b)) for t,b in G)
            if best is None or r<best[0]: best=(r,n,c.save('b'))
            if verbose>1: print('   n',n,'pred %.0f got %.0f'%(v,r),[c.st[b][0] for t,b in G])
            if abs(pr-r)<150: break
        if tried>1: c.load(best[2])
        if verbose: print('T',c.T(),'p%.4f'%c.p(),'n',best[1],'try',tried,' '.join('%d:%s(%.0f,%.0f,%.2f)V%.0f'%(b,'iwX'[c.st[b][0]],*c.pose(b),c.val(b)) for b in c.w if b in c.st),flush=True)
        if stop and stop(c): return
