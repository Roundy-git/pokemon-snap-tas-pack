# full human-like attempt from v25.st: apple at d, hands off until aim0, first pool at T, then (policy) other pools with retries. json args
import math,sys,json,pickle,shutil,random; from emu import *; from c2 import *; from bot import T2; from vol import Idx,S as SEED
import ctypes as C
a=json.loads(sys.argv[1]); tag=a['tag']; d=a['d']; T=a['T']; rnd=random.Random(a.get('seed',0)); e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/v25.st',e.R+'state/')
if a.get('cpo'): h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(a['cpo'])))
X=Idx(); X.i,X.v=189,3335481852; last=[X.v]; B=T2(e); ev=[]; seen=set(); done=set(); nx=[T,1]; g=lambda:[rnd.gauss(0,a.get('sa',0)) for _ in(0,1)]; off=[g()]; fl=[0]; n=[0]
aim0=a.get('aim0',760); single=a.get('single',0)
def cb(e):
    if e.f==2: e.load('v25.st')
    if e.f<6: return
    f=e.f; s=e.w(SEED); b=0
    if s!=last[0]: X.to(s); last[0]=s
    if d<=f<d+4: b=128
    for w0,w1,k in a.get('extra',[]):
        if w0<=f<w1: b|=k
    if f>aim0:
        ps=pokes(e); sp=[p['P'] for p in ps if p['id']==1026]
        if len(sp)==3:
            for p in ps:
                if p['id'] in(58,59) and p['obj'] not in seen:
                    seen.add(p['obj']); k=min(range(3),key=lambda i:math.dist(sp[i],p['P'])); done.add(k); ev.append((f,'gA'[p['id']-58],k))
                    if p['id']==58 or len(done)==3: e.stop()
            if f>=T+50 and single: e.stop()
            if f>nx[0]+3:   # plan next throw
                k=nx[1]
                if fl[0]==0: fl[0]=f
                if f>nx[0]+a.get('gap',52) or k in done and f>nx[0]+46:
                    c=[i for i in (1,2,0) if i not in done]
                    if c: nx[0]=f+8+max(0,round(rnd.gauss(4,3))); nx[1]=c[0] if n[0]%6<5 else c[-1]; off[0]=g()
            tg=sp[nx[1]]; S=snap(e); q=S['eye']; dd=math.hypot(tg[0]-q[0],tg[2]-q[2])
            r=B.solve(S,[tg[0]+(tg[0]-q[0])/dd*40+off[0][0],tg[1]+100,tg[2]+(tg[2]-q[2])/dd*40+off[0][1]])
            if r:
                b,ey,ep=B.track(S,*r)
                if f<T-15 and rnd.random()<a.get('wob',0): b=0
                if nx[0]<=f<nx[0]+4: b|=64
                if f==nx[0]: n[0]+=1; ev.append((f,'t',nx[1],round(ey,2),round(ep,2),X.i))
            elif f==nx[0]:
                ev.append((f,'x',nx[1])); 
    if f in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{f:04d}.png')
    e.btn.value=b
    if f>=a.get('end',1700): e.stop()
e.run(cb); pickle.dump((a,ev),open(f'/tmp/w/rt/{tag}.p','wb'))
