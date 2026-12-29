from B import *
import pickle,time
from sq9 import seqof
w=int(sys.argv[1]); PL=[(42,90),(43,89),(47,86),(42,92),(50,90),(40,83),(46,82),(48,83),(43,94),(50,91),(51,86),(42,91),(43,91),(45,88),(44,90),(46,87)][w::4]; e=Biz('t11_%d'%w,secs=112); e.step(); R={}; t0=time.time()
for P,rs in PL:
    if time.time()-t0>85: break
    e.load('/srv/bz/w/M8000.State'); q=seqof(P,rs); base=68+P-1+1; log=[]; x1=None
    for i in range(base+1200):
        x=q[i] if i<base else ('R' if i-base>=rs else '',0,0)
        e.step(*x)
        if i>base+rs+100:
            c=cart(e); full=x1 is None or i>x1+300
            s={k:v for k,v in stars(e).items() if k[0]==121} if (x1 is None or len(log)<330) else {}
            log.append((i,c,s))
            if x1 is None and s.get((121,1),{}).get('fl')==0: x1=i; T1=c['T']
            if x1 and c['T']>=T1+325: break
    R[P,rs]=log; pickle.dump(R,open('t11_%d.p'%w,'wb'))
e.close()
