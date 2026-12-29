import sys,json,shutil,math; from emu import *; from c2 import *; from bot import Bot
tag,yaw=sys.argv[1],float(sys.argv[2])*math.pi/180; e=Emu('/tmp/w/snap.z64',tag); B=Bot(e); st=dict(n=0,last=None)
def cb(e):
    if e.f==2: shutil.copy('/tmp/w/cave0.st',e.R+'state/'); e.load('cave0.st')
    if e.f<8: return
    b=0
    if e.f>150:
        c=e.w(0x80382C30); E=[e.rf(c+0x3c+4*i) for i in range(3)]; Q=[e.rf(c+0x48+4*i) for i in range(3)]
        b,_,_=B.aim(dict(eye=E,at=Q),yaw,-.15)
        if e.f%90==0 and e.f>=630: e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    e.btn.value=b
    if e.f>=1620: e.stop()
e.run(cb)
