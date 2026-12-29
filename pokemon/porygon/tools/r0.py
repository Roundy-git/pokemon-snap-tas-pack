import sys; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import *
e=Biz('r0')
def tap(n,b='',x=0,y=0):
    for _ in range(n): e.step(b,x,y)
tap(8)
for _ in range(3): tap(2,'',0,-80); tap(6)
tap(10); tap(2,'A'); tap(6); tap(2,'A')
last=None
for i in range(700):
    e.step('A' if (i>150 and i%8<2 and i<330) else '')
    if i%50==49: 
        e.shot('/srv/bz/w/br_r0/s%03d.png'%i); print(i,e.n,hex(e.w(0x80366BAC)),e.rf(0x80366BA4),e.rf(0x80366BA8),flush=True)
e.save('/srv/bz/w/br_r0/riv.st')
open('/tmp/w/ram_riv.bin','wb').write(e.rd(0,0x800000)) if 0 else None
b=b''
for a in range(0,0x800000,0x100): b+=e.blk(a>>8)
open('/tmp/w/ram_riv.bin','wb').write(b)
import pickle; pickle.dump(e.log,open('/tmp/w/r0.log','wb')); e.close()
