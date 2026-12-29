# trace.py state plan nsteps : play inputs one after the other, print where the game and the simulator part
from feed import *
n,f,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,*r[1:4]); ZS={w.c.t:cpw(w)}; q=cpw(w)
for u in L: wstep(q,*u); ZS[q.c.t]=cpw(q)
g=G('tr',55); g.load(n); of=OFFW[5]; k=0
while k<min(N,len(L)):
    u=L[k]; m=g.step(bn(u[0]),*u[1:]); k+=m
    if m!=1: continue
    z=ZS.get(g.z.t); 
    if z is None: break
    b=ZS.get(g.z.t-1); Mg=mons3(g); V=lambda z:sorted(z.v,key=lambda v:v.seq); lag=sum(abs(v.at-a['at'])<.01 for v,a in zip(V(b),Mg))>sum(abs(v.at-a['at'])<.01 for v,a in zip(V(z),Mg)) if b else 0
    zz=b if lag else z; o=[(AK[a['an']],v.an,round(a['at']-v.at,1),round(v.at,1),round(a['x']-of[0]-v.x,1),round(a['z']-of[1]-v.z,1)) for v,a in zip(V(zz),Mg)]
    it_=[(t['st'],[round(p-c,1) for p,c in zip(t['p'],(of[0],0,of[1]))]) for t in g.items() if t['st']==1]; s=[(q.state,[round(p,1) for p in q.pos]) for q in zz.it if q.state==1]
    print(k,int(bool(lag)),o,it_,s)
g.e.close()
