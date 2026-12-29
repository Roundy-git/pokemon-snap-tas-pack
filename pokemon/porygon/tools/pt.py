import sys; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import *
import pickle
e=Biz('pt'); e.step(); e.load('/srv/bz/w/rivb_%s.st'%sys.argv[1]); D='/srv/bz/w/br_pt/'
def pos():
    b=e.w(0x80366BAC); idx=e.w(b); d=e.w(b+4); wp=[e.rf(d+4+4*i)*100 for i in range(3)]; c=e.w(0x80382C30)
    E=[e.rf(c+0x3c+4*i) for i in range(6)]; return idx,wp,[a+b for a,b in zip(E[:3],wp)]
def dump(f): open(f,'wb').write(b''.join(e.blk(i) for i in range(0x8000)))
dump('/tmp/w/ram_%s.bin'%sys.argv[1])
for i in range(330):
    e.step('R'); 
    if i%6==0:
        x=pos(); 
        if i%30==0: print(e.n,x[0],round(e.rf(0x80366BA4),3),[round(q) for q in x[2]])
    if i%30==0: e.shot(D+'p%03d.png'%i)
e.close()
