# layouts that obey the game: shakers face the ball (<150 away), one ball = same animation time, eaters face their apple about 100 away
from ann import *
import sys
MODES={'A one ball, all shake':('s','s'),'B main shakes, both eat':('e','e'),'C two shake, one eats':('s','e'),'D main shakes, both run in':('r','r'),'E two balls, all shake':('s','2'),'F shake, eat, run':('e','r')}
ANI={'s':6,'2':6,'e':5,'r':3}
def hd(a,b): return math.atan2(b[0]-a[0],b[1]-a[1])
def derive(S):
    """-> m list or None when a rule is broken"""
    P,b,mo=S['P'],S['b'],S['mode']; D=lambda a,c:math.dist(a,c); m=[]
    if D(P[0],b)>143: return None
    for i in range(3):
        for j in range(i):
            if D(P[i],P[j])<PUSH-(2.5 if 'r' in (mo[i-1],mo[j-1] if j else '') else 0): return None
    h,t=gnd(P+[b]+[a for a,k in zip(S['ap'],mo) if k=='e'])
    if any(int(q) in BAD for q in t[:3]): return None
    if any(int(q) in BAD for q in t[3:]): return None
    m.append([6,S['t'][0]*2,P[0][0],float(h[0]),P[0][1],hd(P[0],b)])
    for k in(1,2):
        o=mo[k-1]; d=D(P[k],b); p=P[k]
        if o=='s':
            if d>143: return None
            tt,y=S['t'][0]*2,hd(p,b)
        elif o=='2':
            c=S['ap'][k-1]
            if D(p,c)>143 or d<152: return None
            tt,y=S['t'][k]*2,hd(p,c)
            if abs(tt-S['t'][0]*2)<32: return None
        elif o=='e':
            c=S['ap'][k-1]; q=D(p,c)
            if d<155 or not 60<q<125: return None
            tt,y=S['t'][k]*3,hd(p,c)
        else:
            if d<155: return None
            tt,y=S['t'][k]*4,S['y'][k]
        m.append([ANI[o],tt,p[0],float(h[k]),p[1],y])
    return m
TM={'s':45,'2':45,'e':40,'r':10}
def start(S0,mode,rng):
    m=S0['m']; P=[(q[2],q[4]) for q in m]; e=S0['eye']
    for _ in range(4000):
        Q=[(x+rng.gauss(0,18),z+rng.gauss(0,18)) for x,z in P]; c=(sum(p[0] for p in Q)/3,sum(p[1] for p in Q)/3)
        g=lambda p,r:(p[0]+rng.uniform(-r,r),p[1]+rng.uniform(-r,r))
        S=dict(eye=e,i=S0['i'],yaw=S0['yaw'],pitch=S0['pitch'],mode=mode,P=Q,b=g(c,140) if 's' in mode else g(Q[0],140),ap=[g(Q[1],110),g(Q[2],110)],t=[rng.randrange(8,45),rng.randrange(TM[mode[0]]),rng.randrange(TM[mode[1]])],y=[0,rng.uniform(0,6.28),rng.uniform(0,6.28)])
        M=derive(S)
        if M: S['m']=M; return S
def run2(a):
    S0,mode,seed,secs,hot=a; rng=random.Random(seed); t0=time.time(); best=(0,None); n=2 if hot else 1; S=None; k0=0
    for part in range(n):
        S=start(S0,mode,rng) if hot else pickle.loads(pickle.dumps(S0))
        if S is None: continue
        s,mt=build(S); f=0; tb=time.time(); dur=secs/n
        while True:
            u=(time.time()-tb)/dur
            if u>1: break
            Tm=(70 if hot else 12)*(1-u)**2+.5; sc=(1-.88*u)*(1 if hot else .4); r=rng.random(); N=dict(S,P=list(S['P']),ap=list(S['ap']),t=list(S['t']),y=list(S['y'])); g=lambda p,w:(p[0]+rng.gauss(0,w*sc),p[1]+rng.gauss(0,w*sc))
            if r<.3: N['yaw']+=rng.gauss(0,.05*sc); N['pitch']+=rng.gauss(0,.04*sc)
            elif r<.6: k=rng.randrange(3); N['P'][k]=g(N['P'][k],25)
            elif r<.72: N['b']=g(N['b'],25)
            elif r<.82: k=rng.randrange(2); N['ap'][k]=g(N['ap'][k],25)
            elif r<.86: k=rng.randrange(1,3); N['y'][k]+=rng.gauss(0,.8*sc)
            elif r<.94: k=rng.randrange(3); T=45 if k==0 else TM[mode[k-1]]; N['t'][k]=max(8 if k==0 else 0,min(T-1,N['t'][k]+rng.choice((-6,-3,-2,-1,1,2,3,6))))
            elif r<.97:
                dx,dz=rng.gauss(0,30*sc),rng.gauss(0,30*sc); N['P']=[(x+dx,z+dz) for x,z in N['P']]; N['ap']=[(x+dx,z+dz) for x,z in N['ap']]; N['b']=(N['b'][0]+dx,N['b'][1]+dz)
            else:
                j=S['i']+rng.randint(-6,6)
                if not 0<=j<len(E) or E[j,4]!=E[S['i'],4]: j=min(range(len(E)),key=lambda j:abs(E[j,2]-S['eye'][2])+rng.random()*60)
                N['i']=j; N['eye']=E[j,:3]
            M=derive(N)
            if M is None or not -.6<N['pitch']<.5: continue
            N['m']=M; ch=[k for k in range(3) if M[k]!=S['m'][k]]
            if any(M[k][:2]!=S['m'][k][:2] for k in ch) or cell(N['eye'])!=cell(S['eye']): s2,m2=build(N); reb=True
            else:
                reb=False; s2,m2=s,mt
                for k in ch: q=M[k]; move(s,mt,k,(q[2],q[3],q[4]),q[5])
            v=cs(fast(s2,N['eye'],at_of(N['eye'],N['yaw'],N['pitch']),m2),0)
            if v>=f or rng.random()<math.exp((v-f)/Tm):
                S,f,s,mt=N,v,s2,m2
                if f>best[0]: best=(f,pickle.dumps(S))
            elif not reb:
                for k in ch: q=S['m'][k]; move(s,mt,k,(q[2],q[3],q[4]),q[5])
    return best[0],pickle.loads(best[1]) if best[1] else None
if __name__=='__main__':
    want=sys.argv[1].split(','); seed=int(sys.argv[2]); J=[]; keys=[k for k in MODES if k[0] in want]
    base=pickle.load(open('ann_1.p','rb'))+pickle.load(open('ann_6.p','rb'))
    try: old=pickle.load(open('con.p','rb'))
    except Exception: old={}
    per=max(1,4//len(keys))
    for k in keys:
        for j in range(per):
            hot=k not in old or len(sys.argv)<=3
            J.append((k,(base[(seed+j)%len(base)][1] if hot else old[k][j%len(old[k])][1],MODES[k],seed+j,54,hot)))
    with Pool(4) as p: R=p.map(run2,[j[1] for j in J])
    for (k,_),r in zip(J,R):
        if r[1]: old.setdefault(k,[]).append(r)
    for k in keys: old[k]=sorted(old.get(k,[]),key=lambda r:-r[0])[:4]; print(k,[round(r[0]) for r in old[k]],[(NAME[q[0]],q[1]) for q in old[k][0][1]['m']] if old[k] else '')
    pickle.dump(old,open('con.p','wb'))
