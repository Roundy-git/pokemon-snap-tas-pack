# cw.py : do Bulbasaurs walk in the simulator as in the game, 150 steps without inputs
from ds import *; import glob
g=G('cw',55); t0=time.time()
for nm in ['sp3_9586','sp2_9419','sp13_12113','sp3_9329']:
    g.load(nm); g.e.c={}; w=wb(open('sp/%s.wb'%nm,'rb').read()); w.nrand=0; t=g.z.t; o=[]
    while g.z.t-t<150: g.step('')
    for _ in range(g.z.t-t): wstep(w,0,0,0)
    print(nm,w.nrand,dsc(w),'\n   ',gsc(g),flush=True)
g.e.close()
