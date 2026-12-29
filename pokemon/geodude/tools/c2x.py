import sys; A=sys.argv[:]; sys.argv=[A[0],'0','[]','b10']
from c1 import *
import c1
k=int(A[1]); e=Biz('c2%d'%k,secs=100); e.step(); out=[]; t0=time.time(); seen=set()
for f,i,X,Y in eval(A[2]):
    c1.D=pickle.load(open('/srv/bz/j/%s.p'%f,'rb')); o=c1.D[i][1]
    for s in range(12):
        if time.time()-t0>70: break
        lg,q=edit(i,X,Y,s)
        if tuple(lg) in seen: continue
        seen.add(tuple(lg)); e.load('/srv/bz/w/S2.State'); e.c={}; e.log=[]; [e.step(*l) for l in lg]
        r=e.rd(0x800B0598,0x3a0*3); p=photo_info(r); out.append((p,lg,r[:0x3a0],(f,i,X,Y,s,round((p['yaw']-o['yaw'])/.0003136,2),round((p['pit']-o['pit'])/.0001875,2))))
pickle.dump(out,open('/srv/bz/j/c2%d.p'%k,'wb')); e.close()
