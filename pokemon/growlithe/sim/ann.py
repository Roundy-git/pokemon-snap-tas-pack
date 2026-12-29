from base import *
import time,pickle,random
from multiprocessing import Pool
ZS=[-2000,-1700,-1400,-1100,-800,-500,-200,100]
E=np.load('road5.npy')
def cell(eye): return min(range(len(ZS)),key=lambda i:abs(ZS[i]-eye[2]))
def cells():
    o=[]
    for z in ZS:
        k=np.argmin(abs(E[:,2]-z)+abs(E[:,4]-.5)*50); o.append(('volcano',5,tuple(E[k,:3])))
    return o
T_=cells()
STEP={0:7,1:3,2:4,3:4,4:3,5:3,6:2,7:3}; TOP={a:(LEN[a]//STEP[a])*STEP[a] for a in STEP}
PUSH=162.8
def cs(r,main):
    """continuous score; same as the game's before rounding"""
    if r.idx!=main or not r.framed: return 0.
    def pr(k):
        c=min(r.clr[k],768); 
        if c<4 or r.tot[k]<=0: return 0
        return (200+800*(c-4)/764.)*min(1,r.clr[k]/r.tot[k])
    return 2*(pr(main)+1300)+sum(pr(k) for k in range(3) if k!=main)
def build(S):
    c=cell(S['eye']); return compose('volcano',5,[G(a,t,(x,h,z),y) for a,t,x,h,z,y in S['m']],T_[c][2])
def okpos(m,k,mind):
    x,z=m[k][2],m[k][4]
    return all((x-q[2])**2+(z-q[4])**2>=mind**2 for j,q in enumerate(m) if j!=k)
def run(a,start=None):
    seed,secs,side,zr,mind=a[:5]; rng=random.Random(seed); t0=time.time(); best=(0,None); cur=None; top=[]
    while time.time()-t0<secs:
        if start is None:
          # new start: three in a row across the view
          i=rng.choice([i for i in range(len(E)) if zr[0]<E[i,2]<zr[1]]); eye=E[i,:3].copy(); b=rng.uniform(math.pi,2*math.pi); d=rng.uniform(300,560)
          m=[]
          for k in range(3):
              o=(k-1)*rng.uniform(165,215) if k!=1 else 0; dd=d+rng.uniform(-60,120)*(k!=1); x=eye[0]+dd*math.sin(b)+o*math.cos(b); z=eye[2]+dd*math.cos(b)-o*math.sin(b)
              an=6 if k==1 or not side else rng.choice(side); m.append([an,rng.randrange(0,TOP[an]+1,STEP[an]),x,0,z,b+math.pi+rng.uniform(-.8,.8)])
          m=[m[1],m[0],m[2]]; h,t=gnd([[q[2],q[4]] for q in m])
          if any(int(q) in BAD for q in t) or not all(okpos(m,k,mind) for k in range(3)): continue
          for q,y in zip(m,h): q[3]=float(y)
        S=dict(eye=eye,i=i,m=m,yaw=b,pitch=-.05) if start is None else pickle.loads(pickle.dumps(start)); s,mt=build(S); f=0; it=0; N=6000; tb=time.time()
        dur=min(25 if start is None else 999,secs-(time.time()-t0))
        while True:
            u=(time.time()-tb)/max(dur,.1)
            if u>1 or(start is None and u>.3 and f<5300): break
            Tm=(60 if start is None else 14)*(1-u)**2+.5; sc=(1-.85*u)*(1 if start is None else .45); r_=rng.random(); N_=dict(S,m=[list(q) for q in S['m']]); reb=False; mv=None
            if r_<.35: N_['yaw']+=rng.gauss(0,.05*sc); N_['pitch']+=rng.gauss(0,.04*sc)
            elif r_<.75:
                k=rng.randrange(3); q=N_['m'][k]; q[2]+=rng.gauss(0,25*sc); q[4]+=rng.gauss(0,25*sc)
                if rng.random()<.5: q[5]+=rng.gauss(0,.4*sc)
                h,t=gnd([[q[2],q[4]]])
                if int(t[0]) in BAD or not okpos(N_['m'],k,mind): continue
                q[3]=float(h[0]); mv=k
            elif r_<.83: k=mv=rng.randrange(3); N_['m'][k][5]+=rng.gauss(0,.8*sc)
            elif r_<.93:
                k=rng.randrange(3); q=N_['m'][k]
                if k and side and rng.random()<.25: q[0]=rng.choice(side); q[1]=rng.randrange(0,TOP[q[0]]+1,STEP[q[0]])
                else: q[1]=(q[1]+rng.choice((-3,-2,-1,1,2,3))*STEP[q[0]])%(TOP[q[0]]+STEP[q[0]])
                reb=True
            else:
                j=S['i']+rng.randint(-8,8)
                if not 0<=j<len(E) or abs(E[j,4]-E[S['i'],4])>.01: j=min(range(len(E)),key=lambda j:abs(E[j,2]-S['eye'][2])+(50 if E[j,4]==E[S['i'],4] else 0)+rng.random()*30)
                N_['i']=j; N_['eye']=E[j,:3]; reb=cell(N_['eye'])!=cell(S['eye'])
            if not -.6<N_['pitch']<.5: continue
            if reb: s2,m2=build(N_)
            else:
                s2,m2=s,mt
                if mv is not None: q=N_['m'][mv]; move(s,mt,mv,(q[2],q[3],q[4]),q[5])
            g=cs(fast(s2,N_['eye'],at_of(N_['eye'],N_['yaw'],N_['pitch']),m2),0); it+=1
            if g>=f or rng.random()<math.exp((g-f)/Tm):
                S,f,s,mt=N_,g,s2,m2
                if f>best[0]: best=(f,pickle.dumps(S))
                if not top or f>top[-1][0]+.0: pass
            elif mv is not None and not reb: q=S['m'][mv]; move(s,mt,mv,(q[2],q[3],q[4]),q[5])
        top.append((best[0],best[1])); 
    return best[0],pickle.loads(best[1]) if best[1] else None,top
import math
