from lib import *
import sys; sys.path.insert(0,'/srv/bz'); from biz import Biz
from t1 import *
e=Biz('dr%s'%sys.argv[2],secs=50); e.step(); e.load(sys.argv[1]); e.c={}; e.step()
print('T',e.w(0x80040cf4),'m',e.rf(M),hex(e.w(M+8)),'idx',e.w(e.w(M+8)))
b=b''
for a in range(0x80000000,0x80400000,0x8000):
    b+=bytes(e.rd(a,0x8000))
open('/srv/bz/w/ram_%s.bin'%sys.argv[2],'wb').write(b); print(len(b)); e.close()
