from emu import *; import numpy as np
cpo=int(sys.argv[1]); e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(cpo))); A=[]
def cb(e):
    if e.f==5: e.load('s4.st')
    if 20<=e.f<=100 and e.f%20==0: A.append(e.mem[:0x140000>>2].copy())
    if e.f==101: print(cpo,'upd ms',e.w(0x8004A8F0),'draw ms',e.w(0x8004A8F4))
    if e.f>101: e.stop()
e.run(cb); np.save(f'/tmp/w/vic{cpo}.npy',np.array([(A[i+1]-A[i]).astype('int64') for i in range(4)]))
