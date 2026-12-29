import sys,pickle; from take2 import *
for st_,f in (('N1','zb1.p'),('N2','z1.p')):
    d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); w.nrand=0; L,zs=lst(w,d['acts'],d['S']); z=cpw(w); print(st_,[(w.it[x].kind,w.it[x].state,[round(c) for c in w.it[x].pos]) for x in range(8) if w.it[x].state])
    for k,u in enumerate(L):
        a=[(v.st) for v in z.v]; wstep(z,*u); c=[v.cmd for v in z.v]; b=[v.st for v in z.v]
        if any(c): print(k+1,'cmd',c,'src',[v.csrc for v in z.v],'st',[SN[x] for x in b])
        if a!=b: print(k+1,'state',[SN[x] for x in b])
