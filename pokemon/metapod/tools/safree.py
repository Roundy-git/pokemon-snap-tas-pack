import os,sys,time,math,random,pickle
os.environ['SNAPSIM_CACHE']='/srv/work/cache'
from cart import *; from lib import *; from search import at_of
from ph import fast,prep
E=np.load('/srv/work/road3.npy')
R={}
for r in E: R.setdefault(round(float(r[4]),4),[]).append(r)
CPS=sorted(R); GR=[(np.array([r[3] for r in R[c]]),np.array([[r[0],r[2]] for r in R[c]])) for c in CPS]
P=[(-490.75,-82.24,1.75),(-112.43,-440.31,1.642),(-310.75,310.03,.156),(-246.02,521.02,-.068)]
TOP=[444.7,444.7,444.7,436.5]; LOW=[2.12,2.12,2.12,18.]
def eye(m,cp,y):
    return np.array([-650+1000*(m-0.4)/.6,y,-600+1500*cp],np.float32)
def eye0(m,cp,y):
    k=min(int(cp*(len(CPS)-1)),len(CPS)-2); f=cp*(len(CPS)-1)-k
    a=[np.interp(m,GR[j][0],GR[j][1][:,0]) for j in(k,k+1)]; b=[np.interp(m,GR[j][0],GR[j][1][:,1]) for j in(k,k+1)]
    return np.array([a[0]+(a[1]-a[0])*f,y,b[0]+(b[1]-b[0])*f],np.float32)
def yk(k,st): a,t,h=st; return LOW[k] if a==0 else TOP[k] if a==2 else h
_c={}
import glob
CELLS=[tuple(int(v) for v in f[:-4].split('ter_3_3_')[1].split('_')) for f in glob.glob('/srv/work/cache/ter_3_3_*')]
def scene(cell,ps):
    key=(cell,ps)
    if key in _c: return _c[key]
    s,m=compose(3,3,[dict(id=11,anim=a,time=float(t),pos=(P[k][0],0,P[k][1]),yaw=P[k][2]) for k,(a,t) in enumerate(ps)],cell); prep(s)
    if len(_c)>400: _c.clear()
    _c[key]=(s,m); return s,m
def ev(x,full=0):
    e=eye(x['m'],x['cp'],x['y']); cell=min(CELLS,key=lambda c:sum((c[i]-e[i])**2 for i in range(3))); s,m=scene(cell,tuple((a,t) for a,t,h in x['S']))
    for k,st in enumerate(x['S']): move(s,m,k,(P[k][0],yk(k,st),P[k][1]),P[k][2])
    for k in range(4):                       # not inside a Metapod: 60 apart when at the same height
        if math.hypot(e[0]-P[k][0],e[2]-P[k][1])<60: return (0,None) if full else 0
    if not -.39<=x["p"]<=1.3: return (0,None) if full else 0
    s['_a'][0][...]=s['mats']; q=fast(s,e,at_of(e,x['w'],x['p']),m); return (q.total,q) if full else q.total
def newst(k,rng,allow):
    a=rng.choice(allow); return (a,rng.randrange(0,40,2),rng.uniform(LOW[k],TOP[k]))
def rnd(rng,mr,allow):
    x=dict(m=rng.uniform(*mr),cp=rng.random(),y=rng.uniform(85,115),S=[newst(k,rng,allow) for k in range(4)]); e=eye(x['m'],x['cp'],x['y']); k=rng.randrange(4)
    x['w']=math.atan2(P[k][0]-e[0],P[k][1]-e[2])+rng.gauss(0,.1); d=math.hypot(P[k][0]-e[0],P[k][1]-e[2]); x['p']=min(1.25,max(-.38,math.atan2(yk(k,x['S'][k])+60-e[1],d)+rng.gauss(0,.1))); return x
def step(x,rng,T,mr,allow):
    z=dict(x,S=list(x['S'])); u=rng.random(); g=rng.gauss
    sc=T/60+.05
    if u<.35: z['w']+=g(0,.06*sc); z['p']+=g(0,.06*sc)
    elif u<.65:
        o=eye(z['m'],z['cp'],0); z['m']=min(mr[1],max(mr[0],z['m']+g(0,.03*sc))); z['cp']=min(1,max(0,z['cp']+g(0,.15*sc))); n=eye(z['m'],z['cp'],0)
        k=rng.randrange(4); z['w']+=math.atan2(P[k][0]-n[0],P[k][1]-n[2])-math.atan2(P[k][0]-o[0],P[k][1]-o[2])
    elif u<.7: z['y']=min(115,max(85,z['y']+g(0,8*sc)))
    elif u<.92:
        k=rng.randrange(4); a,t,h=z['S'][k]; z['S'][k]=(a,t,min(TOP[k],max(LOW[k],h+g(0,60*sc)))) if a==1 else newst(k,rng,allow)
    else:
        k=rng.randrange(4); a,t,h=z['S'][k]; z['S'][k]=(a,(t+rng.choice([-2,2,rng.randrange(0,40,2)]))%40,h) if rng.random()<.7 else newst(k,rng,allow)
    return z
def chain(rng,mr,n,allow=(0,1,1,2),x=None,T0=120):
    best=(0,None)
    if x is None:
        c=[]
        for _ in range(60):
            y=rnd(rng,mr,allow); c.append((ev(y),_,y))
        q,_,x=max(c)
    else: q=ev(x)
    best=(q,x)
    for i in range(n):
        T=T0*(1-i/n)**1.5+3; z=step(x,rng,T,mr,allow); v=ev(z)
        if v>=q or rng.random()<math.exp((v-q)/T): x,q=z,v
        if q>best[0]: best=(q,x)
    return best
if __name__=='__main__':
    seed=int(sys.argv[1]); secs=float(sys.argv[2]); lo,hi=float(sys.argv[3]),float(sys.argv[4]); allow=tuple(int(c) for c in sys.argv[5]); out=sys.argv[6]; n=int(sys.argv[7]) if len(sys.argv)>7 else 4000
    rng=random.Random(seed); t=time.time(); B=[]; ne=0
    while time.time()-t<secs: b=chain(rng,(lo,hi),n,allow); ne+=n; B.append(b)
    B.sort(key=lambda b:-b[0]); pickle.dump(B,open(f'{out}_{seed}.p','wb')); print(seed,'chains',len(B),'ev/s',int(ne/(time.time()-t)),[b[0] for b in B[:6]])
