from ride import *
from la import pos,lan
import lib; from lib import *; from search import best_aim,at_of,angles
import re,glob,random,multiprocessing as mp
AV={}
for f in glob.glob('/mnt/project-files/snapsim/cache/pose_27_*.pkl'):
    m_=re.match(r'.*pose_27_(\d+)_([\d.]+)\.pkl',f)
    if m_: AV.setdefault(int(m_.group(1)),[]).append(float(m_.group(2)))
T0_=lib.terrain('valley',1,(700,115,1000)); lib.terrain=lambda *a:T0_
PS={4:59,5:60,6:61,7:64,8:62,9:63}
def near(a,t): return min(AV[a],key=lambda u:abs(u-t))
def scene(z,exact=False):
    ms=[dict(id=27,anim=v.an,time=v.at if exact else near(v.an,v.at),pos=(v.x,v.y,v.z),yaw=v.yaw%6.283185,pose=PS.get(v.an,0)) for v in z.v[3:6] if v.st!=HID]
    s,m=compose('valley',1,ms,(0,0,0)); prep(s); return s,m
def eye(z): return (z.c.pos[0],z.c.pos[1]+100,z.c.pos[2])
def shot(z,floor=0,exact=False):
    s,m=scene(z,exact); e=eye(z); b=best_aim(s,m,e,floor=floor); return b[0],b[1],b[2],(fast(s,e,at_of(e,b[1],b[2]),m) if b[0] else None)
def sd(r): return 'size %d pose %d same %s clr %s/%s i%d'%(r.size,r.posepts,r.same,list(r.clr)[:3],list(r.tot)[:3],r.idx) if r else ''
VL.tofin.restype=it
def fin(w,R,ag):
    z=pos(w,R); n=it(); ok=VL.tofin(co.c,C.byref(z),fl(ag),C.byref(n)); return z if ok else None
def dsc(z): e=eye(z); return ' '.join('%s@%.0f d%d(%d,%d)'%(SN[v.st],v.at,math.hypot(v.x-e[0],v.z-e[2]),v.x,v.z) for v in z.v[3:6])
