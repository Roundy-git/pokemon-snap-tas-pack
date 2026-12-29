from take2 import *
st,k=sys.argv[1],int(sys.argv[2]); W=W3(); q=open('/tmp/%s.wb'%st,'rb').read(); C.memmove(C.byref(W),q,C.sizeof(W)); v=pickle.load(open('/tmp/%s.p'%st,'rb')); print(v)
R=list(v[1][1:]); a=R[0]; R[0]=a[:6]+(max(0,a[6]-8),); L,_=lst(W,R[:1],[(0,0,0)]*8); g=G('dbg'); g.load(st)
print([(k,hex(L[k][0]),L[k][1:]) for k in range(1,len(L)) if L[k]!=L[k-1]])
ZE,i,note=feed(g,W,L,'dbg',40); print(i,len(L),note[:12],'...',note[-8:])
g.load(st); z=W; t0=g.z.t
for j,u in enumerate(L):
    n=g.step(bn(u[0]),u[1],u[2]); kk=g.z.t-t0
    if j>=k-6 and j<k+8: print(j,u,n,round(g.last,3),kk,len(g.H),[close(h,ZE[h.t-t0].c) for h in g.H])
g.e.close()
