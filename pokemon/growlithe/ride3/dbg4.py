from feed import *
import feed as F
n,f=sys.argv[1:3]; r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,r[1][:1]); ZS=[cpw(w)]
for u in L: q=cpw(ZS[-1]); wstep(q,*u); ZS.append(q)
print(r[1][0],len(L),[(i,u) for i,u in enumerate(L) if i==0 or u!=L[i-1]])
g=G('d4',50); g.load(n); ZE,i,note=feed(g,w,L[:76],'d4',20); print(i,note)
for k in range(76,96):
    u=L[min(k,len(L)-1)]; m=g.step(bn(u[0]),u[1],u[2]); t=g.z.t; zz=[q for q in ZS if q.c.t==t]; c=g.z
    print(k,u,'n',m,round(g.last,3),'t',t-w.c.t,'thr',c.thr,'yaw',round(c.yaw,3),'ax',round(c.ax,2),round(c.ay,2),'| sim',[(q.c.thr,round(q.c.yaw,3),round(q.c.ax,2),round(q.c.ay,2)) for q in zz])
g.e.close()
