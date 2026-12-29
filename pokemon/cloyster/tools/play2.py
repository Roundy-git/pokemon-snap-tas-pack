import sys; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
e=Biz('p0','/srv/bz/w/c5260.bk2',stop=False,secs=600)
for f in range(3200):
    e.q('A'); e.c={}
    g=f+1
    if g in(700,1500,2300,2600,2700,2800,2900,3000,3100,3140): e.save('/srv/st/t%d.State'%g)
    if g in(2700,2900,3100): open('/tmp/cl/ram%d.bin'%g,'wb').write(b''.join(e.q('R %d 65536'%a,65536) for a in range(0,0x800000,65536)))
    if g in(2700,2800,2900,3000,3050,3100,3141): e.shot('/srv/st/s%d.png'%g)
e.close()
