from ev import *; import time,sys
from idx import *
k0,k1=map(int,sys.argv[1:3]); hold=4096 if sys.argv[3]=='R' else 0; t0=time.time(); A=[]
P={'F':[],'S':[[3.5085,10,3,256]],'B':[[3.5085,10,3,256],[3.5085,50,3,256]]}
K=[(k,d) for k in range(k0,k1) for d in sys.argv[4]]
W=(202,395) if hold else (605,1090)
for k,d in K: A.append(dict(tag='k%s%s%d'%(sys.argv[3],d,k),hold=hold,seed=adv(1,k),i0=k,mp=P[d],blkend=6))
R=many(A); out=[]
for (k,d),(L,ev) in zip(K,R):
    b,r=summ(L,ev)
    if 5 not in b: print(k,d,b); continue
    o=max(best(r,b[5][0],*W)); out.append((k,d,b,r,o))
    print(k,d,b[4],b[5],[round(q) for q in o],'<<<' if o[0]>3420 else '',flush=True)
pickle.dump(out,open('/srv/lp/sw4_%s%d.p'%(sys.argv[3]+sys.argv[4],k0),'wb')); print(round(time.time()-t0))
