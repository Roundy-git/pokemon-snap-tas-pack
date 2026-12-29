from feed import *
n,f,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4]); g=G('rw'+n,50); g.load(n); of=OFFW[5]; k=0; t0=g.z.t; q=cpw(w); H=[cpw(w)]
for u in L[:b+3]: wstep(q,*u); H.append(cpw(q))
while k<b:
    u=L[k]; m=g.step(bn(u[0]),*u[1:]); k=g.z.t-t0
    if k>=a: 
        A=mons3(g); V=sorted(H[k].v,key=lambda v:v.seq); print(k,m,' | '.join('%s %.1f (%.1f %.1f) %.2f %x / %.1f (%.1f %.1f) %.2f %s%d t%d'%(AK[x['an']],x['at'],x['x']-of[0],x['z']-of[1],x['yaw'],x['tg'],v.at,v.x,v.z,v.yaw,SN[v.st],v.turn,v.tg) for x,v in zip(A,V)))
g.e.close(); print([(H[a].id[i],q.kind,q.state,[round(p) for p in q.pos]) for i,q in enumerate(H[a].it) if q.state])
