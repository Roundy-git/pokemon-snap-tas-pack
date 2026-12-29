# seeds from top5; climb on D clear*completeness with A full; keep distinct best for the real scorer
from ef import *; import time
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd*77+5); t0=time.time(); g=random.gauss
o=pickle.load(open('/tmp/w/'+sys.argv[3],'rb')); S=[x[2] for q,x in o if q['score']>=5250]; random.shuffle(S); S=S[:120]
def fit(r):
    R=r[3]; a,d=R[0],R[1]
    if not r[0] or r[2]!=0: return -1e9
    return 2000*a[2]*a[1]+ (d[0]*d[1] if d[0]<768 else 768)*1.047

H={}; n=0; BS=[(176+3.2*i,176+3.2*i+3.2) for i in range(30)][sd-1::4]; per=TL/len(BS); OUT=[]
for lo,hi in BS:
    t1=time.time(); pop=[]
    for q in S:
        for td in(135.2,136.):
            q2=(q[0]+g(0,.002),min(1,max(.6,q[1]+g(0,.05))),q[2]+g(0,.01),q[3]+g(0,.02),round(random.uniform(lo,min(hi,269))/.8)*.8,td); pop.append((fit(f1(q2)),q2))
    pop.sort(key=lambda x:-x[0]); pop=pop[:60]; H={}
    while time.time()-t1<per:
        q=list(pop[int(60*random.random()**1.5)][1]); s=10**random.uniform(-2.5,.3)
        dm=g(0,.004*s); dc=g(0,.08*s); q[0]+=dm; q[1]=min(1,max(0,q[1]+dc)); q[2]+=g(0,.01*s)-.27*dc*(random.random()<.6); q[3]+=g(0,.02*s)
        q[4]=round(min(hi,269,max(lo,q[4]+g(0,2)))/.8)*.8
        if random.random()<.1: q[5]=random.choice([134.4,135.2,136.,136.8])
        q=tuple(q); r=f1(q); v=fit(r); n+=1
        if v>pop[20][0]-2: H[q]=v
        if v>pop[-1][0]: pop[-1]=(v,q); pop.sort(key=lambda x:-x[0])
    h=sorted(H.items(),key=lambda x:-x[1]); OUT+=h[:50]+random.sample(h,min(40,len(h))); print(round(lo,1),round(h[0][1],1),[round(z,4) for z in h[0][0]],flush=True)
pickle.dump(OUT,open('/tmp/w/h6_%d.p'%sd,'wb')); print(n)
