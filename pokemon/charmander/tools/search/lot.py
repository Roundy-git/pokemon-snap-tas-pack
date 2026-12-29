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
G=[]; y0,p0=tr[4][1:]; ci,cj=round(wr(a[1]-y0)/PX),round((a[2]-p0)/PX)
for f,(T,y,p) in enumerate(tr):
    if T<max(lt+46,T0-6) or T>T0+8: continue
    for di in range(-6,7):
        for dj in range(-4,5):
            i,j=ci+di,cj+dj
            if max(abs(i),abs(j))+5<=f+1: G.append((T,y+i*PX,p+j*PX,f,i,j))
with mp.get_context('fork').Pool(1) as po: V=po.starmap(value,[(base,g[:3],rest) for g in G],chunksize=40)
d={(g[3],g[4],g[5]):v for v,g in zip(V,G)}
W=[np.mean([d.get((g[3]+q,g[4]+i,g[5]+j),v*.97) for q in(-1,0,1) for i in(-1,0,1) for j in(-1,0,1)]) for v,g in zip(V,G)]
od=sorted(range(len(G)),key=lambda i:-(.35*W[i]+.65*V[i])); print('grid',len(G),'aim off',ci,cj,'max',round(max(V)),'smooth best',[round(W[i]) for i in od[:4]],'%.0fs'%(time.time()-t0),flush=True); done=set(); S=[]; top=[]; q=0
while time.time()-t0<secs:
    i=od[min(len(od)-1,int(rng.expovariate(1/70.)))] if q%3 or not top else rng.choice([k for k in range(len(G)) if max(abs(G[k][3]-top[0][1][3]),abs(G[k][4]-top[0][1][4]),abs(G[k][5]-top[0][1][5]))<=1])
    q+=1
    if i in done: continue
    done.add(i); g=G[i]; back(P,near,z)
    for k in range(g[3]+1): P.step('',(-25 if g[4]>0 else 25) if k<abs(g[4]) else 0,(14 if g[5]>0 else -14) if k<abs(g[5]) else 0)
    T=P.T(); P.step('A')
    while P.T()<T+2: P.step()
    P.settle(14); c=capS(P); v=final(c,[])[0]; S.append(round(v))
    if v>6580 or (top and v>top[0][0]) or not top:
        nm='%s_%d_%d'%(out,I+1,round(v)); P.e.save('/srv/bz/w/%s.State'%nm); pickle.dump((list(P.inp),T,[],v,c.tobytes()),open(nm+'.p','wb')); top.append((v,g,nm)); top.sort(key=lambda t:-t[0]); print('  %.0fs'%(time.time()-t0),nm,g,flush=True)
P.e.close(); os.remove(near); S.sort(); print(len(S),'throws, best',S[::-1][:12])
