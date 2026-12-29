# evolve full photos, seeded from photos really taken by the bot
from s1 import *
import random,glob; sd=int(sys.argv[1]); random.seed(sd); t0=time.time()
f='/tmp/w/hunt.p'
if os.path.exists(f): A=pickle.load(open(f,'rb'))
else:
    A=[]
    for r in pickle.load(open('/tmp/w/scored_m1.p','rb')):
        for p,q,s in zip(r['ph'],r['sc'],r['shots']):
            if q[0]>=4440: E=struct.unpack('>3f',p[8:20]); A.append((q[0]+q[4]/max(q[5],1),q,(E[0],s[3],s[1],None),p))
def ids(p): return [struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19 for i in range(12)]
def idx(p):
    m=[i for i in range(12) if ids(p)[i]==52]; z=[getpk(p,i)[1:4] for i in m]
    m1=next(i for i,q in zip(m,z) if q[0]<-1700); m2=next(i for i,q in zip(m,z) if abs(q[0]+450)<5); return m1,m2
EX=None
def mut(a):
    p=a[3]; s=random.choice([.1,.3,.8,1.6]); m1,m2=idx(p); E=struct.unpack('>3f',p[8:20]); at=struct.unpack('>3f',p[20:32]); d=[at[i]-E[i] for i in range(3)]
    yaw=math.atan2(d[0],d[2]); pit=math.asin(max(-1,min(1,d[1]/math.dist(at,E))))
    x=max(-2126,min(-2098,E[0]+random.gauss(0,3*s))); e0=eye_at(E[0]); e1=eye_at(x); E2=[E[i]+e1[i]-e0[i] for i in range(3)]
    px=math.radians(30/48); yaw+=random.gauss(0,.8*s)*px; pit+=random.gauss(0,.8*s)*px
    # keep M1 framed when the cart moves
    q=getpk(p,m1)[1:4]; yaw+=math.atan2(q[0]-E2[0],q[2]-E2[2])-math.atan2(q[0]-E[0],q[2]-E[2])
    at2=[E2[0]+20*math.cos(pit)*math.sin(yaw),E2[1]+20*math.sin(pit),E2[2]+20*math.cos(pit)*math.cos(yaw)]
    b=getpk(p,m1)[0]+random.gauss(0,1.5*s); t=(getpk(p,m2)[0]+random.gauss(0,1.5*s))%50
    return setpk(setpk(setf(p,8,*E2,*at2),m1,t=b),m2,t=t),(x,t,b,None)
n0=len(A)
while time.time()-t0<float(sys.argv[2]):
    top=sorted(A,key=lambda a:-a[0])[:random.choice([25,80,250])]; G=[mut(random.choice(top)) for _ in range(300)]; r=prun([g[0] for g in G],n=4)
    for (p,g),a in zip(G,r):
        o=sorted([i for i in range(12) if a['tot'][i]],key=lambda i:-a['tot'][i])[:2]
        if len(o)<2: continue
        c=(a['clr'][o[0]],a['tot'][o[0]],a['clr'][o[1]],a['tot'][o[1]]); A.append((a['score']-a['same']+min(1,c[2]/c[3])*((c[2]-4)*.8/764+.2)*1000 if c[2]>=4 else a['score'],(a['score'],a['same'])+c,g,p))
new=A[n0:]; A.sort(key=lambda a:-a[0]); pickle.dump(A[:3000],open(f,'wb')); print('new',len(new),{k:sum(a[1][0]>=k for a in new) for k in(4470,4480,4490,4500,4510,4520,4530)})
for a in A[:5]: print(round(a[0],1),a[1],[v and round(v,1) for v in a[2]])
