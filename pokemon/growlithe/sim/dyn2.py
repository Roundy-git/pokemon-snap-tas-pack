from ann import *
import sys,ctypes as CT
K=CT.CDLL('/srv/g/cr.so'); K.isbad.argtypes=[CT.c_float]*2
class V(CT.Structure): _fields_=[(k,CT.c_float) for k in 'x y z yaw t'.split()]+[(k,CT.c_int) for k in 'an st tg restc'.split()]+[('bx',CT.c_float),('bz',CT.c_float)]
class Ev(CT.Structure): _fields_=[('step',CT.c_int),('kind',CT.c_int),('x',CT.c_float),('z',CT.c_float)]
CO=course('volcano'); CO.start(); K.grid(CO.c)
Q0=[(-650,-760),(-230,-1960),(-720,-1330)]      # about where they stand after jumping out of the pools
VEL=1.85   # cart units per step while looking sideways
def ball(D):
    """real flight of the last ball from the cart. D['thr']=(step,yaw,pitch). -> (step,x,z) of the burst or None if it hits a Growlithe"""
    s,yw,pi=D['thr']; back=int(round((D['T']-s)*VEL/2.31/6*1.0)); j=D['i']-back
    if j<0 or E[j,4]!=E[D['i'],4]: return None
    e=E[j,:3]; w=E[min(j+1,len(E)-1),:3]-e; w=w/ (np.linalg.norm(w)+1e-6)*VEL
    v=(V*3)()
    for i,(x,z) in enumerate(Q0): v[i].x,v[i].z,v[i].y,v[i].tg=x,z,300.,-1
    ev=D['ev'][:-1]; K.crowd(CO.c,v,(Ev*len(ev))(*[Ev(int(a),k,x,z) for a,k,x,z in ev]),len(ev),int(s)+8)
    t=It(); d=np.array([math.cos(pi)*math.sin(yw),math.sin(pi),math.cos(pi)*math.cos(yw)])*1870; d[1]+=100; d=d/np.linalg.norm(d)*50+w
    for k in range(3): t.pos[k]=e[k]; t.vel[k]=d[k]
    t.kind=0xA2; t.state=1
    o=CO.flight(5,t,[(q.x,q.y+57.7,q.z,81.4) for q in v],n=80); h=np.nonzero(o[:,3])[0]
    if len(h)==0 or o[h[0],3] not in (1,3) or abs(o[h[0],1]-300)>45: return None
    return int(s)+int(h[0])+1,float(o[h[0],0]),float(o[h[0],2])
def put(D):
    b=ball(D)
    if b is None: return False
    D['ev'][-1]=[b[0],1,b[1],b[2]]; return True
def sim(D):
    v=(V*3)()
    for i,(x,z) in enumerate(Q0): v[i].x,v[i].z,v[i].y,v[i].tg=x,z,300.,-1
    ev=D['ev']; e=(Ev*len(ev))(*[Ev(int(s),k,x,z) for s,k,x,z in ev]); K.crowd(CO.c,v,e,len(ev),int(D['T'])); return v
HOT=len(sys.argv)>2 and sys.argv[2]=='x'
ST2={**STEP,6:2,5:3,3:4}
def mons(v,main):
    o=[]
    for i in [main]+[j for j in range(3) if j!=main]:
        q=v[i]; st=STEP[q.an]; o.append([q.an,min(TOP[q.an],int(round(q.t/st))*st),q.x,300. if q.y==0 else q.y,q.z,q.yaw])
    return o
def valid(ev,T):
    L=None
    for s,k,x,z in ev:
        if (k==0 and K.isbad(x,z)) or (L is not None and s-L<47): return False
        L=s
    return ev[-1][1]==1 and 34<=T-ev[-1][0]<=126 and T<1500      # at least 34 steps for smoke, zoom and aim
def target(M,T):
    """how far three simulated ones are from a wanted layout"""
    c=0
    for a,b in zip(M,T):
        c+=math.dist((a[2],a[4]),(b[2],b[4]))
        if a[0]!=b[0]: c+=150
        else: L=LEN[a[0]]; d=abs(a[1]-b[1])%L; c+=min(d,L-d)*1.2
        d=abs((a[5]-b[5]+math.pi)%(2*math.pi)-math.pi); c+=d*40
    return c
def mut(D,rng,sc):
    N=dict(D,ev=[list(e) for e in D['ev']]); ev=N['ev']; r=rng.random()
    if rng.random()<.3 and 'thr' in D: a,b_,c=D['thr']; N['thr']=(a+rng.choice((-6,-2,-1,0,0,0,1,2,6)),b_+rng.gauss(0,.06*sc),max(-.75,min(.3,c+rng.gauss(0,.06*sc)))); return N
    if r<.55: e=rng.choice(ev[-3:] if rng.random()<.7 else ev); w=rng.choice((60,15,4))*sc; e[2]+=rng.gauss(0,w); e[3]+=rng.gauss(0,w)
    elif r<.8:
        i=rng.randrange(1,len(ev)); d=rng.choice((-20,-8,-3,-2,-1,1,2,3,8,20)); 
        for e in ev[i:]: e[0]+=d
        N['T']+=d
        if 'thr' in N: N['thr']=(N['thr'][0]+d,*N['thr'][1:])
    elif r<.9: i=rng.randrange(1,len(ev)); ev[i][0]+=rng.choice((-20,-6,-2,-1,1,2,6,20))
    else: N['T']+=rng.choice((-8,-4,-2,-1,1,2,4,8))
    return N
def job(a):
    kind,S0,seed,secs=a[:4]; rng=random.Random(seed); t0=time.time(); best=(0,None)
    if len(a)>4: D=a[4]; one=1
    else:
        tg=S0['m']; bestc=(1e9,None); n=0
        while time.time()-t0<secs*.45:
            na=rng.choice((3,4,5)); c=(tg[0][2],tg[0][4]); s=0; ev=[]
            for k in range(na): s+=rng.randrange(60,190); f=(k+1)/na; m0=(-560,-1300); ev.append([s,0,m0[0]*(1-f)+c[0]*f+rng.gauss(0,60),m0[1]*(1-f)+c[1]*f+rng.gauss(0,60)])
            s+=rng.randrange(60,300); ev.append([s,1,S0['b'][0],S0['b'][1]]); D=dict(ev=ev,T=s+rng.randrange(36,90),main=rng.randrange(3))
            if not valid(ev,D['T']): continue
            f=target(mons(sim(D),D['main']),tg); tb=time.time(); dur=secs*.09
            while time.time()-tb<dur:
                u=(time.time()-tb)/dur
                for _ in range(40):
                    N=mut(D,rng,1-.7*u)
                    if rng.random()<.03: N['main']=rng.randrange(3)
                    if not valid(N['ev'],N['T']): continue
                    g=target(mons(sim(N),N['main']),tg)
                    if g<=f or rng.random()<math.exp((f-g)/(25*(1-u)**2+.3)): D,f=N,g
            if f<bestc[0]: bestc=(f,pickle.dumps(D))
        D=pickle.loads(bestc[1]); D.update(eye=S0['eye'],i=S0['i'],yaw=S0['yaw'],pitch=S0['pitch'])
    if 'thr' not in D:
        b=D['ev'][-1]; bb=None
        for it in range(1500):
            c=dict(D,ev=[list(q) for q in D['ev']],thr=(b[0]-rng.randrange(6,22),math.atan2(b[2]-D['eye'][0],b[3]-D['eye'][2])+rng.gauss(0,.25),rng.uniform(-.7,.05)))
            if put(c):
                M=mons(sim(c),c['main']); q=math.dist(c['ev'][-1][2:],b[2:])+(0 if M[0][0]==6 else 300)
                if valid(c['ev'],c['T']) and (bb is None or q<bb[0]): bb=(q,c)
        if bb is None: return kind,0,None
        D=bb[1]
    M=mons(sim(D),D['main']); mk=lambda D,M:dict(eye=D['eye'],m=M,yaw=D['yaw'],pitch=D['pitch'])
    s,mt=build(mk(D,M)); f=0; tb=time.time(); dur=max(5,secs-(tb-t0))
    while True:
        u=(time.time()-tb)/dur
        if u>1: break
        Tm=(40 if len(a)<5 or HOT else 12)*(1-u)**2+.5; sc=(1-.8*u)*(1 if len(a)<5 or HOT else .4); r=rng.random(); N=dict(D); M2=M; reb=False
        if r<.45: N['yaw']+=rng.gauss(0,.04*sc); N['pitch']+=rng.gauss(0,.03*sc)
        elif r<.55:
            j=D['i']+rng.randint(-8,8)
            if not 0<=j<len(E) or E[j,4]!=E[D['i'],4]: j=min(range(len(E)),key=lambda j:abs(E[j,2]-D['eye'][2])+rng.random()*60)
            N['i']=j; N['eye']=E[j,:3]; N['ev']=[list(q) for q in D['ev']]
            if not put(N) or not valid(N['ev'],N['T']): continue
            M2=mons(sim(N),N['main']); reb=cell(N['eye'])!=cell(D['eye']) or [q[:2] for q in M2]!=[q[:2] for q in M]
            if M2[0][0]!=6: continue
        else:
            N=mut(D,rng,.5*sc)
            if not put(N): continue
            if not valid(N['ev'],N['T']): continue
            M2=mons(sim(N),N['main'])
            if M2[0][0]!=6: continue
            reb=[q[:2] for q in M2]!=[q[:2] for q in M]
        if reb: s2,m2=build(mk(N,M2))
        else:
            s2,m2=s,mt
            for k in range(3): q=M2[k]; move(s,mt,k,(q[2],q[3],q[4]),q[5])
        v=cs(fast(s2,N['eye'],at_of(N['eye'],N['yaw'],N['pitch']),m2),0)
        if v>=f or rng.random()<math.exp((v-f)/Tm):
            D,f,M,s,mt=N,v,M2,s2,m2
            if f>best[0]: best=(f,pickle.dumps((D,M)))
        elif not reb:
            for k in range(3): q=M[k]; move(s,mt,k,(q[2],q[3],q[4]),q[5])
    return kind,best[0],pickle.loads(best[1]) if best[1] else None
if __name__=='__main__':
    c=pickle.load(open('con1.p','rb')); 
    try: old=pickle.load(open('dyn2.p','rb'))
    except Exception: old=[]
    seed=int(sys.argv[1]); J=[]
    if len(sys.argv)>2 and sys.argv[2]=='x':
        z=[r for r in pickle.load(open('dyn.p','rb'))]; o=[r for r in z if r[0]=='C'][::4][:2]+[r for r in z if r[0]=='A'][:1]+[r for r in z if r[0]=='C'][2:3]; o=(o*4)[:4]; J=[(r[0],None,seed+k,54,{**r[2][0]}) for k,r in enumerate(o)]
    elif len(sys.argv)>2: J=[(old[k%len(old)][0],None,seed+k,54,dict(old[k%len(old)][2][0])) for k in range(4)]
    else:
        ks=sorted(c); L=[(k[0],r[1]) for j in range(3) for k in ks for r in c[k][j:j+1]]; J=[(*L[(seed*4+q)%len(L)],seed+q,54) for q in range(4)]
    with Pool(4) as p: R=[r for r in p.map(job,J) if r[2]]
    old=sorted(old+R,key=lambda r:-r[1])[:12]; pickle.dump(old,open('dyn2.p','wb'))
    print('new',[(r[0],round(r[1])) for r in R],'best',[(r[0],round(r[1])) for r in old[:6]])
