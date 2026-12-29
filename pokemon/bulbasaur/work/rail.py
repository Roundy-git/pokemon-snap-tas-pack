import sys; sys.path[:0]=['/srv/bb','/srv/pw/t']
from rl import *
import struct
v=float(sys.argv[1]); bits=struct.unpack('>I',struct.pack('>f',v))[0]; e=Biz('rl%d'%int(v*10+20),secs=200); e.step(); e.load('/srv/bz/w/R_b0.State'); e.c={}
L=[]; t0=time.time(); d=0
while time.time()-t0<95:
    e.ev('memory.write_u32_be(0x366BA8,%d)'%bits); e.c={}; e.step('R')
    if e.w(0x80366BAC):
        c=cart(e); L.append((c['blk'],c['p'],c['eye'],c['at'],c['T'],e.rf(0x80366BA8)))
        if not d:
            d=1; P=pokes(e,(1,)); u=P[0]['u']; print([(hex(4*k),round(e.rf(u+4*k),2)) for k in range(0,0x48) if 1<abs(e.rf(u+4*k))<5000],hex(e.w(u+4)),[hex(e.w(u+4*k)) for k in range(0,8)])
    if L and L[-1][0]>=2 and L[-1][1]>.9: break
pickle.dump(L,open('/srv/bb/rail%d.p'%int(v*10),'wb')); print(v,len(L),L[-1],L[200]); e.close()
