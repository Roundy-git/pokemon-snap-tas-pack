import sys; from take2 import *
tag=sys.argv[1]; W=W3(); q=open('/tmp/%s.wb'%tag,'rb').read(); C.memmove(C.byref(W),q,C.sizeof(W)); d=pickle.load(open('ph_%s.p'%tag,'rb')); S=d['plan']['S']; g=G('ax'); 
for sh in (0,1,2):
    g.load(tag+'_x'); S2=S[:3]+[(0,0,0)]*sh+S[3:]; ZE,i,note=feed(g,W,S2[:-1],'ax'); print(sh,i,len(S2),note[-6:],[ (k,u) for k,u in enumerate(S2) if k and u!=S2[k-1]][:12])
g.load(tag+'_x'); z=W
for u in S[:34]:
    n=g.step(bn(u[0]),u[1],u[2]); print(len(g.inp),u,n,round(g.last,3),g.z.t-W.c.t)
g.e.close()
