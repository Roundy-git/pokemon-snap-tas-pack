import sys; sys.path.insert(0,'/srv/gw')
from b import *
e=Biz('icy0',movie='/srv/bz/w/icy.bk2',stop=False,secs=80)
t=time.time()
for i in range(1300):
    e.q('A'); e.c={}
    if i%100==0: print(i,e.ev('return emu.framecount()'),cart(e),hex(e.w(0x80040F40)),round(time.time()-t,1),flush=True)
e.save('/srv/arc/i1300.State'); e.close()
