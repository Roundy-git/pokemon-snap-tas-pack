from ef import *; import collections
random.seed(3); g=random.gauss
def smp(n,sx,sa,sy,sp,sT=3,mx=0.):
    o=[]
    for _ in range(n):
        dx=round(g(mx,sx)); par=random.choice([0,.8]); da=round(g(0,sa)); m=.6163+.0021*dx+.0008*da; ta=round((220.8+par+1.6*da+1.6*round(g(0,sT)))/.8)*.8
        o.append((m,1.,-1.4585+g(0,sy),-.028+g(0,sp),min(269.6,ta),round(135.2+par+1.6*da,1)))
    return o
C=[('sharp: frames right 1 px aim',500,0,0,.002,.004,1),('good: dash +-1, photo +-0.5',700,1,.5,.003,.008,3),('ok: dash +-2, photo +-1',700,2,1,.004,.01,4)]
P=[];K=[]
for n,N,*r in C:
    s=smp(N,*r); P+=s; K+=[n]*N
r=prun([photo(*p) for p in P])
for n,*_ in C:
    v=[x['score'] for x,k in zip(r,K) if k==n]; print(n,len(v),{t:round(100*sum(q>=t for q in v)/len(v),1) for t in(5100,5200,5210,5220,5230,5240,5250)})
