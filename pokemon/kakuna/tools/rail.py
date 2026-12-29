import sys; sys.path.insert(0,'/tmp/w/emu')
from bot import *; import shutil,time
cv=float(sys.argv[1]); tag='rl%d'%round(cv*100); e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/t820.st',e.R+'state/'); M=0x80366BA4; L=[]; bits=struct.unpack('>I',struct.pack('>f',cv))[0]; t0=time.time()
def cb(e):
    if e.f==2: e.load('t820.st'); return
    if e.f<6: return
    S=snap(e); b=e.w(M+8); k=e.w(b) if b>>24==0x80 else -1
    L.append((k,e.rf(M),e.rf(M+4),S['eye'],S['at'],e.w(0x80040CF4)))
    e.ww(M+4,bits); e.btn.value=0x1000
    if k>=2 or e.f>1300 or time.time()-t0>70: e.stop()
e.run(cb); pickle.dump(L,open('/tmp/w/%s.p'%tag,'wb')); print(cv,len(L),L[5],L[len(L)//2],L[-1],time.time()-t0)
