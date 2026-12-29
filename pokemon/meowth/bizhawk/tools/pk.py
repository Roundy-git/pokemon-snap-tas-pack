import sys; sys.argv=['x','9','0','/tmp/bk/aims_2.p']
exec(open('/tmp/bk/latev.py').read().split("rnd=lambda")[0])
import random
res={}
for h in {b[1]:b for b in sorted([h for h in Hs if h[0]>=4520])}.values():
    j=h[2]; p,E,y0,p0,T=B[j]; at,_=aim_px(E,T,h[3],h[4]); y,q=tr.view((*E,*at)); a0=(y-y0)/-.0003125; c0=(q-p0)/.0001875
    L=[(j,a0+random.gauss(0,.35),c0+random.gauss(0,.5)) for _ in range(850)]+[(j,a0,c0)]
    R=prun([pho(x) for x in L]); g=[x for x,s in zip(L,R) if s['score']>=4520]; print(ST[j][:2],'centre %.3f %.3f'%(a0,c0),len(g),'of',len(L),'a %.2f..%.2f c %.2f..%.2f'%(min(x[1] for x in g),max(x[1] for x in g),min(x[2] for x in g),max(x[2] for x in g)) if g else '')
    res[ST[j][:2]]=[(x[1:],s['score']) for x,s in zip(L,R)]
pickle.dump(res,open('/tmp/bk/pk.p','wb'))
