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
    ud=e.w(o+0x58); m=e.w(o+0x48); u=e.w(m+0x4C); return [e.rf(ud+0x20+4*j) for j in range(3)],[e.rf(ud+8+4*j) for j in range(3)],e.rd(ud,2)[1]
def yaw(): c=cam(e); return math.atan2(c[3]-c[0],c[5]-c[2])
def dy(a,b): return (a-b+math.pi)%(2*math.pi)-math.pi
for i in range(140):
    c=cam(e); p=C()['p']; err=dy(math.atan2(p[0]-c[0],p[2]-c[2]),yaw()); x=int(max(-60,min(60,-err*400))); e.step('',x if abs(x)>=8 else 0,0)
for i in range(6): e.step()
S='/srv/bz/w/bf_dg.State'; e.save(S); x=C(); print('rad',x['rad'],'tang',x['tg'],'yaw',yaw(),'flags',hex(e.w(e.w(Cid+0x58)+8)))
off=1.25
for tr in range(8):
    if time.time()-t0>80: break
    e.load(S); e.step(); n=int(round(off/.0125)) if 1 else 0
    for i in range(abs(n)): e.step('',-30 if n>0 else 30,0)
    for i in range(4): e.step()
    for i in range(26): e.step('',0,60)
    for i in range(3): e.step()
    y0=yaw(); c=cam(e); print('  pitch %.3f'%math.asin((c[4]-c[1])/20)); e.step('B'); h0=C()['p'][1]; best=(9e9,)
    for i in range(110):
        e.step(); it=item(); c=C()
        if it and it[2] in(0,1,2) and i%2==0:
            P=np.array(c['p']); q,v=np.array(it[0]),np.array(it[1]); s=np.linalg.norm(v)
            if s<1 or abs(q[0])+abs(q[2])<1: continue
            v=v/s; d=P-q; f=d@v; miss=math.sqrt(max(0,d@d-f*f)); az=dy(math.atan2(d[0],d[2]),math.atan2(v[0],v[2]))
            if i==2: print('  first pos',q.round(),'vel',(v*s).round(2),'elev %.3f'%math.asin(v[1]),'C elev %.3f'%math.asin(d[1]/np.linalg.norm(d)))
            if f>0 and miss<best[0]: best=(miss,i,az)
    x=C(); hs=round(x['p'][1]); print(tr,'yaw %.4f'%y0,'best miss %.0f at %d azerr %.4f'%best,'C y',round(h0),'->',round(x['p'][1]),flush=True)
    off+=best[2]*2.5
e.close()
