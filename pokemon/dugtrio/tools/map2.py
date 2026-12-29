import sys,pickle,shutil,time
from emu import *; from c2 import pokes
M=0x80366BA4; e=Emu('/tmp/w/snap.z64','map2'); shutil.copy('/tmp/w/b3.st',e.R+'state/'); L=[]; sv={2:'b2.st',3:'b3.st',4:'b4.st'}; t0=time.time()
F=lambda x:struct.unpack('>I',struct.pack('>f',x))[0]
def cb(e):
    if e.f==2: e.load('b3.st')
    if e.f<6: return
    e.btn.value=0x1000
    b=e.w(M+8); k=e.w(b) if b>>24==0x80 else -1
    L.append((e.f,k,[e.rf(M+4*i) for i in (0,1,3,4,5,6,7,8,9,10)],[e.rf(e.w(0x80382C30)+0x3c+4*i) for i in range(3)],[(p['id'],p['P'],p['flags']) for p in pokes(e) if p['id'] in(50,51)] if e.f%50==0 else 0))
    if len(sys.argv)>1: e.ww(M+4,F((e.f%5)*.25))
    if (e.f>100 and k<0) or k>4 or time.time()-t0>90: e.stop()
e.run(cb); pickle.dump(L,open('/tmp/w/map%d.p'%len(sys.argv),'wb'))
for l in L[::60]: print(l)
