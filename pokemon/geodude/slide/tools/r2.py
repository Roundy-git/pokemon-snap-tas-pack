from bot import *
class R:
    def __init__(s,e,state): s.e=e; e.load('/srv/bz/w/%s.State'%state); e.c={}; e.log=[]; s.L=[]; s.am=None; s.last=-99; s.th=[]; s.shots={}; s.sv=[]
    def st(s,b='',x=0,y=0):
        e=s.e; t=T(e); s.L.append((t,cart(e),ang(e) if cam(e) else None,[(q['id'],hex(q['o'])[-5:],q['p'],q['yaw'],q['t']) for q in objs(e) if q['id'] in(28,74,75) and q['p']],items(e)))
        e.step(b,x,y)
        for ts,fn in list(s.shots.items()):
            if T(e)>=ts: e.shot(fn); s.shots.pop(ts)
        for q in list(s.sv):
            if T(e)>=q[0]: e.save('/srv/bz/w/%s.State'%q[1]); s.sv.remove(q)
    def t(s): return T(s.e)
    def wait(s,t):
        while s.t()<t: s.st()
    def c(s,k,n=4):
        t=s.t()
        while s.t()<t+n: s.st(k)
        s.am=None
    def fire(s,W,btn='B',tmin=0,tmax=9999,tol=.004,O=(0,0,0)):
        """aim at W and throw once; returns throw time"""
        e=s.e; W=[W[i]+O[i] for i in range(3)]
        if s.am is None: s.am=Aim(lim=70,sl=10,K=260)
        while s.t()<tmax:
            v=cam(e)
            if not v: s.st(); continue
            E=ang(e)[2]; q=solve(e,E,W); c=curdir(e,E)
            if q is None: q=(math.atan2(W[0]-E[0],W[2]-E[2]),math.pi/4-.05,0); far=True
            else: far=False
            ey,ep=wrap(q[0]-c[0]),q[1]-c[1]
            if not far and abs(ey)<tol and abs(ep)<tol and s.t()>=max(tmin,s.last+46): break
            s.st('',*s.am.go(ey,ep))
        t=s.t(); s.last=t; s.th.append((t,btn,round(ey,3),round(ep,3),round(q[2],1),far,[round(v) for v in E]))
        while s.t()<t+4: s.st(btn)
        return t
    def ev(s):
        """motion summary for every pokemon"""
        for o in sorted(set(p[1] for l in s.L for p in l[3])):
            r=[(l[0],p) for l in s.L for p in l[3] if p[1]==o and abs(p[2][0])<9000]; k=None; O=[]
            for i,(t,p) in enumerate(r):
                if k is None or (math.dist(p[2],k[1][2])>60 and t-k[0]>=20) : O.append((t,[round(v) for v in p[2]],p[3] and round(p[3],2))); k=(t,p)
            if len(O)>1: print('  ',r[0][1][0],o,O[:26])
if __name__=='__main__':
    e=Biz('r2',secs=60); e.load('/srv/bz/w/V60.State'); e.c={}; e.log=[]
    for tt,n in ((3300,'W0'),(3480,'W1')):
        while T(e)<tt: e.step()
        e.save('/srv/bz/w/%s.State'%n); pickle.dump(list(e.log),open('/srv/bz/w/%s.log'%n,'wb')); print(n,T(e),cart(e),len(e.log))
    e.close()
