from ds import *
import random
g=G('t4'); g.load(sys.argv[1]); w=world(g); print(g.z.blk+g.z.m,dsc(w),gsc(g)); open('st/w_%s.wb'%sys.argv[1],'wb').write(bytes(w)); g.e.close()
for wait in (0,60,120,200,300):
    z=cpw(w)
    for _ in range(wait): wstep(z,0,0,0)
    print('wait',wait,round(z.c.blk+z.c.m,3),dsc(z)); t=co.landings(z.c,0xA2,1)
    of=OFFW[z.c.blk]; ok=t[...,4]>0
    for v in z.v:
        d=np.hypot(t[...,0]-v.x,t[...,2]-v.z)+1e9*(~ok); i=np.unravel_index(d.argmin(),d.shape); print('   nearest landing',round(float(d.min())),[round(float(q)) for q in t[i]],'crosshair',i[0]-60,i[1]-90)
