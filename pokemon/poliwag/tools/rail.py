from rl import *
v=float(sys.argv[1]); tag='rl%d'%int(v*10); e=Biz(tag,movie='/srv/bz/w/pw.bk2',secs=200); e.step(); e.load('/srv/bz/w/pw_1400.State'); bits=struct.unpack('>I',struct.pack('>f',v))[0] if 0 else None
import struct
bits=struct.unpack('>I',struct.pack('>f',v))[0]; L=[]; t0=time.time()
while time.time()-t0<75:
    e.ev('memory.write_u32_be(0x366BA8,%d)'%bits); e.step('R')
    if e.w(0x80366BAC): c=cart(e); L.append((c['blk'],c['p'],c['eye'],c['at'],c['T']))
    if L and L[-1][0]>=2 and L[-1][1]>.4: break
pickle.dump(L,open('rail%d.p'%int(v*10),'wb')); print(len(L),L[-1]); e.close()
