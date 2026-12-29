import sys,time,pickle,math; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import objs,cam,cart
import numpy as np
e=Biz('dodge',secs=110); e.step(); e.load('/srv/bz/w/bfR_b4.State'); e.step(); t0=time.time()
Cid=0x8020a9e8
def C():
    for x in objs(e):
        if x['o']==Cid: return x
def item():
    o=e.w(0x8004A9F8)
    if o>>24!=0x80: return None
    ud=e.w(o+0x58); m=e.w(o+0x48); u=e.w(m+0x4C); return [e.rf(u+8+4*j) for j in range(3)],[e.rf(ud+8+4*j) for j in range(3)],e.rd(ud,2)[1]
def yaw(): c=cam(e); return math.atan2(c[3]-c[0],c[5]-c[2])
def dy(a,b): return (a-b+math.pi)%(2*math.pi)-math.pi
for i in range(140):
    c=cam(e); p=C()['p']; err=dy(math.atan2(p[0]-c[0],p[2]-c[2]),yaw()); x=int(max(-60,min(60,-err*400))); e.step('',x if abs(x)>=8 else 0,0)
for i in range(6): e.step()
S='/srv/bz/w/bf_dg.State'; e.save(S); x=C(); print('rad',x['rad'],'tang',x['tg'],'yaw',yaw(),'flags',hex(e.w(e.w(Cid+0x58)+8)))

def info():
    r=[]
    for o in objs(e):
        if o['id']==12:
            ud=e.w(o['o']+0x58); r.append((hex(o['o'])[-4:],[round(v) for v in o['p']],'coll',[round(e.rf(ud+0x100+4*j)) for j in range(3)],'rad %.1f'%e.rf(ud+0x58),'graph',hex(e.w(ud+0xAC)),'flags',e.rd(ud+8,2).hex(),'objflags',hex(e.w(o['o']+0x50))))
    return r
for q in info(): print(q)
for i in range(30): e.step()
for q in info(): print(q)
e.close()
