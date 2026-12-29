from drv import *
import os,random
from run7 import snap,back,value
# lot9.py TAG I OUT SECS SEED K NEED (K = which plan, 0 = best) : many real throws of the LAST apple around the best plan; every good state is saved with its inputs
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
def stick(c_,k): I,f0,Y=c_; return ('',(-17 if I>0 else 17) if k<abs(I) else 0,-Y if k>=f0 else 0)
def corr(Y): return .0061 if Y>=20 else .002
pl=[r_ for r_ in pickle.load(open('%s_%d.pool'%(tag,I),'rb')) if r_[1] and len(r_[1])==1]; pm_=max(r_[0] for r_ in pl); PL=[r_[1][0] for r_ in pl if r_[0]>pm_-70]
near='/srv/bz/w/lo%d.State'%os.getpid(); start=snap(P); st1='/srv/bz/w/ls%d.State'%os.getpid(); P.e.save(st1); S=[]; thrown=set(); nr=0; best=0; rnd_=0; PY,PP=.00433,.0042; NEED=float(sys.argv[7]) if len(sys.argv)>7 else 6600; RT=[]; BY=.045; OFF=[]
while time.time()-t0<secs:
    rnd_+=1; rated={}; back(P,st1,start); gy,gp_=rng.gauss(0,.008)+BY,rng.gauss(0,.01)-.015; turn(P,a[1]+gy,a[2]+gp_-.03,T0-11); P.settle(14); base=capS(P); base[0]['p']-=.00014; P.e.save(near); z=snap(P)
    P.settle(14); y0,p0=aim(P.e)[1:]; ci=max(-14,min(14,round((wr(a[1]-y0)-.0009*max(0,T0-P.T()))/PY))); off_=wr(a[1]-y0)/PY; OFF.append((round(off_),round((a[2]-p0)/PP),int(P.T()-T0))); BY=max(-.05,min(.2,BY+.4*(off_-4)*PY)); ref={}; f=0; g0=None      # one replay with a typical push: aim and step at every frame
    fr=max(5,T0-int(base[0]['T'])-14); sc=(ci,fr,22)
    while P.T()<T0+7:
        P.step(*stick(sc,f)); f+=1; E,y,p=aim(P.e); tc=P.T()
        if g0 and tc-1>=lt+47 and T0-6<=tc-1<=T0+5 and g0[2]>max(abs(ci)+3,fr): ref[g0[2]]=(tc-1,g0[0]+.0009,g0[1]-.0061)
        g0=(y,p,f)
    C={}
    for f,(T,y,p) in ref.items():
        for i_ in range(ci-6,ci+7):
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
        if V[i]<NEED-25 or time.time()-t0>secs: break
        T,y_,p_,f,i_,n_=C[i]; ok=False; tried=set(); bestv=0; DB=[]; i2=i_
        for Y,r_ in ((22,.40),(40,.85),(28,.55)):
            f0=int(round(f-n_/r_)) if n_ else 60
            for _ in range(4):
                f0=max(2,f0)
                if (f0,Y) in tried or (n_ and f0>f): break
                tried.add((f0,Y)); back(P,near,z); g0=None; ob=[]; kk=0
                while P.T()<T0+7:
                    P.step(*stick((i2,f0,Y),kk)); kk+=1; E,y,p=aim(P.e); tc=P.T()
                    if g0 and T0-6<=tc-1<=T0+6 and tc-1>=lt+47 and g0[2]>abs(i2)+3: ob.append((tc-1,g0[0]+.0009,g0[1]-corr(Y if f0<g0[2] else 14),g0[2]))
                    g0=(y,p,kk)
                nr+=1; me=[o_ for o_ in ob if o_[3]==f]; cand=[o_ for o_ in ob if min(max(abs(wr(q_[1]-o_[1]))/.007,abs(q_[2]-o_[2])/.006,abs(q_[0]-o_[0])/3.) for q_ in PL)<1 and o_[:3] not in rated]
                for o_ in cand: rated[o_[:3]]=value(base,o_[:3],[])
                if cand:
                    o_=max(cand,key=lambda o:rated[o[:3]]); v_=rated[o_[:3]]; bestv=max(bestv,v_)
                    if v_>=NEED-10:
                        ok=True; back(P,near,z); T,f=o_[0],o_[3]
                        for k in range(f): P.step(*stick((i2,f0,Y),k))
                        break
                if not me: break
                ep=me[0][2]-p_; ey=wr(me[0][1]-y_)/PY; DB.append((round(ey,2),round(ep/PP,2)))
                if abs(ey)>.6 and abs(i2-int(round(ey)))<15: i2-=int(round(ey)); tried.discard((f0,Y))
                d_=int(round(ep/PP/r_)); f0-=d_ or (0 if abs(ey)>.6 else 1 if ep>0 else -1)
            if ok or not n_: break
        if not ok and len(S)<4: print('   miss',i_-ci,n_,DB,flush=True)
        if not ok: S.append((round(V[i]),-round(bestv))); continue
        V[i]=v_
        P.step('A'); T1=P.T()-1
        while P.T()<T1+2: P.step()
        P.settle(14); c=capS(P); v=final(c,[])[0]; S.append((round(V[i]),round(v))); 
        if v>6560:
            inp_=list(P.inp); tf='/srv/bz/w/lt%d.State'%os.getpid(); P.e.save(tf); W=[]; Tp_=final(c,[])[2][0]
            turn(P,.115,-.35,Tp_-24)
            while P.T()<Tp_+8:
                P.step('Z')
                if P.done and P.T()-1>=Tp_-9:
                    d_=capS(P); w_=pano(eyeS(d_),mons(d_[0]))
                    if w_[0]: W.append((round(w_[0]),int(d_[0]['T']),round(float(w_[1][1]),3),round(float(w_[1][2]),3)))
            W.sort(reverse=True); rw=W[0][0] if W else 0; print('  %.0fs'%(time.time()-t0),'thrown: sim',round(V[i]),'after throw',round(v),'| in the game',W[:3],flush=True)
            if rw>6590 or rw>best:
                best=max(rw,best); nm='%s_%d_%d'%(out,I+1,rw); os.system('cp %s /srv/bz/w/%s.State'%(tf,nm)); pickle.dump((inp_,T1,[],v,c.tobytes(),W),open(nm+'.p','wb'))
            os.remove(tf)
P.e.close(); os.remove(near); os.remove(st1); print('replays',nr,'aim left to go (sideways, down, step)',OFF[:14]); print(rnd_,'camera approaches, best rating each',RT); print(len(S),'throws (sim, real; minus = aim not reached, best rated on the way)',S); print('best after throw',sorted([s[1] for s in S])[::-1][:12],'best in game',best)
