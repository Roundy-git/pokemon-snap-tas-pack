from photo import *
import random,struct
# sh3.py STATE YAW PIT TP ZOOMLEAD SECS SEED GAP (GAP = pause length in frames, 0 = no pause; an odd gap shifts which steps can be photographed)
# as sh2.py : fire the shutter for real at many moments/aims from one zoomed state, keep the best record
def snap(P): return (list(P.inp),dict(P.vy),P.pe,P.cv,list(getattr(P,'fr',[])),list(getattr(P.e,'vrh',[])))
def back(P,path,z): P.e.load(path); P.inp=list(z[0]); P.vy=dict(z[1]); P.pe=z[2]; P.cv=z[3]; P.fr=list(z[4]); P.e.vrh=list(z[5])
n,yaw,pit,Tp,dz,secs,seed=sys.argv[1],*map(float,sys.argv[2:8]); t0=time.time(); x=pickle.load(open(n+'.p','rb')); st='/srv/bz/w/%s.State'%n; P=L('sw'+n,st,secs+60); P.inp=list(x[0]); P.lt=x[1]; Tz=int(Tp-dz); GAP=int(sys.argv[8]) if len(sys.argv)>8 else 0
if GAP:
    S0=np.frombuffer(x[4],cr.SM).copy(); q_=S0.copy(); PP={}
    while q_[0]['T']<Tp: cr.run(q_,1); PP[int(q_[0]['T'])]=float(q_[0]['p'])
    P.wait(4); p0=gp(P); P.step('Start'); [P.step() for _ in range(GAP)]; P.step('Start'); P.step('Start'); n_=0
    while gp(P)==p0 and n_<90: P.step(); n_+=1
    P.wait(3) if 0 else [P.step() for _ in range(3)]; raw=P.T; g_=gp(P); D=raw()-min(PP,key=lambda t:abs(PP[t]-g_)); P.T=lambda: raw()-D; print('pause: resumed after',n_,'offset',D,'step',P.T(),flush=True)
er=prep(P,yaw,pit,Tz)
px=py=0
while P.T()<Tp-9:
    k=P.T()-Tz; y,p=view_(P)
    if k<9: P.step('Z'); continue
    ex=-wr(yaw-y)/.0003125; ey=(pit-p)/.0001875; X=max(-70,min(70,ex*.5)); V=max(-70,min(70,ey*.5)); X=max(px-12,min(px+12,X)); V=max(py-12,min(py+12,V)); px,py=X,V
    P.step('Z',int(X) if abs(X)>=7 else 0,int(V) if abs(V)>=7 else 0)
q='/srv/bz/w/sw%s_%d.State'%(n,os.getpid()); P.e.save(q); z=snap(P); print('ready T',P.T(),'aim',np.round(view_(P),4),'%.0fs'%(time.time()-t0),flush=True)
rng=random.Random(int(seed)); R=[]; TR=[(w,0,0) for w in range(2,16)]; B=[]
def flush():
    O=prun([b[1] for b in B],n=2)
    for (t,b,inp,T,a),o in zip(B,O): R.append((o['score'],T,t,np.round(a,4),o['clr'][:6],o['tot'][:6],inp,b,o))
    B.clear()
i=0
while time.time()-t0<secs:
    if i<len(TR): t=TR[i]
    else:
        if B: flush()
        R.sort(key=lambda r:-r[0]); g=R[rng.randrange(min(5,len(R)))][2]; t=(max(1,g[0]+rng.choice([-1,0,0,0,1])),g[1]+rng.choice([rng.randint(-30,30),rng.randint(-90,90)]),g[2]+rng.choice([rng.randint(-30,30),rng.randint(-60,60)]))
    i+=1; back(P,q,z); kx,ky=t[1],t[2]; w=t[0]
    for j in range(w):
        f=lambda k:(int(max(-60,min(60,k))) if abs(k)>=7 else 0) ; 
        P.step('Z',f(kx) if j<6 else 0,f(ky) if j<6 else 0)
    T=P.T(); a=view_(P); P.step('Z A'); P.step('Z A'); inp=list(P.inp)
    for _ in range(6): P.step('Z')
    B.append((t,bytes(P.e.rd(0x800B0598,0x3a0)),inp,T,a))
    if len(B)>=8 or i==len(TR): flush()
if B: flush()
R.sort(key=lambda r:-r[0]); P.e.close(); os.remove(q); print(len(R),'shots')
for r in R[:8]: print(r[0],'T',r[1],r[2],r[3],r[4],r[5],'same',r[8]['same'])
print('frames',sorted({struct.unpack('>f',r[7][0x24+24*k:0x28+24*k])[0] for r in R for k in range(6) if (struct.unpack('>I',r[7][0x20+24*k:0x24+24*k])[0]>>13)&63==8}),'by wait',{w:max(r[0] for r in R if r[2][0]==w) for w in sorted({r[2][0] for r in R})}); pickle.dump(R[:20],open('sw_%s_%d.p'%(n,int(seed)),'wb'))
