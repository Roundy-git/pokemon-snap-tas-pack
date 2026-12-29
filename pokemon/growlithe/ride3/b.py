import sys,os,struct,math,pickle,time
sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/srv/sim/s','/srv/gw']
os.environ.setdefault('BZAPP','/srv/bz/fast')
from biz import Biz
OFFW=[(0,0),(2000,1500),(1000,3500),(-2500,2000),(-7000,1000),(-10000,3000)]
BLK=0x800E6AD0
def menu(e):
    for i in range(2):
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
def st(n): return '/srv/gw/st/%s.State'%n
os.makedirs('/srv/gw/st',exist_ok=True); os.system('chmod 777 /srv/gw/st')
