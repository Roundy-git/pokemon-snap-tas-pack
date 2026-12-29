from an import *
import lib; from lib import *; from search import best_aim,at_of,angles
import re,glob
AV={}
for f in glob.glob('/mnt/project-files/snapsim/cache/pose_37_*.pkl'):
    a,t=re.match(r'.*pose_37_(\d+)_([\d.]+)\.pkl',f).groups(); AV.setdefault(int(a),[]).append(float(t))
T0_=lib.terrain('volcano',3,(-500,100,0)); lib.terrain=lambda *a:T0_
PS={4:116,5:117,6:118,7:119}
def near(a,t): return min(AV[a],key=lambda u:abs(u-t))
def scene(z,exact=False):
    ms=[dict(id=37,anim=v.an,time=v.at if exact else near(v.an,v.at),pos=(v.x,v.y,v.z),yaw=v.yaw%6.283185,pose=PS.get(v.an,0)) for v in z.v if v.st>=0]
    s,m=compose('volcano',3,ms,(0,0,0)); prep(s); return s,m
def eye(z): return (z.c.pos[0],z.c.pos[1]+100,z.c.pos[2])
def shot(z,floor=0,exact=False):
    if z.c.blk!=3: return 0,0,0,None
    s,m=scene(z,exact); e=eye(z); b=best_aim(s,m,e,floor=floor); return b[0],b[1],b[2],(fast(s,e,at_of(e,b[1],b[2]),m) if b[0] else None)
def sd(r): return 'size %d pose %d same %s clr %s/%s i%d'%(r.size,r.posepts,r.same,list(r.clr)[:3],list(r.tot)[:3],r.idx) if r else ''
