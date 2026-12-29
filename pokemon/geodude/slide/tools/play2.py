# full movie from its savestate with the live rig: checks the photo and Oak's screens
from gb import *
L,ph,shot=pickle.load(open('j/full2.p','rb')); e=Biz('play2',secs=400,movie='/srv/bz/w/GeodudeSlide4600.bk2'); t0=time.time();
for i,l in enumerate(L):
    e.step(*l)
    if i==shot+30: r=e.rd(0x800B0598,0x3a0); print('photo same as expected',r==ph,flush=True); pickle.dump(r,open('j/fullph2.p','wb'))
    if i>shot and (i-shot)%100==0: e.shot('/srv/bz/w/y%04d.png'%(i-shot))
print(time.time()-t0); e.close()
