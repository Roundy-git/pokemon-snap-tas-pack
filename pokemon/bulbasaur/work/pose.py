import sys; sys.path[:0]=['/srv/pw/t']
from rl import *
import struct
e=Biz('pose',secs=60); e.step(); e.load('/srv/bz/w/R_b1.State'); e.c={}
a=0x800AD4B8
for i in range(105):
    pid=e.w(a+12*i); sub=e.w(a+12*i+4); n=e.w(a+12*i+8)
    if pid in (1,0x10000) or pid>>16==1 or i<2:
        print(hex(pid),hex(sub),n)
        if pid&0xffff==1 or pid>>16==1:
            for j in range(n&0xffff if n<64 else n>>16):
                po=int(e.rf(sub+8*j)); print(j,hex(e.w(sub+8*j+4)),e.rf(sub+8*j),struct.unpack('>h',e.rd(0x800ae594+2*po,2)) )
# find SCOREPOSE table: pattern 0,1250,1300,1250,1000,1200
b=e.rd(0x800ad000,0x3000); k=b.find(struct.pack('>6h',0,1250,1300,1250,1000,1200)); print(hex(0x800ad000+k))
T=struct.unpack('>164h',b[k:k+328]); print({p:T[p] for p in range(140,164)})
open('/srv/bz/w/bbram.bin','wb').write(b''.join(bytes(e.rd(0x80000000+q,0x8000)) for q in range(0,0x400000,0x8000)))
e.close()
