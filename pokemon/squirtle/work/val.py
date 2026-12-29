# check the fixed photo score against every real photo we have
from qaim import *
import glob,os
ST={'j01':'j0','j05':'j0','i01':'i0','i02':'i0'}
for f in sorted(glob.glob('aimq_*.p')):
    t=f[5:-2]; g=glob.glob('ph_%s_*.p'%t)
    try:
        D=pickle.load(open(f,'rb')); st=ST.get(t) or next(q for q in (t[:-1],t) if os.path.exists('st/%s.wb'%q))
        w=ldb(open('st/%s.wb'%st,'rb').read()); w.nrand=0; H=runs(w,D['S']); T=D['T']
        print(t,'real',g,'sim',[(h.c.t,(r:=sc(h)).total,list(r.clr)[:4]) for h in (H[T-3],H[T-2],H[T-1])],flush=True)
    except Exception as e: print(t,g,'ERR',repr(e)[:150],flush=True)
