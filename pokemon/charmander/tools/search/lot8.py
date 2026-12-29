from drv import *
import os,random
from run7 import snap,back,value
# lot.py TAG I OUT SECS SEED [k] : many real throws of the LAST apple around the best plan; every good state is saved with its inputs
tag,I,out,secs,seed=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),int(sys.argv[5]); kk=int(sys.argv[6]) if len(sys.argv)>6 else 0
t0=time.time(); rng=random.Random(seed); inp,lt=pickle.load(open('%s_%d.p'%(tag,I),'rb'))[:2]; st='/srv/bz/w/%s_%d.State'%(tag,I)
r=distinct([x for x in pickle.load(open('%s_%d.pool'%(tag,I),'rb')) if x[1]],kk+1)[-1]; a=r[1][0]; rest=r[1][1:]; T0=int(a[0]); print(round(r[0]),r[1])
P=L('lo%s%d'%(tag,seed),st,secs+90); P.inp=list(inp); P.lt=lt; [P.step() for _ in range(6)]; P.settle(14); PX=.00433
def turn(P,yaw,pit,T):
    """smooth swing, then close the last cursor pixels with small nudges (stick below ~16 does nothing)"""
    px=py=0
    while P.T()<T:
        if DBG: print(P.T(),np.round(aim(P.e)[1:],3),P.inp[-1])
        E,y,p=aim(P.e); dy,dq=wr(yaw-y),pit-p
        if max(abs(dy),abs(dq))<.035:
            return
        x=max(-72,min(72,-dy*900)); v=max(-72,min(72,dq*900)); x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
        P.step('',int(x) if abs(x)>=16 else (int(math.copysign(20,-dy)) if abs(dy)>.006 else 0),int(v) if abs(v)>=12 else (int(math.copysign(14,dq)) if abs(dq)>.006 else 0))
DBG=False
def stick(c_,k): I,f0,Y=c_; return ('',(-25 if I>0 else 25) if k<abs(I) else 0,-Y if k>=f0 else 0)
def corr(Y): return .0061 if Y>=20 else .002
pl=[r_ for r_ in pickle.load(open('%s_%d.pool'%(tag,I),'rb')) if r_[1] and len(r_[1])==1]; pm_=max(r_[0] for r_ in pl); PL=[r_[1][0] for r_ in pl if r_[0]>pm_-70]
near='/srv/bz/w/lo%d.State'%os.getpid(); start=snap(P); st1='/srv/bz/w/ls%d.State'%os.getpid(); P.e.save(st1); S=[]; thrown=set(); best=0; rnd_=0; PY,PP=.00433,.0042; NEED=float(sys.argv[7]) if len(sys.argv)>7 else 6600; RT=[]
while time.time()-t0<secs:
    rnd_+=1; back(P,st1,start); gy,gp_=rng.gauss(0,.012)+.045,rng.gauss(0,.01)-.015; turn(P,a[1]+gy,a[2]+gp_-.03,T0-11); P.settle(14); base=capS(P); base[0]['p']-=.00014; P.e.save(near); z=snap(P)
    P.settle(14); y0,p0=aim(P.e)[1:]; ci=max(-14,min(14,round(wr(a[1]-y0)/PY)-1)); ref={}; f=0; g0=None      # one replay with a typical push: aim and step at every frame
    fr=max(5,T0-int(base[0]['T'])-14); sc=(ci,fr,22)
    while P.T()<T0+7:
        P.step(*stick(sc,f)); f+=1; E,y,p=aim(P.e); tc=P.T()
        if g0 and tc-1>=lt+47 and T0-6<=tc-1<=T0+5 and g0[2]>max(abs(ci)+3,fr): ref[g0[2]]=(tc-1,g0[0]+.0009,g0[1]-.0061)
        g0=(y,p,f)
    C={}
    for f,(T,y,p) in ref.items():
        for i_ in range(ci-4,ci+5):
            if abs(i_)+4>f: continue
            for m_ in range(-9,10):
                n_=round((f-fr)*.42)+m_
                if n_<0: continue
                y_,p_=y+(i_-ci)*PY,p-m_*PP
                if min(max(abs(wr(q_[1]-y_))/.007,abs(q_[2]-p_)/.006,abs(q_[0]-T)/3.) for q_ in PL)<1: C.setdefault((T,i_,n_),(T,y_,p_,f,i_,n_))
    C=list(C.values()); 
    if not C: continue
    V=[value(base,c[:3],[]) for c in C]; od=sorted(range(len(C)),key=lambda i:-V[i]); RT.append(round(V[od[0]]))
    for i in od[:6]:
        if V[i]<NEED or time.time()-t0>secs: break
        T,y_,p_,f,i_,n_=C[i]; ok=False; tried=set(); bestv=0; DB=[]
        for Y,r_ in ((22,.40),(40,.85),(28,.55)):
            f0=int(round(f-n_/r_)) if n_ else 60
            for _ in range(4):
                f0=max(2,f0)
                if (f0,Y) in tried or (n_ and f0>f): break
                tried.add((f0,Y)); back(P,near,z)
                for k in range(f): P.step(*stick((i_,f0,Y),k))
                E,y,p=aim(P.e); ep=p-corr(Y if f0<=f else 14)-p_; g=(T,y+.0009,p-corr(Y if f0<=f else 14)); v_=value(base,g,[]) if abs(ep)<.013 else 0; bestv=max(bestv,v_); DB.append((round(wr(y+.0009-y_)/PY,2),round(ep/PP,2)))
                if v_>=NEED-10 and g not in thrown: ok=True; thrown.add(g); break
                d_=int(round(ep/PP/r_)); f0-=d_ or (1 if ep>0 else -1)
            if ok or not n_: break
        if not ok and len(S)<4: print('   miss',i_-ci,n_,DB,flush=True)
        if not ok: S.append((round(V[i]),-round(bestv))); continue
        V[i]=v_
        P.step('A'); T1=P.T()-1
        while P.T()<T1+2: P.step()
        P.settle(14); c=capS(P); v=final(c,[])[0]; S.append((round(V[i]),round(v))); 
        if v>6590 or v>best:
            best=max(v,best); nm='%s_%d_%d'%(out,I+1,round(v)); P.e.save('/srv/bz/w/%s.State'%nm); pickle.dump((list(P.inp),T1,[],v,c.tobytes()),open(nm+'.p','wb')); print('  %.0fs'%(time.time()-t0),nm,'sim',round(V[i]),'slip',T1-T,flush=True)
P.e.close(); os.remove(near); os.remove(st1); print(rnd_,'camera approaches, best rating each',RT); print(len(S),'throws (sim, real; minus = aim not reached, best rated on the way)',S); print('best',sorted([s[1] for s in S])[::-1][:12])
