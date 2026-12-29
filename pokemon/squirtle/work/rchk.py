from qaim import *
w=ldb(open('st/j0.wb','rb').read()); w.nrand=0
for f in ('aimq_j01.p','aimq_j05.p'):
    D=pickle.load(open(f,'rb')); H=runs(w,D['S']); T=D['T']; print([(h.c.t,sc(h).total,list(sc(h).clr)[:4]) for h in H[T-6:T+4]])
