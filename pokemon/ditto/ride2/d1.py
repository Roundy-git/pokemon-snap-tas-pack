from feed import *
g=G('d1',50); g.load('u1'); w=wb(open('st/w_u1.wb','rb').read()); z=w.c; print('g.z',g.z.t,round(g.z.yaw,4),'w',z.t,round(z.yaw,4),[abs(a-b) for a,b in zip(g.z.at,z.at)],[abs(a-b) for a,b in zip(g.z.eye,z.eye)],g.z.turn,z.turn,g.z.ax,z.ax)
q=cpw(w)
for i in range(4):
    n=g.step(''); 
    for _ in range(n): wstep(q,0,0,0)
    print(i,n,round(g.last,3),g.z.t,q.c.t,close(g.z,q.c),g.T(),[(k,getattr(g.z,k),getattr(q.c,k)) for k in ('pitch','ax','ay','yaw','thr','zoom') if getattr(g.z,k)!=getattr(q.c,k)],max(abs(a-b) for a,b in zip(g.z.eye,q.c.eye)))
g.e.close()
