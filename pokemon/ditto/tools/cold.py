import sys; A=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'/srv/sim')
from lu import *
i0=int(A[0]); o=sum([pickle.load(open(f'lu_{i}.p','rb')) for i in A[1:]],[]); o.sort(key=lambda q:q[0][0]); t0=time.time(); R=[]
for b in o[i0::4]:
    if time.time()-t0>50 or b[0][0]>8: break
    ap=sorted(b[1]); lg,h=sim(ap,T=int(ap[-1][0])+460); c=proxy(lg); r=photo(lg,c[1],c[2],n=4,spread=4); R.append((r[0],ap))
pickle.dump(R,open(f'cold_{i0}.p','wb')); print(sorted([q[0] for q in R])[::-1])
