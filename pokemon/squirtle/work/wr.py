import sys; sys.path[:0]=['/srv/sim/s','/srv/bz/score']
from lib import *; from search import *; from score import prun
d=open('/tmp/old/snap-tools/roundy_save.fla','rb').read()[0x1000:0x13a0]
open('/srv/q/wr.bin','wb').write(d)
e,a,l,b,lk=view_of(d); print('level',l,'blk',b,'eye',e,'at',a,'time',struct.unpack('>f',d[4:8]),'ang',np.degrees(angles(e,a)))
M=mons_of(d)
for q in M: print(q,'dist',round(np.hypot(q['pos'][0]-e[0],q['pos'][2]-e[2])))
for o in range(0x140,0x3a0,16):
    if d[o]!=255: print(hex(o),d[o:o+16].hex())
r=prun([d])[0]; print({k:v for k,v in r.items()})
s,m=compose(l,b,M,e); f=fast(s,e,a,m); print('sim',f.total,'size',f.size,'same',f.same,list(f.clr)[:6],list(f.tot)[:6])
