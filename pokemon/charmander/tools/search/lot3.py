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
DBG=seed==40; gy,gp_=rng.gauss(0,.01)+.045,rng.gauss(0,.008)-.015; turn(P,a[1]+gy,a[2]+gp_-.03,T0-11); print('wanted',round(a[1]+gy,3),round(a[2]+gp_,3),'have',np.round(aim(P.e)[1:],3),'T',P.T()); P.settle(14); base=capS(P); near='/srv/bz/w/lo%d.State'%os.getpid(); P.e.save(near); z=snap(P); b0=len(P.inp); tr=[]
while P.T()<T0+13: P.step(); E,y,p=aim(P.e); tr.append((P.T()-int(P.done),y,p))
y0,p0=tr[4][1:]; ci,cj=round(wr(a[1]-y0)/PX),round((a[2]-p0)/PX); print('aim off',ci,cj)
def path(g,n):
    for k in range(n): P.step('',(-25 if g[0]>0 else 25) if k<abs(g[0]) else 0,(14 if g[1]>0 else -14) if k<abs(g[1]) else 0)
G=[]; cells=[(0,0)]+[(ci+i,cj+j) for i,j in rng.sample([(i,j) for i in range(-7,8,2) for j in range(-7,8,2)],24)]; nc=0; tm=time.time(); keys={}
# 1) replay each stick path once and note the exact aim, cart place and step at every frame
for c_ in cells:
    if nc>=(22 if secs>40 else 12): break
    back(P,near,z); nc+=1; f=0; L_=max(abs(c_[0]),abs(c_[1]))
    while P.T()<T0+9:
        k=f; P.step('',(-25 if c_[0]>0 else 25) if k<abs(c_[0]) else 0,(14 if c_[1]>0 else -14) if k<abs(c_[1]) else 0); f+=1
        if f>=L_+4 and P.done and T0-7<=P.T()-1<=T0+8 and P.T()-1>=lt+46: E,y,p=aim(P.e); G.append((P.T()-1,y,p,f,c_[0],c_[1]))
# fit aim = f(cell) + g(step) and rate every reachable cell
Ts=sorted({g[0] for g in G}); 
def row(T,f,I,J): u,v=I/10.,J/10.; return [float(T==t) for t in Ts]+[u,v,u*u,u*v,v*v]
A_=np.array([row(g[0],g[3],g[4],g[5]) for g in G]); cy=np.linalg.lstsq(A_,np.array([wr(g[1]-y0) for g in G]),rcond=None)[0]; cp=np.linalg.lstsq(A_,np.array([g[2] for g in G]),rcond=None)[0]; ry=A_@cy-np.array([wr(g[1]-y0) for g in G]); rp=A_@cp-np.array([g[2] for g in G]); print('fit error yaw %.5f pitch %.5f'%(ry.std(),rp.std()),'px',cy[-5]/10,cp[-4]/10)
F_={}; 
for g in G: F_.setdefault(g[0],set()).add(g[3])
G=[]
for I in range(ci-12,ci+13):
    for J in range(cj-12,cj+13):
        for t in Ts:
            f=max(F_[t])
            if max(abs(I),abs(J))+4<=f: r_=np.array(row(t,f,I,J)); G.append((t,y0+r_@cy,r_@cp,f,I,J))
with mp.get_context('fork').Pool(1) as po: V=po.starmap(value,[(base,g[:3],rest) for g in G],chunksize=20)
od=sorted(range(len(G)),key=lambda i:-V[i]); print('paths',nc,'moments',len(G),'best simulated',[round(V[i]) for i in od[:10]],'%.0fs'%(time.time()-t0),flush=True); S=[]; best=0
# 2) throw the best ones for real
for i in od:
    if time.time()-t0>secs: break
    g=G[i]; back(P,near,z); path(g[4:],g[3]); T=P.T()-int(P.done); P.step('A')
    if T!=g[0]: print('slip',T,g[0])
    while P.T()<T+2: P.step()
    P.settle(14); c=capS(P); v=final(c,[])[0]; S.append((round(V[i]),round(v)))
    q=base.copy(); AN.dothr(vp(q),arr([g[:3]]).ctypes.data_as(dp)); cr.run(q,int(c[0]['T'])-int(q[0]['T'])); na=int(c[0]['na'])-1; nb=min(range(64 if len(q[0]['a'])>=64 else len(q[0]['a'])),key=lambda k:np.abs(q[0]['a'][k]['p']-c[0]['a'][na]['p']).sum() if q[0]['a'][k]['on'] else 1e9)
    if len(S)<=6: print('   sim %d real %d'%S[-1],'apple dp',np.round(c[0]['a'][na]['p']-q[0]['a'][nb]['p'],2),'dv',np.round(c[0]['a'][na]['v']-q[0]['a'][nb]['v'],3),'cart %.5f'%(c[0]['p']-q[0]['p']),'crowd %.2f'%max(math.hypot(m['x']-n['x'],m['z']-n['z']) for m,n in zip(c[0]['c'],q[0]['c'])),flush=True)
    if v>6590 or v>best:
        best=max(v,best); nm='%s_%d_%d'%(out,I+1,round(v)); P.e.save('/srv/bz/w/%s.State'%nm); pickle.dump((list(P.inp),T,[],v,c.tobytes()),open(nm+'.p','wb')); print('  %.0fs'%(time.time()-t0),nm,'sim',round(V[i]),g,flush=True)
P.e.close(); os.remove(near); print(len(S),'throws (sim, real)',S); print('best',sorted([s[1] for s in S])[::-1][:12])
