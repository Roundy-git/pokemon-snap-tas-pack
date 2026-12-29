from feed import *
import feed as FF
r=pickle.load(open('ex.p','rb')); w=wb(open('st/w_d0.wb','rb').read()); w.nrand=0; L,z=steps(w,*r[1:]); ZS=[cpw(w)]
for u in L: q=cpw(ZS[-1]); wstep(q,*u); ZS.append(q)
g=G('d3',60); g.load('d0'); _,j,_=feed(g,w,L[:120],'d3',40); print(j)
for k in range(120,165):
    n=g.step(bn(L[k][0]),*L[k][1:]); t=g.z.t; zz=[q for q in ZS if q.c.t==t][0]
    print(k,n,round(g.last,3),L[k],[(i['id'],i['st'],[round(a-b) for a,b in zip(i['p'],(-10000,0,3000))]) for i in g.items()],'sim',[(q.kind,q.state,[round(v) for v in q.pos]) for q in zz.it if q.state],[(p[4],q[4]) for p,q in zip(dsc(zz),gsc(g))])
g.e.close()
