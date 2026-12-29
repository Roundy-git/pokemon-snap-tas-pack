from rr import *
# niches: at most 3 plans that share the same opening
def key(b):
    if not b[1]: return 0
    a=b[1][0]; return round(a[0]/25),round(a[1]/.08),round(a[2]/.08)
def niche(R,n,per=1):
    c={}; L=[]
    for b in R:
        k=key(b)
        if any(abs(b[0]-l[0])<1.5 and len(b[1])==len(l[1]) for l in L): continue
        if c.get(k,0)<per: L.append(b); c[k]=c.get(k,0)+1
        if len(L)==n: break
    return L
import os; LO=int(os.environ.get('LO','0')); _m0=multi
def multi(s,p,secs,N,hot=60,seed=0): return _m0(s,p,secs,N,hot,seed,LO)
st,seed,out,mins=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]); s=load(st); pool_=[]; t0=time.time(); g=0
for f in sys.argv[5:]: pool_+=[r+(0,0,0) for r in (final(s,[(a[0],a[1],max(-.389,a[2])) for a in p[1]]) for p in pickle.load(open(f,'rb'))) if r[0]]
pool_.sort(key=lambda b:-b[0]+15*len(b[1])); n0=len(pool_); print('seeds',[round(x[0]) for x in pool_[:8]],flush=True)
while time.time()-t0<mins*60:
    m=[0,1,2,1,3,1,2,3][g%8]
    if m==0: R=multi(s,None,9,16,150,seed*1000+g*20)
    elif m==1: R=multi(s,[x[1] for x in niche(pool_,16,1)],12,16,70,seed*1000+g*20)
    elif m==3: R=multi(s,[x[1] for x in niche(pool_,4,1)],14,16,60,seed*1000+g*20)
    else: R=multi(s,[x[1] for x in niche(pool_,8,1)],30,8,60,seed*1000+g*20)
    pool_+=[r for r in R if r[0]]; g+=1; pool_.sort(key=lambda b:-b[0]+15*len(b[1])); pool_=niche(pool_,80,3); pickle.dump(pool_,open(out,'wb')); print('%.0fs'%(time.time()-t0),'mode',m,[round(r[0]) for r in R[:8]],'niches',[round(x[0]) for x in niche(pool_,10)],flush=True)
