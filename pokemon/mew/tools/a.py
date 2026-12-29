import sys; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
import time
e=Biz('a'); O='/srv/bz/w/'
e.step()
for k in range(6):
    for i in range(4): e.step('',0,-100)
    for i in range(16): e.step()
e.shot(O+'m0.png'); 
e.step('A'); e.step();e.step(); e.step('A')
for i in range(1,900):
    e.step()
    if i%100==0: e.shot(O+'m%d.png'%i); print(i,hex(e.w(0x8034AB94)),e.w(0x8034AE48),e.w(0x80040CF4),flush=True)
e.save(O+'r0.st'); e.close()
