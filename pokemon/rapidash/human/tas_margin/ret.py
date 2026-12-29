from ph import *; from lab import lab
d=D('ret','Lt0',secs=80); 
for n,y in (('mid',.40),('free',.455),('left',.53)):
    d.load('Lt0'); d.sx=d.sy=0
    while d.k<298: d.steer(y,-.03,'',mx=75,sl=12,gain=420)
    while d.k<316: d.step('Z',0,0)
    d.e.shot('/srv/bz/w/ret_%s.png'%n); d.step('Z A',0,0); d.step('Z A',0,0)
    for i in range(6): d.step('Z',0,0)
    b=bytes(d.e.rd(0x800B0598,0x3a0)); print(n,'locked' if b[1]&0x20 else 'free',lab(b))
d.e.close()
