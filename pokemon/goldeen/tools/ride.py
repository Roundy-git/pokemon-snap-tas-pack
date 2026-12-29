import sys; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
e=Biz('ride',secs=170); e.step(); e.load('/srv/bz/w/v0.st')
last=None;n=0
import time; t0=time.time(); k=0
while time.time()-t0<140:
    e.step('R'); k+=1
    b=e.w(0x80366BAC)
    if k%250==0:
        e.save('/srv/bz/w/r%d.st'%n); 
        ids=[];o=e.w(0x8004A9F4)
        while 0x80000000<=o<0x80800000 and len(ids)<40:
            u=e.w(o+0x58); ids.append(e.w(u)>>0 if u>>31 else 0); o=e.w(o+4)
        print(n,k,hex(b),round(e.rf(0x80366BA4),3),[hex(i) for i in ids],flush=True)
        if n%3==0: e.shot('/srv/bz/w/r%d.png'%n)
        n+=1
e.close()
