# seeds from top5; climb on D clear*completeness with A full; keep distinct best for the real scorer
from ef import *; import time
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd*77+5); t0=time.time(); g=random.gauss
o=pickle.load(open('/tmp/w/'+sys.argv[3],'rb')); S=[x[2] for q,x in o if q['score']>=5250]; random.shuffle(S); S=S[:120]
def fit(r):
    R=r[3]; a,d=R[0],R[1]
    if not r[0] or r[2]!=0: return -1e9
    return 2000*a[2]*a[1]+ (d[0]*d[1] if d[0]<768 else 768)*1.047
pop=[(fit(f1(q)),q) for q in S]; pop.sort(key=lambda x:-x[0]); H={}; n=0
while time.time()-t0<TL:
    q=list(pop[int(len(pop)*random.random()**1.5)][1]); s=10**random.uniform(-2.5,.3)
    q[0]+=g(0,.003*s); q[1]=min(1,max(0,q[1]+g(0,.05*s))); q[2]+=g(0,.01*s); q[3]+=g(0,.02*s)
    if random.random()<.4: q[4]=min(269.6,max(180,q[4]+g(0,8*s)))
    q[4]=round(q[4]/.8)*.8
    if random.random()<.2: q[5]=random.choice([134.4,135.2,136.,136.8])
    q=tuple(q); r=f1(q); v=fit(r); n+=1
    if v>pop[len(pop)//2][0]-3: H[q]=v
    if v>pop[-1][0]: pop[-1]=(v,q); pop.sort(key=lambda x:-x[0])
h=sorted(H.items(),key=lambda x:-x[1]); pickle.dump(h[:200]+random.sample(h,min(500,len(h))),open('/tmp/w/h6_%d.p'%sd,'wb')); print(n,len(h),h[0],h[200][1])
