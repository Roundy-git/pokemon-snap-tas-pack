from ph import *
import glob
hi=lo=n=0
for f in sorted(glob.glob('/srv/bz/w/g[rx]*/?.ram')):
    try: b=open(f,'rb').read(); s=extract(b)
    except Exception as e: continue
    f_,own,bef,ter=run(s); F,O,B=truth(b,s); X=[(F,f_)]+list(zip(O,own))
    for a,c in X:
        A=(a!=0xfffc)&(c!=0xfffc)&(a!=0)&(abs((a>>2).astype(int)-(c>>2))<8); d=(a[A]&3).astype(int)-(c[A]&3); hi+=(d>0).sum(); lo+=(d<0).sum(); n+=A.sum()
print('dz bucket: game higher',hi,'lower',lo,'of',n)
