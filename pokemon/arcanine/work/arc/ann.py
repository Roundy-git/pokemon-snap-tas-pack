from ab import *
from multiprocessing import Pool
E=np.load('road5.npy'); E=E[(E[:,3]>.1)&(E[:,3]<.8)]
ZS=[-2300,-2000,-1700,-1400,-1100,-800,-500,-200,100,400,700,1000]
G=lambda an,t,pos,yaw:dict(id=59,anim=an,time=float(t),pos=tuple(pos),yaw=float(yaw),pose=6 if an==6 else 0,spec=0)
def cell(eye): return min(range(len(ZS)),key=lambda i:abs(ZS[i]-eye[2]))
T_=[]
for z in ZS: k=np.argmin(abs(E[:,2]-z)+abs(E[:,4]-.5)*50); T_.append(('volcano',5,tuple(E[k,:3])))
TOP={a:(LEN[a]//STEP[a])*STEP[a] for a in STEP}
def cs(r,main=0,P=1200):
    if r.idx!=main or not r.framed: return 0.
    def pr(k):
        c=min(r.clr[k],768)
        if c<4 or r.tot[k]<=0: return 0
        return (200+800*(c-4)/764.)*min(1,r.clr[k]/r.tot[k])
    return 2*(pr(main)+P)+sum(pr(k) for k in range(3) if k!=main)
def build(S): return compose('volcano',5,[G(a,t,(x,h,z),y) for a,t,x,h,z,y in S['m']],T_[cell(S['eye'])][2])
def okpos(m,k,mind): x,z=m[k][2],m[k][4]; return all((x-q[2])**2+(z-q[4])**2>=mind**2 for j,q in enumerate(m) if j!=k)
def run(a,start=None):
    seed,secs,side,zr,mind=a[:5]; rng=random.Random(seed); t0=time.time(); best=(0,None); top=[]
    while time.time()-t0<secs:
        if start is None:
            i=rng.choice([i for i in range(len(E)) if zr[0]<E[i,2]<zr[1]]); eye=E[i,:3].copy(); b=rng.uniform(math.pi,2*math.pi); d=rng.uniform(450,800); m=[]
            for k in range(3):
                o=(k-1)*rng.uniform(200,330) if k!=1 else 0; dd=d+rng.uniform(-100,300)*(k!=1); x=eye[0]+dd*math.sin(b)+o*math.cos(b); z=eye[2]+dd*math.cos(b)-o*math.sin(b)
                an=6 if k==1 else rng.choice(side); m.append([an,rng.randrange(0,TOP[an]+1,STEP[an]),x,0,z,b+math.pi+rng.uniform(-1.6,1.6)])
            m=[m[1],m[0],m[2]]; h,t=gnd([[q[2],q[4]] for q in m])
            if any(int(q) in BAD for q in t) or min(h)<280 or max(h)>301 or not all(okpos(m,k,mind) for k in range(3)): continue
            for q,y in zip(m,h): q[3]=float(y)
        S=dict(eye=eye,i=i,m=m,yaw=b,pitch=-.05) if start is None else pickle.loads(pickle.dumps(start)); s,mt=build(S); f=0; it=0; tb=time.time(); loc=(0,None); dur=min(18 if start is None else 999,secs-(time.time()-t0))
        while True:
            u=(time.time()-tb)/max(dur,.1)
            if u>1 or(start is None and u>.35 and f<5500): break
            Tm=(60 if start is None else 14)*(1-u)**2+.5; sc=(1-.85*u)*(1.4 if start is None else .5); r_=rng.random(); N_=dict(S,m=[list(q) for q in S['m']]); reb=False; mv=None
            if r_<.33: N_['yaw']+=rng.gauss(0,.05*sc); N_['pitch']+=rng.gauss(0,.04*sc)
            elif r_<.73:
                k=rng.randrange(3); q=N_['m'][k]; q[2]+=rng.gauss(0,25*sc); q[4]+=rng.gauss(0,25*sc)
                if rng.random()<.5: q[5]+=rng.gauss(0,.4*sc)
                h,t=gnd([[q[2],q[4]]])
                if int(t[0]) in BAD or not 280<h[0]<301 or not okpos(N_['m'],k,mind) or math.hypot(q[2]-S['eye'][0],q[4]-S['eye'][2])<200: continue
                q[3]=float(h[0]); mv=k
            elif r_<.83: k=mv=rng.randrange(3); N_['m'][k][5]+=rng.gauss(0,.8*sc)
            elif r_<.93:
                k=rng.randrange(3); q=N_['m'][k]
                if k and len(side)>1 and rng.random()<.25: q[0]=rng.choice(side); q[1]=rng.randrange(0,TOP[q[0]]+1,STEP[q[0]])
                else: q[1]=(q[1]+rng.choice((-3,-2,-1,1,2,3))*STEP[q[0]])%(TOP[q[0]]+STEP[q[0]])
                reb=True
            else:
                N_['i']=j=min(range(len(E)),key=lambda j:abs(E[j,2]-S['eye'][2])+(50 if E[j,4]==E[S['i'],4] else 0)+rng.random()*40); N_['eye']=E[j,:3]; reb=cell(N_['eye'])!=cell(S['eye'])
            if not -.6<N_['pitch']<.7: continue
            if reb: s2,m2=build(N_)
            else:
                s2,m2=s,mt
                if mv is not None: q=N_['m'][mv]; move(s,mt,mv,(q[2],q[3],q[4]),q[5])
            g=cs(fast(s2,N_['eye'],at_of(N_['eye'],N_['yaw'],N_['pitch']),m2)); it+=1
            if g>=f or rng.random()<math.exp((g-f)/Tm):
                S,f,s,mt=N_,g,s2,m2
                if f>loc[0]: loc=(f,pickle.dumps(S))
            elif mv is not None and not reb: q=S['m'][mv]; move(s,mt,mv,(q[2],q[3],q[4]),q[5])
        if loc[1]: top.append((loc[0],pickle.loads(loc[1])))
    top.sort(key=lambda x:-x[0]); return top
def desc(f,S):
    e=S['eye']; return round(f),'m%.3f lat%.1f'%(E[S['i'],3],E[S['i'],4]),'eye',[round(float(x)) for x in e],[(NAME[q[0]],q[1],(round(q[2]),round(q[4])),'d%d'%math.dist((q[2],q[4]),(e[0],e[2])),'f%d'%round(math.degrees((q[5]-math.atan2(e[0]-q[2],e[2]-q[4])+math.pi)%(2*math.pi)-math.pi))) for q in S['m']]
