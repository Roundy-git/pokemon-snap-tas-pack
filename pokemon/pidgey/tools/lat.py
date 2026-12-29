import sys,time,pickle,os,math,struct; sys.path.insert(0,'/tmp/w/emu'); sys.path.insert(1,'/tmp/w')
from emu import *; import pg
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64',tag='a'); cp=float(sys.argv[1]); st=sys.argv[2]; a,b,n=map(int,sys.argv[3:6]); T=eval(sys.argv[6]); best=[9e9]
def cb(e):
    if e.f==5: e.load(st)
    if e.f>=a: 
        e.ww(0x80366BA8,struct.unpack('>I',struct.pack('>f',cp))[0]); E=pg.cam(e)[0]
        for t in T:
            d=math.dist(E,t)
            if e.f%n==0: print(cp,e.f,[round(x) for x in E],round(d))
    if e.f>b: e.stop()
e.run(cb)
