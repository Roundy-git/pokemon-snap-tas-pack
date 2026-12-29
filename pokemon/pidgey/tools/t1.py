import sys,struct; sys.path.insert(0,'/tmp/w/emu')
from oracle import *
P={}
for o in range(0,len(sv)-0x3a0,4):
    w=struct.unpack('>I',sv[o+0x20:o+0x24])[0]
    if w>>19==16 and sv[o:o+4]!=b'\xff\xff\xff\xff':
        q=struct.unpack('>5f',sv[o+0x24:o+0x38])
        if o in (0x1e80,0x14060,0x1a900,0x1b4a0) and all(abs(v)<1e5 for v in q) and abs(q[1])>1: P[o]=sv[o:o+0x3a0]
print([hex(k) for k in P])
g=open('/mnt/project-files/snap-tools/meowth_4520_simulated_photodata.bin','rb').read()[:0x3a0]
L=[g]+list(P.values())
import os; os.environ['ARP_SKIP']='1'
for k,r in zip(['m']+[hex(k) for k in P],prun(L)): print(k,r)
for k,p in P.items():
    print(k,p[:0x20].hex(),struct.unpack('>6f',p[8:0x20]))
    for i in range(12):
        w=struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]; print(i,w>>19,'sp',(w>>8)&31,(w>>11)&31,'pose',w&255,hex(w),getpk(p,i))
