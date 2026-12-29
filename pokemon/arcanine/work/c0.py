import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from feed import *
g=G('c0',60)
for n in sys.argv[1:]:
    g.load(n); w=ld(n); c=g.cart(); z=g.z
    print(n,'cart',c); 
    for nm,z in (('g.z',g.z),('w.c',w.c)): print('  ',nm,z.t,z.blk,round(z.blk+z.m,5),round(z.cp,5),[round(v,3) for v in z.eye],[round(v,3) for v in z.at],round(z.yaw,4),round(z.pitch,4),z.thr,z.zoom)
    for k in range(6): m=g.step('',0,0); print('   step',m,'last %.4f'%g.last)
g.e.close()
