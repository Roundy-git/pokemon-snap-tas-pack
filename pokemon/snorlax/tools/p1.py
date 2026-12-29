# record course start to just before Snorlax (same inputs as movie.py), frames kept as jpeg
from ns import *; import io; from PIL import Image; import ctypes as C
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); FR=[]
def cb(e):
    if e.f==5: e.load('oak.st')
    f=e.f
    if f<10: return
    v=0
    if any(k<=f<k+3 for k in(30,150,300)): v=0x80
    if any(k<=f-995<k+3 for k in(20,80,140)): v=CD
    e.btn.value=v
    if f>=560:
        w=C.c_int();h=C.c_int(); e.v.ReadScreen2(None,C.byref(w),C.byref(h),0); bf=(C.c_ubyte*(w.value*h.value*3))(); e.v.ReadScreen2(bf,C.byref(w),C.byref(h),0)
        o=io.BytesIO(); Image.frombytes('RGB',(w.value,h.value),bytes(bf)).transpose(1).save(o,'JPEG',quality=93); FR.append((f,o.getvalue(),v))
    if f>=1975: pickle.dump(FR,open('/tmp/w/p1.p','wb')); e.stop()
e.run(cb)
