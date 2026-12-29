from ride import *
g=G('d5',60); g.load('b1'); w=world(g.z)
L,_=lst(w,[(1,0,0,0,0,1,60),(2,0,0,0,0,1,95),(0,0,0,0,0,1,110),(1,23,-78,78,16384,0,0)],30); p=0
for i,u in enumerate(L):
    n=g.step(bn(u[0]),u[1],u[2]); c=g.cart()
    if g.last>.0004: print(i,u,n,'last %.4f'%g.last,'m %.5f %.5f'%(g.z.m,c['m']),'cp %.4f %.4f'%(g.z.cp,c['lat']),[round(a-b,2) for a,b in zip(g.z.eye,c['eye'])],[round(a-b-(q-r),3) for a,b,q,r in zip(g.z.at,g.z.eye,c['at'],c['eye'])],'T',c['T'],len(g.H))
g.e.close()
