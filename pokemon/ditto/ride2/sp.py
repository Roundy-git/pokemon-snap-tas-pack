from sr import *
B=C.CDLL('/srv/dt/liban_f.so'); B.init(co.c,C.byref(St()))
w=wb(open('st/w_c00.wb','rb').read()); rg=random.Random(1); A_=[[rg.randrange(-1,2) and 0,rg.randint(14,50),rg.randint(-80,80),rg.randint(-80,80),0x8000,0,rg.randint(0,40)] for _ in range(4)]
for nm,L in (('orig',AL),('fast',B)):
    t=time.time(); 
    for k in range(200):
        z=cpw(w)
        for a in A_: L.doact(co.c,C.byref(z),C.byref(Act(*a)))
        L.wrun(co.c,C.byref(z),200,(it*600)())
    print(nm,round(time.time()-t,2),z.step,P(z),[(v.x,v.z,v.at) for v in z.v],[tuple(i.pos) for i in z.it][:3])
