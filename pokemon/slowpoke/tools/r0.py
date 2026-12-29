import sys,struct; sys.path.insert(0,'/srv/bz')
from biz import *
e=Biz('r0',secs=110); t0=time.time()
def st(n,b='',x=0,y=0):
    for _ in range(n): e.step(b,x,y)
st(6)
for k in range(3): st(4,'',0,-100); st(16)
e.shot('/srv/bz/w/r0menu.png'); st(4); st(2,'A'); st(6); st(2,'A'); st(100)
for i in range(16):
    st(40); print(e.n,e.w(0x80040CF4),e.rf(0x80366BA4),hex(e.w(0x80366BAC)),flush=True); e.shot('/srv/bz/w/r0_%02d.png'%i)
e.save('/srv/bz/w/r0.State'); e.close(); print(time.time()-t0)
