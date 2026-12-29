from sr import *
w=wb(open('st/w_g2006.wb','rb').read()); a=(it*3000)(); 
for _ in range(3): z=cpw(w); t=time.time(); AL.wrun(co.c,C.byref(z),1000,a); print('us/step',(time.time()-t)*1e3)
s=St(); C.memmove(C.byref(s),C.byref(w.c),C.sizeof(s))
VL2=AL; t=time.time(); 
for _ in range(20): 
    z=cpw(w)
    for v in z.v: v.st=-1
    AL.wrun(co.c,C.byref(z),1000,a)
print('cart only us/step',(time.time()-t)/20*1e3)
