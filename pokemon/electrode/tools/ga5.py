from ef import *; import time
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd*31+7); t0=time.time(); g=random.gauss; HI=[]; n=0; k=sd
TD=[133.6,134.4,135.2,136.,136.8,137.6]; BB=[(195,215),(215,235),(235,250),(250,262),(258,269.6)]
while time.time()-t0<TL:
    k+=1; b=BB[k%5]; pop=[]
    for _ in range(400):
        m=random.uniform(.57,.66); c=random.uniform(.6,1); E=eye(m,c); a=math.atan2(-16-E[0],1133-E[2]); d=math.atan2(-623-E[0],885-E[2])
        q=(m,c,(a+d)/2+g(0,.05),random.uniform(-.1,.1),random.uniform(*b),random.choice(TD)); r=f1(q); pop.append((r[0]*.5+r[1]*.5,r[0],q)); n+=1
    pop.sort(key=lambda x:-x[0]); pop=pop[:80]
    for it in range(12000):
        q=list(pop[int(80*random.random()**2)][2]); s=10**random.uniform(-3,0)
        q[0]=min(.7,max(.5,q[0]+g(0,.02*s))); q[1]=min(1,max(0,q[1]+g(0,.15*s))); q[2]+=g(0,.04*s); q[3]=min(.2,max(-.3,q[3]+g(0,.05*s)))
        if random.random()<.5: q[4]=min(b[1],max(b[0],q[4]+g(0,8*s)))
        q[4]=round(q[4]/.8)*.8
        if random.random()<.15: q[5]=random.choice(TD)
        r=f1(q); n+=1; v=r[0]*.5+r[1]*.5
        if r[0]>=5240: HI.append((r[0],r[1],tuple(q)))
        if v>pop[-1][0]: pop[-1]=(v,r[0],tuple(q)); pop.sort(key=lambda x:-x[0])
pickle.dump(HI,open('/tmp/w/hi%d.p'%sd,'wb')); print(n,len(HI))
