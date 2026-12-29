import sys,time,pickle,struct; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import objs,cam,cart
e=Biz('ride2',secs=170); t0=time.time()
def blk():
    b=e.w(0x80366BAC); return e.w(b) if b>>24==0x80 else -1
for i in range(110): e.step()
for i in range(3): e.step('A')
for i in range(5): e.step()
for i in range(3): e.step('A')
L=[]; D=None; lb=-1
while time.time()-t0<130 and e.n<5000:
    e.step('R' if e.n>640 else '')
    if e.w(0x80382C30)>>24!=0x80: continue
    if e.n%4==0:
        L.append((e.n,blk(),cart(e)[:2],cam(e),[x for x in objs(e) if x['id']==12]))
    if D is None and e.n>700:
        D=(e.rd(0x80130000,0x8000),e.rd(0x802C0000,0x10000)); pickle.dump(D,open('/srv/bz/bfw/ram.p','wb'))
    if e.n>700 and blk()!=lb and e.n%2==0:
        lb=blk(); e.save('/srv/bz/w/bfR_b%d.State'%lb); pickle.dump(e.log,open('/srv/bz/bfw/log_b%d.p'%lb,'wb')); print('block',lb,'at',e.n,flush=True)
pickle.dump(L,open('/srv/bz/bfw/ride2.p','wb')); print(e.n,time.time()-t0); e.close()
