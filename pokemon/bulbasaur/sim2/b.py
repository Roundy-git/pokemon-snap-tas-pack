import sys,os,struct,math,pickle,time
sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/srv/sim/s','/srv/rv']
os.environ.setdefault('BZAPP','/srv/bz/fast')
from biz import Biz
import ctypes as _C
def _off():
    from cart import course
    co=course('river'); L=_C.CDLL('/srv/rv/librv.so'); o=(_C.c_float*3)(); r=[]
    for b in range(co.nb): L.wpos(co.c,b,o); r.append((o[0],o[2]))
    return r
OFFW=_off()
BLK=0x800E6AD0
def menu(e):
    for i in range(4):
        for _ in range(2): e.step('',0,-80)
        for _ in range(4): e.step()
    e.step('A'); e.step(); e.step('A')
def cart(e):
    b=e.w(0x80366BAC); c=e.w(0x80382C30); r=lambda a:e.rf(a)
    blk=-1
    if b>>31: blk=e.w(b)
    o=dict(T=e.w(0x80040CF4),m=e.rf(0x80366BA4),lat=e.rf(0x80366BA8),blk=blk)
    if c>>31: o['eye']=[r(c+0x3c+4*i) for i in range(3)]; o['at']=[r(c+0x48+4*i) for i in range(3)]
    return o
def st(n): return '/srv/rv/st/%s.State'%n
os.makedirs('/srv/rv/st',exist_ok=True); os.system('chmod 777 /srv/rv/st')
