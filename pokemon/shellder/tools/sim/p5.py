import struct,sys,os
sys.path.insert(0,'/tmp/slq')
d=open('/tmp/sh/ram2.bin','rb').read(); W=lambda a:struct.unpack('>I',d[a&0x7fffff:(a&0x7fffff)+4])[0]; F=lambda a:struct.unpack('>f',d[a&0x7fffff:(a&0x7fffff)+4])[0]
for n,a in(('S1',0x80141d98),('S2',0x80141e8c),('L1',0x8014285c),('L2',0x80142974),('L3',0x80142a8c),('AUTO',0x80142b38),('L4',0x80142fa8)):
    N=W(a)&0xffff; pt=W(a+8); print(n,'type',W(a)>>24,'n',N,'dur',round(F(a+12),3),'steps ~',round(F(a+12)*30/2*1.0,1),[[round(F(pt+12*i+4*k)*100) for k in range(3)] for i in range(N)][:9])
