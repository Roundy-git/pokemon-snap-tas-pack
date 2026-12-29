import sys,math,pickle,time,os,struct,itertools
sys.path[:0]=['/srv/work/r',os.environ.get('SIMD','/srv/sim/s')]; os.environ.setdefault('SNAPSIM_CACHE','/srv/work/cache'); os.environ['BZAPP']=os.environ.get('BZAPP','/srv/bz/fast')
from rl import *
from cart import course,cpy
import numpy as np
BT=dict(A=0x8000,B=0x4000,Z=0x2000,R=0x10,C_Up=8,C_Down=4,C_Left=2,C_Right=1)
def bits(b): return sum(BT[k] for k in b.split() if k in BT)
def raw(e):
    c=e.w(0x80382C30); bp=e.w(0x80366BAC); return dict(T=e.w(0x80040CF4),blk=e.w(bp) if bp>>24==0x80 else -1,p=e.rf(0x80366BA4),lat=e.rf(0x80366BA8),eye=[e.rf(c+0x3c+4*i) for i in range(3)],at=[e.rf(c+0x48+4*i) for i in range(3)])
def meta(e):
    """Metapods, in the order M1..M4, in block units"""
    P=[(-490.75,-82.24),(-112.43,-440.31),(-310.75,310.03),(-246.02,521.02)]; o=[None]*4; O=off(e)
    for m in pokes(e,(11,)):
        x,z=m['x']-O[0],m['z']-O[2]; k=min(range(4),key=lambda i:math.hypot(P[i][0]-x,P[i][1]-z)); u=m['u']; o[k]=dict(y=m['y']-O[1],at=m['at'],an=m['anim'],xz=(x,z),coll=[e.rf(u+0x100+4*i) for i in range(3)],r=e.rf(u+0x58),yaw=m['yaw'],st=m['st'])
    return o
def view(E,A): d=[A[i]-E[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/math.sqrt(sum(x*x for x in d)))))
wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
