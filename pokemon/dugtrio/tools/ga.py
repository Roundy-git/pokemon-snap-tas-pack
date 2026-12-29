from fast import *; import time,json
sd=int(sys.argv[1]); TL=float(sys.argv[2]); A=json.loads(sys.argv[3]); random.seed(sd); MT=A.get('mt',[3.45,4.7]); AN=A.get('an',[0,1,3]); N={a:len(ANK[a]) for a in ANK}; IX=A.get('ix')
P=D[:,[0,2]]; SG=(.008,.05,.04,.03)
def rnd():
    while 1:
        mt=random.uniform(*MT); cp=random.random(); E=eye(mt,cp); k=random.randrange(3) if 'k' not in A else A['k']; d=math.hypot(P[k][0]-E[0],P[k][1]-E[2])
        if 150<d<650: an=random.choice(AN); return (mt,cp,math.atan2(P[k][0]-E[0],P[k][1]-E[2])+random.uniform(-.28,.28),math.atan2(480-E[1],d)+random.uniform(-.2,.15),an,random.randrange(*IX) if IX else random.randrange(N[an]))
def fit(p): s,sm,o=fs(p); return (.3*s+.7*sm if s else 0,s,p,o)
def mut(p):
    s=10**random.uniform(-2.5,0); q=[x+random.gauss(0,g*s) if random.random()<.6 else x for x,g in zip(p,SG)]; q[1]=min(1,max(0,q[1])); q[0]=min(MT[1],max(MT[0],q[0]))
    i=p[5]+(random.randint(-3,3) if random.random()<.4 else 0); return tuple(q)+(p[4],min((IX[1] if IX else N[p[4]])-1,max(IX[0] if IX else 0,i)))
t0=time.time(); pop=[fit(rnd()) for _ in range(A.get('init',6000))]; best={}; n=0
while time.time()-t0<TL:
    pop.sort(key=lambda x:-x[0]); keep=[]; c={}
    for q in pop:
        k=(int(q[2][0]*50),int(q[2][1]*8),q[2][4],q[2][5]//8)
        if c.get(k,0)<6: keep.append(q); c[k]=c.get(k,0)+1
        if len(keep)>=300: break
    pop=keep; new=[]
    for _ in range(600):
        q=pop[int(len(pop)*random.random()**1.7)][2]
        if random.random()<.3:
            a,b=random.sample(pop,2); f=random.uniform(.1,.6); z=tuple(x+f*(u-v) for x,u,v in zip(q,a[2],b[2]))[:4] if a[2][4]==b[2][4] and abs(a[2][0]-b[2][0])<.03 else q[:4]; new.append(fit((min(MT[1],max(MT[0],z[0])),min(1,max(0,z[1])),z[2],z[3],q[4],q[5])))
        else: new.append(fit(mut(q)))
    pop+=new; n+=600
pop.sort(key=lambda x:-x[0]); pickle.dump(pop[:300],open(f'/tmp/w/ga_{sd}.p','wb')); print(sd,n,pop[0][1])
