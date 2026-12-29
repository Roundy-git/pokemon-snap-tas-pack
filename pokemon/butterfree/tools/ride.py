import sys,time,pickle,struct; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import objs,cam,cart
e=Biz('ride',secs=170); t0=time.time()
def blk():
    b=e.w(0x80366BAC); return e.w(b) if b>>24==0x80 else -1
def spawns():
    # walk world blocks both ways from current
    b=e.w(0x80366BAC); out={}
    while b>>24==0x80 and e.w(b+8)>>24==0x80: b=e.w(b+8)
    k=0
    while b>>24==0x80 and k<30:
        k+=1; d=e.w(b+4); sp=e.w(d+0x1c); out[e.w(b)]=(e.rd(d,0x24),sp,e.rd(sp,0x300) if sp>>24==0x80 else None); b=e.w(b+0xc)
    return out
for i in range(110): e.step()
for i in range(3): e.step('A')
for i in range(5): e.step()
for i in range(3): e.step('A')
L=[]; S=None
while time.time()-t0<100 and e.n<7000:
    e.step()
    if e.n%4==0 and e.w(0x80382C30)>>24==0x80:
        o=objs(e); L.append((e.n,blk(),cart(e)[:2],cam(e),[x for x in o if x['id']==12],[x['id'] for x in o]))
        if S is None and blk()>=0 and e.n>700:
            S=spawns(); pickle.dump(S,open('/srv/bz/bfw/spawns.p','wb'))
pickle.dump(L,open('/srv/bz/bfw/ride.p','wb')); print(e.n,time.time()-t0); e.close()
