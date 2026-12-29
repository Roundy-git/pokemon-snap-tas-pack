import sys,time,pickle,struct; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools','/tmp/w/emu']
from biz import Biz
from base import objs,cam,cart
e=Biz('b4',secs=100); e.step(); e.load('/srv/bz/w/bfR_b4.State'); e.step()
for i in range(60): e.step('R')
# C-left then zoom and shoot
for i in range(3): e.step('C_Left')
for i in range(30): e.step()
e.save('/srv/bz/w/bf_b4t.State'); e.shot('/srv/bz/w/b4a.png')
for i in range(30): e.step('Z')
o0=[x for x in objs(e) if x['id']==12]; c0=cam(e); print('at press',cart(e),c0); [print(x) for x in o0]
e.shot('/srv/bz/w/b4b.png'); e.step('Z A')
for i in range(12): e.step('Z')
p=e.rd(0x800B0598,0x3a0); open('/srv/bz/bfw/base4.bin','wb').write(p); e.close()
import oracle
print(p[:32].hex(),struct.unpack('>7f',p[4:32]))
for i in range(12): print(p[0x20+24*i:0x24+24*i].hex(),struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19,[round(v,2) for v in oracle.getpk(p,i)])
print(oracle.prun([p]))
