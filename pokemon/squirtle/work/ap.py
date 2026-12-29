import evq
from qaim import *
w=ldb(open('st/j0.wb','rb').read()); w.nrand=0
for R in (0.01,9.,12.,15.):
    evq.APR=R
    for f in ('aimq_j01.p',):
        D=pickle.load(open(f,'rb')); H=runs(w,D['S']); T=D['T']; print(R,[(h.c.t,(r:=sc(h)).total,list(r.clr)[:4],list(r.tot)[:4]) for h in (H[T-3],H[T-2],H[T-1],H[T])])
