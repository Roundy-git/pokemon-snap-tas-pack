import sys,shutil; from emu import *; import ctypes as C, numpy as np
cpo=int(sys.argv[1]); e=Emu('/tmp/w/snap.z64',f'lc{cpo}'); shutil.copy('/tmp/w/v0.st',e.R+'state/')
h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(cpo))); M=[]
def cb(e):
    if e.f==2: e.load('v0.st')
    if e.f in(100,300,500): M.append(e.mem.copy())
    if e.f==500: e.stop()
e.run(cb); np.save(f'/tmp/w/lc{cpo}.npy',np.array(M))
