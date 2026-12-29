from ride import *
g=G('d6',60)
for a in (0,1):
    g.load('k0'); w=ldb(open('st/k0.wb','rb').read()); print('w',w.c.m,w.c.t,w.c.pitch,w.c.eye[:],w.c.cp,w.c.dash,'z',g.z.m,g.z.t,g.z.pitch,g.z.eye[:],g.z.cp,g.z.dash,'g',g.cart(),g.up)
    if a: 
        for f in g.z._fields_:
            x,y=getattr(w.c,f[0]),getattr(g.z,f[0])
            if bytes(memoryview(x) if hasattr(x,'_length_') else b'')!=bytes(memoryview(y) if hasattr(y,'_length_') else b'') or (not hasattr(x,'_length_') and x!=y): print(f[0],x if not hasattr(x,'_length_') else '',y if not hasattr(y,'_length_') else '')
    L,_=lst(w,[(1,23,-78,78,16384,0,0)])
    for i in range(5):
        u=L[i]; n=g.step(bn(u[0]),u[1],u[2]); c=g.cart(); print(i,u,n,g.last,g.z.m,c['m'],g.z.cp,c['lat'],[p-q for p,q in zip(g.z.eye,c['eye'])],g.z.turn,g.z.di)
g.e.close()
