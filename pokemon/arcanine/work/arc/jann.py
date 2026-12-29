from ann import *
import collections
POOL=[(-1030.15,-684.8),(-566.96,-2082.15),(-1103.48,-1347.68)]
R_=pickle.load(open('icyrec.p','rb')); d=collections.defaultdict(list)
for i,c in R_:
    for m in c.get('mons',[]):
        if m['an']==0x801a4e60 and m['at']>.1:
            s,q=math.sin(m['yaw']),math.cos(m['yaw']); dx,dy,dz=(m['cx'][k]-m['loc'][k] for k in range(3)); d[round(m['at'],1)].append((dy,dx*s+dz*q))
JT=sorted(d); JH=[np.median([v[0] for v in d[t]]) for t in JT]; JZ=[np.median([v[1] for v in d[t]]) for t in JT]
V=150*.033
def jpos(p,t,tx,tz):
    x,z=POOL[p]; yw=math.atan2(tx-x,tz-z); r=V*t/.7; return x+r*math.sin(yw),z+r*math.cos(yw),yw
def cen(q):
    if q[0]!=7: return q[2]+7*math.sin(q[5]),q[3]+84,q[4]+7*math.cos(q[5])
    o=float(np.interp(q[1],JT,JZ)); return q[2]+o*math.sin(q[5]),q[3]+float(np.interp(q[1],JT,JH)),q[4]+o*math.cos(q[5])
def ok3(m,mind):
    c=[cen(q) for q in m]; return all(math.dist(c[i],c[j])>=mind for i in range(3) for j in range(i))
def jset(S):
    for q,J in zip(S['m'],S['J']):
        if J: 
            p,t,j=J; x,z,y=jpos(p,t,E[j,0],E[j,2]); h,ty=gnd([[x,z]]); q[:]=[7,t,x,float(h[0]),z,y]
            if int(ty[0])==0x7F6633: return False
    return True
def jt(i,rng):
    L=[j for j in range(len(E)) if E[i,3]-.09<=E[j,3]<=E[i,3]]; return rng.choice(L)
def runj(a,start=None):
    seed,secs,side,zr,mind,nj=a[:6]; rng=random.Random(seed); t0=time.time(); top=[]; cut=a[6] if len(a)>6 else 5500
    while time.time()-t0<secs:
        if start is None:
            i=rng.choice([i for i in range(len(E)) if zr[0]<E[i,2]<zr[1]]); eye=E[i,:3].copy(); P=rng.sample(range(3),nj); J=[None]*(3-nj)+[(p,rng.randrange(35,86,5),jt(i,rng)) for p in P]
            b=math.atan2(POOL[P[0]][0]-eye[0],POOL[P[0]][1]-eye[2])+rng.uniform(-.25,.25); m=[]
            for k in range(3):
                dd=rng.uniform(420,900); y=b+rng.uniform(-.35,.35); an=6 if k==0 else rng.choice(side); m.append([an,rng.randrange(0,TOP[an]+1,STEP[an]),eye[0]+dd*math.sin(y),300.,eye[2]+dd*math.cos(y),b+math.pi+rng.uniform(-1.6,1.6)])
            S=dict(eye=eye,i=i,m=m,J=J,yaw=b,pitch=.05)
            if not jset(S): continue
            h,t=gnd([[q[2],q[4]] for q in m])
            if any(int(q) in BAD or not 280<y<301 for q,y,j in zip(t,h,J) if not j) or not ok3(m,mind): continue
        else: S=pickle.loads(pickle.dumps(start))
        s,mt=build(S); f=0; tb=time.time(); loc=(0,None); dur=min(15 if start is None else 999,secs-(time.time()-t0))
        while True:
            u=(time.time()-tb)/max(dur,.1)
            if u>1 or(start is None and u>.35 and f<cut): break
            Tm=(70 if start is None else 14)*(1-u)**2+.5; sc=(1-.85*u)*(1.4 if start is None else .5); r_=rng.random(); N_=dict(S,m=[list(q) for q in S['m']],J=list(S['J'])); reb=False; mv=None
            if r_<.33: N_['yaw']+=rng.gauss(0,.05*sc); N_['pitch']+=rng.gauss(0,.04*sc)
            elif r_<.9:
                k=rng.randrange(3); q=N_['m'][k]
                if N_['J'][k]:
                    p,t,j=N_['J'][k]
                    if rng.random()<.6: t=max(20,min(85,t+rng.choice((-5,5)))); reb=True
                    else: j=jt(S['i'],rng); mv=k
                    N_['J'][k]=(p,t,j)
                    if not jset(N_): continue
                else:
                    w=rng.random()
                    if w<.7:
                        q[2]+=rng.gauss(0,25*sc); q[4]+=rng.gauss(0,25*sc); mv=k
                        if rng.random()<.5: q[5]+=rng.gauss(0,.4*sc)
                        h,t=gnd([[q[2],q[4]]])
                        if int(t[0]) in BAD or not 280<h[0]<301 or math.hypot(q[2]-S['eye'][0],q[4]-S['eye'][2])<200: continue
                    elif w<.82: q[5]+=rng.gauss(0,.8*sc); mv=k
                    else:
                        if k and rng.random()<.25: q[0]=rng.choice(side); q[1]=rng.randrange(0,TOP[q[0]]+1,STEP[q[0]])
                        else: q[1]=(q[1]+rng.choice((-3,-2,-1,1,2,3))*STEP[q[0]])%(TOP[q[0]]+STEP[q[0]])
                        reb=True
                if not ok3(N_['m'],mind): continue
            else:
                N_['i']=j=min(range(len(E)),key=lambda j:abs(E[j,2]-S['eye'][2])+(50 if E[j,4]==E[S['i'],4] else 0)+rng.random()*40); N_['eye']=E[j,:3]; reb=cell(N_['eye'])!=cell(S['eye'])
                if any(J and not E[j,3]-.09<=E[J[2],3]<=E[j,3] for J in S['J']): continue
            if not -.6<N_['pitch']<.7: continue
            if reb: s2,m2=build(N_)
            else:
                s2,m2=s,mt
                if mv is not None: q=N_['m'][mv]; move(s,mt,mv,(q[2],q[3],q[4]),q[5])
            g=cs(fast(s2,N_['eye'],at_of(N_['eye'],N_['yaw'],N_['pitch']),m2))
            if g>=f or rng.random()<math.exp((g-f)/Tm):
                S,f,s,mt=N_,g,s2,m2
                if f>loc[0]: loc=(f,pickle.dumps(S))
            elif mv is not None and not reb: q=S['m'][mv]; move(s,mt,mv,(q[2],q[3],q[4]),q[5])
        if loc[1]: top.append((loc[0],pickle.loads(loc[1])))
    top.sort(key=lambda x:-x[0]); return top
if __name__=='__main__':
    tag=sys.argv[1]; nj=int(sys.argv[2]); secs=float(sys.argv[3]); sd=int(sys.argv[4]); mind=292; n=int(sys.argv[5]); hot=len(sys.argv)>6
    with Pool(n) as p:
        if hot: Q=pickle.load(open('jann_%s.p'%tag,'rb')); R=Q+[x for r in p.starmap(runj,[((sd+k,secs,[0,1,3,4,5,6],(-2300,700),mind,nj),Q[k%int(sys.argv[6])][1]) for k in range(n)]) for x in r]
        else: R=[x for r in p.map(runj,[(sd+k,secs,[0,1,3,4,5,6],(-2300,700),mind,nj) for k in range(n)]) for x in r]
    R.sort(key=lambda x:-x[0]); R=R[:20]; pickle.dump(R,open('jann_%s.p'%tag,'wb')); print(tag,len(R),[round(x[0]) for x in R[:14]])
    for f,S in R[:4]: print(*desc(f,S),S['J'],round(S['pitch'],2))
