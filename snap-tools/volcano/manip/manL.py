# egg apple at local frame d (from v25.st, no stick input), then look at a pool without throwing; log roll index per frame
import ctypes as C, math,sys,json,shutil,pickle; from emu import *; from c2 import *; from bot import T2; from vol import Idx,S as SEED
d=int(sys.argv[1]); SV=max(720,d+421); tag=f'L{d}'; e=Emu('/tmp/w/snap.z64',tag); h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(3))); shutil.copy('/tmp/w/v25.st',e.R+'state/'); X=Idx(); X.i,X.v=189,3335481852; last=[X.v]; B=T2(e); log=[]
def cb(e):
    if e.f==2: e.load('v25.st')
    if e.f<6: return
    s=e.w(SEED)
    if s!=last[0]: X.to(s); last[0]=s
    log.append((e.f,X.i)); b=128 if d<=e.f<d+4 else 0
    if e.f>SV+40:
        sp=[p['P'] for p in pokes(e) if p['id']==1026]
        if len(sp)==3:
            S=snap(e); tg=sp[1]; q=S['eye']; dd=math.hypot(tg[0]-q[0],tg[2]-q[2]); r=B.solve(S,[tg[0]+(tg[0]-q[0])/dd*40,tg[1]+100,tg[2]+(tg[2]-q[2])/dd*40])
            if r: b,_,_=B.track(S,*r)
    if e.f==SV: e.save(f'q{d}.st'); log.append(('eye',[e.rf(e.w(0x80382C30)+0x3c+4*i) for i in range(3)]))
    e.btn.value=b
    if e.f>=SV+360: e.stop()
e.run(cb); pickle.dump(log,open(f'/tmp/w/{tag}.np','wb'))
