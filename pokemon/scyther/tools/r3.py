from base import *
import time,pickle,sys
lat=float(sys.argv[1]); e=Biz('m%s'%sys.argv[2],secs=112); t=time.time(); e.step(); e.load('/srv/bz/w/k3a.State'); e.step()
R=[]; W=lambda a,v: e.ev('memory.writefloat(%d,%r,true)'%(a&0x7fffff,v)); last=None
while time.time()-t<97:
    c=cart(e)
    if c[2]==0x800f5a78 and c[0]<.95: W(0x80366BA4,.955)
    if c[2]==0x800f5a94 and c[0]<.95: W(0x80366BA4,.955)
    if c[2]==0x800f5ab0 and c[0]<.36: W(0x80366BA4,.36)
    if abs(c[1]-lat)>.01 : W(0x80366BA8,lat)
    e.step(); c=cart(e); M=cam(e); R.append((c[2],c[0],c[1],M[:3],[(x['p'],x['yaw'],x['path']) for x in objs(e) if x['id']==123]))
    if c[2]!=last: print(e.n,hex(c[2]),c[0],M[:3],R[-1][4],flush=True); last=c[2]
    if e.n==1100: e.shot('/srv/bz/w/m%s.png'%sys.argv[2])
pickle.dump(R,open('/tmp/sy/railb%s.p'%sys.argv[2],'wb')); print(R[-1]); e.close()
