from ctl import *
e=Biz('z0')
for _ in range(10): e.step()
e.load('/srv/bz/w/c1s.State'); e.step()
import subprocess
a=int(sys.argv[1],16)
L=drive(e,[(3056,'C_Right')],3162); o=e.w(a); S=st(e); print(hex(o))
b=e.rd(o,0x80); print(['%.1f'%v if abs(v)<1e5 else 'x' for v in struct.unpack('>32f',b)]); 
q=struct.unpack('>32I',b)
for i,v in enumerate(q):
    if v>>24==0x80: print(i,hex(v),['%.1f'%z if abs(z)<1e5 else 'x' for z in struct.unpack('>8f',e.rd(v,32))])
print(S); e.close()
