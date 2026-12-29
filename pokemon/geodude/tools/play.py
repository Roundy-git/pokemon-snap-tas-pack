# full movie from its savestate with the live rig: checks the photo and Oak's screens
from gb import *
L,ph=pickle.load(open('j/full.p','rb')); e=Biz('play',secs=280,movie='/srv/bz/w/Geodude4470.bk2'); t0=time.time(); shot=3081+882+477+78
for i,l in enumerate(L):
    e.step(*l)
    if i==shot+30: r=e.rd(0x800B0598,0x3a0); print('photo same as expected',r==ph,flush=True); pickle.dump(r,open('j/fullph.p','wb'))
    if i>shot and (i-shot)%100==0: e.shot('/srv/bz/w/z%04d.png'%(i-shot))
print(time.time()-t0); e.close()
