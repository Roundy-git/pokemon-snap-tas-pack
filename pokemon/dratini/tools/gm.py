from g import *; import pickle
e=Biz('z1')
for _ in range(10): e.step()
e.load('/srv/bz/w/c1s.State'); e.step()
open('/srv/me/ram.bin','wb').write(b''.join(e.rd(0x80000000+i,0x8000) for i in range(0,0x400000,0x8000))); print(st(e)); e.close()
