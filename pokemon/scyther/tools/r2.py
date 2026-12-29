# map rail with lateral pokes; arg: lateral
from base import *
import time,pickle,sys
lat=float(sys.argv[1]); e=Biz('m%s'%sys.argv[2],secs=110); t=time.time(); e.step(); e.load('/srv/bz/w/k3a.State'); e.step()
R=[];S=[]; W=lambda a,v: e.ev('memory.writefloat(%d,%r,true)'%(a&0x7fffff,v))
def rec():
    c=cart(e); M=cam(e); R.append((c[2],c[0],c[1],M[:3])); S.append((e.w(0x80040CF4),c[2],[(x['p'],x['yaw'],x['path']) for x in objs(e) if x['id']==123]))
jump=float(sys.argv[3])
while e.n<100000 and time.time()-t<95:
    c=cart(e)
    if c[2]==0x800f5a78 and c[0]<.95: W(0x80366BA4,.955)
    if c[2]==0x800f5a94 and c[0]<jump: W(0x80366BA4,jump)
    if abs(c[1]-lat)>.01 : W(0x80366BA8,lat)
    e.step(); rec()
pickle.dump((R,S),open('/tmp/sy/rail%s.p'%sys.argv[2],'wb')); print(sys.argv,len(R),hex(R[-1][0]),R[-1],R[len(R)//2],flush=True); e.close()
