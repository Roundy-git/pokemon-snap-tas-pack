from photo import *
import random,os
# sh4.py STATE YAW PIT TP SECS SEED WAITS : fine grid of zoom aims / zoom leads, straight shutter (no nudges), few waits each
n,yaw,pit,Tp,secs,seed=sys.argv[1],*map(float,sys.argv[2:7]); W=[int(w) for w in sys.argv[7].split(',')]; SC=float(os.environ.get('SC','1')); t0=time.time(); x=pickle.load(open(n+'.p','rb')); st='/srv/bz/w/%s.State'%n; P=L('s4'+n+str(int(seed)),st,secs+60); rng=random.Random(int(seed)); R=[]; B=[]
def steer(P,yaw,pit,Tz,T1):
    px=py=0
    while P.T()<T1:
        k=P.T()-Tz; y,p=view_(P)
        if k<9: P.step('Z'); continue
        ex=-wr(yaw-y)/.0003125; ey=(pit-p)/.0001875; X=max(-70,min(70,ex*.5)); V=max(-70,min(70,ey*.5)); X=max(px-12,min(px+12,X)); V=max(py-12,min(py+12,V)); px,py=X,V
        P.step('Z',int(X) if abs(X)>=7 else 0,int(V) if abs(V)>=7 else 0)
def flush():
    for (c,b,inp,T,a),o in zip(B,prun([b[1] for b in B],n=2)): R.append((o['score'],T,c,np.round(a,4),o['clr'][:6],o['tot'][:6],inp,b,o))
    B.clear()
q='/srv/bz/w/s4%d.State'%os.getpid()
while time.time()-t0<secs:
    c=(yaw+SC*rng.uniform(-.012,.012),pit+SC*rng.uniform(-.008,.008),rng.randint(22,31)); P.e.load(st); P.inp=list(x[0]); P.lt=x[1]; P.pe=None; P.e.vrh=[]; P.fr=[]; Tz=int(Tp-c[2]); prep(P,c[0],c[1],Tz); steer(P,c[0],c[1],Tz,Tp-9); P.e.save(q); I0=list(P.inp)
    for w in W:
        P.e.load(q); P.inp=list(I0)
        for j in range(w): P.step('Z')
        T=P.T(); a=view_(P); P.step('Z A'); P.step('Z A'); inp=list(P.inp)
        for _ in range(6): P.step('Z')
        B.append((c+(w,),bytes(P.e.rd(0x800B0598,0x3a0)),inp,T,a))
    if len(B)>=8: flush()
if B: flush()
P.e.close(); os.remove(q); R.sort(key=lambda r:-r[0]); print(len(R),'shots')
for r in R[:7]: print(r[0],'T',r[1],'zoom',np.round(r[2],4),'aim',r[3],r[4],r[5],'same',r[8]['same'])
pickle.dump(R[:20],open('sw_%s_%d.p'%(n,int(seed)),'wb'))
