from ride import *
g=G('d10',60); g.load('d0'); w=ldb(open('st/d0.wb','rb').read()); L=pickle.load(open('q3.p','rb')); print(L[:30]); print(pickle.load(open('q2.p','rb'))[-12:])
for i in range(26):
    u=L[i]; n=g.step(bn(u[0]),u[1],u[2]); c=g.cart(); print(i,u,n,'last %.3f'%g.last,'m %.6f %.6f'%(g.z.m,c['m']),'cp %.4f %.4f'%(g.z.cp,c['lat']),[round(a-b,2) for a,b in zip(g.z.eye,c['eye'])],[round(a-b-(q-r),3) for a,b,q,r in zip(g.z.at,g.z.eye,c['at'],c['eye'])],'di',g.z.di,'turn',g.z.turn,'thr',g.z.thr,c['shs'])
g.e.close()
