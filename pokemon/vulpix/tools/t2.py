# symbols: which animation header is which
from b import *
e=Biz('t2',secs=60); e.step(); e.load(st('start')); e.c={}
b=e.rd(0x802D8000,0x18000)
for n,(s,f) in dict(idle=(.4,40),walk=(.8,40),run=(1.2,37),hit=(.5,15),fall=(.7,52),lie=(.5,10),get_up=(.35,45),eat=(.5,54)).items():
    k=b.find(struct.pack('>2f',s,f))
    while k>=0: print(n,hex(0x802D8000+k),[hex(x) for x in struct.unpack('>3I',b[k+8:k+20])]); k=b.find(struct.pack('>2f',s,f),k+4)
e.close()
