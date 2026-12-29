from cmp import *; from sr import steps
import sys
n,f,k,tag=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
if len(sys.argv)>5: rows,w=run(n,tag); pickle.dump(rows,open('cmp_%s.p'%tag,'wb'))
rows=pickle.load(open('cmp_%s.p'%tag,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0
r=pickle.load(open(f,'rb')); r=r[k] if isinstance(r,list) else r; L,_=steps(w,r[1],r[2],r[3]); z=cpw(w); S=[]
for u in L: wstep(z,*u); S.append(cpw(z))
t0=w.c.t; pg=ps=None
E=[]
for i,z in enumerate(S):
    of=OFFW[z.c.blk]; k=[(v.an,) for v in z.v]
    if k!=ps: E.append((i+1,'sim ',[(round(v.x+of[0]-500,1),round(v.z+of[1]-4000,1),round(v.yaw,2),v.an,round(v.at,1)) for v in z.v]))
    ps=k
for t,l,q,it_ in rows:
    k=[(x[3],) for x in q]
    if k!=pg and l<.02: E.append((t-t0,'game',q,[(i[0],i[1],i[2][0]-500,i[2][2]-4000) for i in it_]))
    pg=k if l<.02 else pg
for e in sorted(E,key=lambda e:e[:2]): print(*e)
