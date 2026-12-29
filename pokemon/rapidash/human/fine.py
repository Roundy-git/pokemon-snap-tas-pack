from hm import *
f,n=sys.argv[1],int(sys.argv[2]); r=pickle.load(open('hm_%s.p'%f,'rb'))[1][n]; T=time.time(); rng=np.random.RandomState(0); print(f,n,r['nz'],evs(r)); B=[]
for s in [x for x in r['S'] if x['k'] in (306,308,310,312,314,316,318)]:
    J=[(y,q,m) for m in (P1,P2,P3) for y in np.arange(.34,.5,.02) for q in (-.03,-.01)]; O=prun([rec(s,*j) for j in J],n=1); L=sorted(zip([o['score'] if o['same'] else 0 for o in O],J),key=lambda t:-t[0])[:4]
    for st in (.012,.008,.005): K=[(j[0]+st*rng.randn(),j[1]+st*rng.randn(),j[2]) for _,j in L for _ in range(9)]; O=prun([rec(s,*j) for j in K],n=1); L=sorted(L+list(zip([o['score'] if o['same'] else 0 for o in O],K)),key=lambda t:-t[0])[:4]
    print(f,n,'k',s['k'],L[0][0],{P1:1,P2:2,P3:3}[L[0][1][2]],np.round(L[0][1][:2],4),'%.0f'%(time.time()-T),flush=True)
