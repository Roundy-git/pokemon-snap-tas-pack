from feed import *
n,f,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4]); g=G('it'+n,50); g.load(n); of=OFFW[5]; k=0; t0=g.z.t; H=[[]]; q=cpw(w)
for u in L[:b+3]: wstep(q,*u); H.append([(i.state,round(i.rest,1),[round(p,1) for p in i.pos]) for i in q.it if i.state==1 or (i.state==2 and (i.rest<8 or i.rest>=1000))])
while k<b:
    u=L[k]; m=g.step(bn(u[0]),*u[1:]); k=g.z.t-t0
    if k>=a: print(k,m,'game',[(t['st'],round(t['rest'],1),[round(p-c,1) for p,c in zip(t['p'],(of[0],0,of[1]))]) for t in g.items() if t['st']==1 or t['rest']<8],'sim',H[k])
g.e.close()
