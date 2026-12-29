from lib import *
v=float(sys.argv[1]); tag='rail%s'%sys.argv[1]; bits=struct.unpack('>I',struct.pack('>f',v))[0]
e=Biz(tag,secs=100); e.step(); e.load('/srv/bz/w/r1R_800.State'); L=[]; n=0
while n<1500:
    e.ev('memory.write_u32_be(0x366BA8,%d)'%bits); e.step('R'); n+=1; s=st(e); L.append((s['k']+s['p'],s['T'],s['E'],s['W'],s['lat'],s['yaw']))
    if s['k']>=3: break
pickle.dump(L,open('/srv/bz/s/%s.p'%tag,'wb')); print(tag,n,L[5],L[-5]); e.close()
