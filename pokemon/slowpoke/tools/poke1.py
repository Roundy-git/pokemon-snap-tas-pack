from lib import *
import sys,struct; sys.path.insert(0,'/srv/bz'); from biz import Biz
from t1 import *
import ctypes as C
d=int(sys.argv[1])
L=C.CDLL('./path.so'); L.uni.restype=C.c_float; L.uni.argtypes=[C.c_uint32,C.c_float,C.c_int]
b=open('/srv/bz/w/ram_volc.bin','rb').read(); buf=C.create_string_buffer(b,len(b)); L.setram(buf); ERR=C.c_int.in_dll(L,'ERR')
f32=lambda x: struct.unpack('f',struct.pack('f',x))[0]
D=0x8010646c; good=[]
for k in range(-1200,1200):
    m=f32(0.465412+k*3e-8); L.uni(D,m,0)
    if ERR.value==1: good.append(m)
tgt=good[len(good)//2]
e=Biz('pk%d'%d,secs=55); e.step(); F=lambda a:[round(e.rf(a+4*i),1) for i in range(3)]
e.load('/srv/bz/w/vk2.State'); e.c={}; n0=[o for o,_ in items(e)]; v=None; tr=[]
def pk(x): e.ev("memory.write_u32_be(0x%x,%d); return 1"%(M&0x7fffff,struct.unpack('>I',struct.pack('>f',x))[0])); e.c={}
pk(f32(tgt-12*.0027))
for i in range(170):
    if i==11: s=e.rf(M+0x24); pk(f32(tgt-s))
    e.step('A' if i in(10+d,11+d) else '')
    if 8<=i<=16 and d==0: print(i,'m',e.rf(M),e.rf(M)-tgt,'pvel',F(0x80382ca0),'pos',F(0x80382c94))
    it=[(o,p) for o,p in items(e) if o not in n0]
    if it:
        o,p=it[0]; u=e.w(o+0x58); W=st(e)['W']; fl=e.rd(u,4)
        if v is None: v=[e.rf(u+8+4*q) for q in range(3)]; g=[p[q]+W[q] for q in range(3)]; iv=i
        a=[p[q]+W[q] for q in range(3)]
        if fl[3]&2 or fl[1]!=1: break
    elif v: break
print('d',d,'item seen at',iv,'speed',round(math.dist(v,(0,0,0)),1),[round(q) for q in v],'landed',round(math.hypot(a[0]-g[0],a[2]-g[2])),'after',i-iv,'windows',len(good))
e.close()
