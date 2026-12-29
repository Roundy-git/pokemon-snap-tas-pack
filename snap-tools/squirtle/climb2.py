import five
from five import *
# state: t,cp,D, aim offs, group rel positions (angle, dist) x4
def mk(s,with5=True):
    t,cp,D,yaw,pit,G=s; c=cart(t,cp); E=(c[0],c[1]+100,c[2]-4000); p=base; Q=[]
    for a,d in G:
        x=E[0]+d*math.sin(yaw+a); z=E[2]+d*math.cos(yaw+a); h,s_=gr(x,z)
        if s_!='7f4c00' or not(x>-1000 and z<600) or d<225: return None
        Q.append((x,h,z))
    for i in range(4):
        for j in range(i):
            if math.dist(Q[i][::2],Q[j][::2])<75: return None
    for (x,h,z),i,q in zip(Q,I,P0): p=setpk(p,i,x,h,z,(q[4]+yaw-yaw0)%(2*math.pi))
    p=setf(p,8,*E,E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw))
    if with5:
        h,s_=gr(*D)
        if s_!='7f4c00' or region((D[0],0,D[1]+4000,s_))!='bankF' or abs((math.atan2(D[0]-E[0],D[1]-E[2])-yaw+math.pi)%(2*math.pi)-math.pi)>.33: return None
        p=p[:0x38]+p[0x20:0x38]+p[0x50:]; p=setpk(p,1,D[0],h,D[1],math.atan2(E[0]-D[0],E[2]-D[1])%(2*math.pi),t=11.5)
    return p
TR_=(1.14,1.5)
def init(seed):
    t=random.uniform(*TR_); cp=random.choice([0,.25,.5,.75,1]); D=(random.uniform(-1700,-1450),random.uniform(-400,600)); c=cart(t,cp)
    yaw=math.atan2(D[0]-c[0],D[1]+4000-c[2])+random.uniform(-.25,.25)
    G=[]
    for q in P0:
        dx,dz=q[1]-eye0[0],q[3]-eye0[2]; G.append((((math.atan2(dx,dz)-yaw0+math.pi)%(2*math.pi)-math.pi),math.hypot(dx,dz)))
    return (t,cp,D,yaw,pit0-.05,G)
def mut(s,k):
    if random.random()<.6:
        t,cp,D,yaw,pit,G=s; G=list(G); n=random.gauss; j=random.randrange(6)
        if j<4: a,d=G[j]; G[j]=(a+n(0,.06*k),d+n(0,30*k))
        elif j==4: D=(D[0]+n(0,80*k),D[1]+n(0,150*k))
        else: yaw+=n(0,.03*k); pit+=n(0,.02*k)
        return (t,cp,D,yaw,pit,G)
    return mut0(s,k)
def mut0(s,k):
    t,cp,D,yaw,pit,G=s; n=random.gauss
    return (t+n(0,.008*k),min(1,max(0,cp+n(0,.12*k))),(D[0]+n(0,60*k),D[1]+n(0,120*k)),yaw+n(0,.03*k),pit+n(0,.02*k),[(a+n(0,.04*k),d+n(0,20*k)) for a,d in G])
if __name__=='__main__':
    random.seed(int(sys.argv[1])); T0=time.time(); LIM=float(sys.argv[2]); w5=sys.argv[3]=='5'; pop=[]
    while len(pop)<420:
        s=init(0)
        for _ in range(4): s=mut(s,1.5)
        if mk(s,w5): pop.append(s)
    best=[]
    k=1.
    if len(sys.argv)>4:
        B0=pickle.load(open(f'/tmp/w/climb_{sys.argv[4]}.p','rb')); k=.7; pop=[]
        while len(pop)<420:
            s=mut(random.choice(B0[:12])[2],k*random.choice([.2,.5,1]))
            if mk(s,w5): pop.append(s)
    while time.time()-T0<LIM:
        r=prun([mk(s,w5) for s in pop],n=2)
        for s,x in zip(pop,r):
            if not w5 or x['clr'][1]>=4: best.append((x['score'],random.random(),s,x))
        best=sorted(best,key=lambda b:-b[0])[:60]
        if best: print(round(time.time()-T0),best[0][0],'same',best[0][3]['same'],'5th',best[0][3]['clr'][1],best[0][3]['tot'][1],flush=True)
        pop=[]
        while len(pop)<420:
            if best: 
                s=mut(random.choice(best[:25])[2],k*random.choice([.3,.6,1]))
            else: s=mut(mut(init(0),1.5),1.5)
            if mk(s,w5): pop.append(s)
        k=max(.25,k*.95)
    pickle.dump(best,open(f'/tmp/w/climb_{sys.argv[1]}.p','wb'))
    for b in best[:3]:
        x=b[3]; print(b[0],'px',x['px'][0],'same',x['same'],'others',[(x['clr'][j],x['tot'][j]) for j in(1,3,4,5)],[round(v,2) for v in b[2][:2]],[round(v) for v in b[2][2]],'eye',[round(v) for v in cart(b[2][0],b[2][1])],[(round(math.degrees(a)),round(d)) for a,d in b[2][5]])
