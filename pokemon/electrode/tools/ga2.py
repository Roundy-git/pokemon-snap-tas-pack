from ef import *; import time
sd=int(sys.argv[1]); TL=float(sys.argv[2]); tagm=sys.argv[3]; random.seed(sd); np.random.seed(sd); t0=time.time(); g=random.gauss
BK=[(0,40),(40,90),(90,127),(127,150),(150,190),(190,230),(230,269.6)]; best=[]; n=0
TD=[round(.8*i,1) for i in range(160,178)]
while time.time()-t0<TL:
    b=BK[(sd+len(best))%len(BK)]; pop=[]
    for _ in range(300):
        m=random.uniform(.45,.75); c=random.uniform(.4,1); E=eye(m,c); a=math.atan2(-16-E[0],1133-E[2]); d=math.atan2(-623-E[0],885-E[2])
        q=(m,c,(a+d)/2+g(0,.08),random.uniform(-.1,.1),random.uniform(*b),random.choice(TD)); r=f1(q); pop.append((r[0]*.7+r[1]*.3,r[0],q)); n+=1
    pop.sort(key=lambda x:-x[0]); pop=pop[:60]; 
    for it in range(4500):
        q=list(pop[int(60*random.random()**2)][2]); s=10**random.uniform(-2.5,0)
        q[0]=min(.78,max(.4,q[0]+g(0,.03*s))); q[1]=min(1,max(0,q[1]+g(0,.1*s))); q[2]+=g(0,.04*s); q[3]=min(.15,max(-.3,q[3]+g(0,.04*s)))
        if random.random()<.5: q[4]=min(b[1],max(b[0],q[4]+g(0,10*s)))
        q[4]=round(q[4]/.8)*.8
        if random.random()<.25: q[5]=random.choice(TD)
        r=f1(q); n+=1; v=r[0]*.7+r[1]*.3
        if v>pop[-1][0]: pop[-1]=(v,r[0],tuple(q)); pop.sort(key=lambda x:-x[0])
    best.append((b,pop[:20]))
pickle.dump(best,open('/tmp/w/gb%s_%d.p'%(tagm,sd),'wb')); print(n)
