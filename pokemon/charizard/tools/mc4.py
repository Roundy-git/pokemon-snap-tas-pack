from rail import *; import time
from collections import Counter,defaultdict
rng=np.random.default_rng(4); N=2400
K1=[];P=[]
for i in range(N):
    f=rng.uniform(1034,1056); t=rng.uniform(35.5,38) if i%4 else rng.uniform(80,84); dx=rng.uniform(-3,3); dy=rng.uniform(-.6,.9)
    p,d=photo(f,dx,dy,t); K1.append((f,d,t,dx,dy)); P.append(p)
if __name__=='__main__':
    t0=time.time(); r=prun(P); pickle.dump((K1,r),open('/tmp/w/mc4.p','wb')); S=np.array([o['score'] for o in r]); k=np.array(K1)
    print(time.time()-t0, Counter(S.tolist()).most_common(14))
    for j,n,b in((1,'dist',np.arange(1120,1460,30)),(2,'t',np.r_[np.arange(35.5,38.1,.5),np.arange(80,85)]),(3,'dx',np.arange(-4,4.1,1)),(4,'dy',np.arange(-3,3.1,.5))):
        for a,c in zip(b[:-1],b[1:]):
            m=(k[:,j]>=a)&(k[:,j]<c)
            if m.sum()>5: print(n,round(a,1),m.sum(),'>=4480: %.3f'%(S[m]>=4480).mean(),'4500: %.4f'%(S[m]>=4500).mean())
    for i in np.where(S>=4500)[0]: print(np.round(k[i],2),r[i]['px'][0],r[i]['clr'][0],r[i]['tot'][0])
