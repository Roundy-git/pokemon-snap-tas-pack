# from course start (v0.st), hands off, optional lag (CountPerOp). args: cpo, apple trigger logic count offset or -1, end
import sys,pickle,shutil,math; from emu import *; from c2 import *; from vol import Idx,S as SEED
import ctypes as C
cpo=int(sys.argv[1]); trig=int(sys.argv[2]); end=int(sys.argv[3]); tag=f'lag{cpo}_{trig}'; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/v0.st',e.R+'state/')
h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(cpo)))
X=Idx(); last=[1]; log=[]; c0=[None]; at=[None]
def cb(e):
    if e.f==2: e.load('v0.st')
    if e.f<6: return
    s=e.w(SEED)
    if s!=last[0]:
        X.to(s); last[0]=s
        if c0[0] is None: c0[0]=e.w(0x80040CF4)
    c=e.w(0x80040CF4)-(c0[0] or 0)
    eye=None
    if c0[0]:
        p=e.w(0x80382C30); eye=[e.rf(p+0x3c+4*i) for i in range(3)] if p>>24==0x80 else None
        log.append((e.f,c,X.i,eye))
        if trig>=0 and c>=trig and at[0] is None: at[0]=e.f
        if c>=end: e.stop()
    e.btn.value=128 if at[0] and e.f<at[0]+4 else 0
e.run(cb); pickle.dump((log,at),open(f'/tmp/w/{tag}.lp','wb'))
