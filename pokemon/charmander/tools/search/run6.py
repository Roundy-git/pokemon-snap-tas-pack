from drv import *
logic=0
import random
def value(s,x,rest):
    r=[list(a) for a in rest]
    if r and r[0][0]<x[0]+47: r[0][0]=x[0]+47
    return evalx(s,[x]+r)[0]
def snap(P): return (list(P.inp),dict(P.vy),P.pe,P.cv,list(getattr(P,'fr',[])),list(getattr(P.e,'vrh',[])),set(cr.BOUNCED),P.done,P.frz)
def back(P,path,z): P.e.load(path); P.inp=list(z[0]); P.vy=dict(z[1]); P.pe=z[2]; P.cv=z[3]; P.fr=list(z[4]); P.e.vrh=list(z[5]); cr.BOUNCED.clear(); cr.BOUNCED.update(z[6]); P.done,P.frz=z[7:]
def go(tag,st,inp,plan,lt,i0,eps=6,lim=95,out=None,win=10):
    t0=time.time(); P=L(tag,st,150); P.inp=list(inp); P.lt=lt; pre=(len(P.inp),dict(P.vy),P.pe,P.cv); [P.step() for _ in range(6)]; P.settle(); st0=capS(P); a=plan[0]; rest=plan[1:]; T0=int(a[0]); best=(0,); SA=[]; rng=random.Random(int(time.time())); vals=[]
    z_=st0.copy(); AN.dothr(vp(z_),arr([a]).ctypes.data_as(dp)); AN.pmin.restype=ct.c_double; pm=AN.pmin(ct.c_double(float(z_[0]['p'])),ct.c_double(a[1])); a=(a[0],a[1],max(a[2],pm)); print('  lowest aim there %.3f, using %.3f'%(pm,a[2]))
    w0=max(T0-win,lt+46); q0=capS(P); AN.doaim(vp(q0),ct.c_double(a[1]))
    if q0[0]['cf']: P.step('C_Left' if wr(a[1]-aim(P.e)[1])>0 else 'C_Right'); P.wait(18); print('  C turn')
    P.aimat(a[1],a[2],w0-14); near='/srv/bz/w/%s_near%d.State'%(tag,__import__('os').getpid()); P.e.save(near); nr=snap(P)
    for k in range(40):
        if time.time()-t0>(38 if rest else 30): break
        if k: back(P,near,nr)
        P.aimat(a[1]+rng.gauss(0,.002)*(k>0),a[2]+rng.gauss(0,.002)*(k>0),w0-4); P.settle(); base=capS(P)
        if k==0: cr.run(q0,P.T()-int(q0[0]['T'])); print('  base: cart %.4f crowd'%(base[0]['p']-q0[0]['p']),cmpS(base,q0),'plan from sim %.0f from game %.0f'%(value(q0,a,rest),value(base,a,rest)),flush=True)
        nz=9
        if abs(wr(aim(P.e)[1]-a[1]))>.04 or abs(aim(P.e)[2]-a[2])>.04: P.aimat(a[1],a[2],P.T()+14)
        te=max(T0+win,P.T()+12)
        while P.T()<te:
            E,y,p=aim(P.e); T=P.T(); d=wr(y-a[1]),p-a[2]
            if T>=lt+46 and abs(d[0])<.05 and abs(d[1])<.05 and nz>=4 and (P.done or P.frz):
                v=value(base,(T,y,p),rest); vals.append(v); SA.append((v,(T,y,p),list(P.inp),base))
                if v>best[0]: best=(v,list(P.inp),T,y,p)
            x=0;z=0; r=rng.random()
            if r<.45: x=(1 if d[0]>0 else -1)*rng.choice((7,8,9,11)) if abs(d[0])>.0015 or rng.random()<.5 else 0
            elif r<.9: z=(-1 if d[1]>0 else 1)*rng.choice((7,8,9,11))
            if nz<4: x=z=0
            nz=0 if x or z else nz+1
            P.step('',x,z)
    if SA:
        SA.sort(key=lambda z:-z[0]); K=SA[:8]+rng.sample(SA[8:],min(16,len(SA[8:]))) if len(SA)>8 else SA; J=[]
        for z in K:
            q=z[3].copy(); ok=AN.dothr(vp(q),arr([z[1]]).ctypes.data_as(dp)); J.append((q.tobytes(),rng.randrange(9999),2.2,rest or None,60,int(z[1][0])+47))
        with mp.get_context('fork').Pool(2) as po: R=po.map(job,J,chunksize=1)
        od=sorted(range(len(K)),key=lambda i:-R[i][0]); print('  samples',len(vals),'re-planned',[(round(K[i][0]),round(R[i][0])) for i in od[:8]],'%.0fs'%(time.time()-t0),flush=True)
        # throw the best tries for real and re-plan from the real result
        F=[]; m0=len(nr[0])
        for i in od:
            if time.time()-t0>(78 if rest else 95): break
            back(P,near,nr)
            for j in K[i][2][m0:]: P.step(*j)
            if P.T()!=K[i][1][0]: print('   replay slip',P.T(),K[i][1][0]); continue
            P.step('A'); 
            while P.T()<K[i][1][0]+2: P.step()
            P.settle(); c=capS(P); f='/srv/bz/w/%s_try%d_%d.State'%(tag,__import__('os').getpid(),len(F)); P.e.save(f); F.append((c,f,list(P.inp),K[i][1][0],R[i][1],final(c,R[i][1])[0]))
        P.e.close(); print('  real throws',len(F),'worth',[round(x[5]) for x in F],'%.0fs'%(time.time()-t0),flush=True)
        with mp.get_context('fork').Pool(2) as po: Q=po.map(job,[(x[0].tobytes(),rng.randrange(9999),1.5,list(x[4]) or None,60,x[3]+47) for x in F],chunksize=1)
        V=[max((x[5],x[4]),(q[0],q[1]),key=lambda z:z[0]) for x,q in zip(F,Q)]; o=max(range(len(F)),key=lambda i:V[i][0]); x=F[o]
        import os
        tg='%s_%d'%(out or tag,i0+1); os.system('cp %s /srv/bz/w/%s.State; rm -f /srv/bz/w/%s_try%d_*.State %s'%(x[1],tg,tag,os.getpid(),near)); pickle.dump((x[2],x[3],V[o][1],V[o][0],x[0].tobytes()),open(tg+'.p','wb')); print('  re-planned from real',sorted([round(v[0]) for v in V])[::-1],'throws left',len(V[o][1]),'%.0fs'%(time.time()-t0)); print('  real state after throw: rest scores %.0f'%V[o][0]); return V[o][0]
    print('  aim now',aim(P.e)[1:],'wanted',a); P.e.close(); return 0
def robust(s,r,n=24,seed=0):
    # expected score when the next throw comes out slightly different
    rng=np.random.default_rng(seed); a=r[1][0]; V=[]
    for i in range(n):
        z=s.copy(); z[0]['p']+=rng.normal()*.0003; V.append(value(z,(a[0]+int(rng.integers(-1,2)),a[1]+rng.normal()*.001,a[2]+rng.normal()*.001),r[1][1:]))
    V=np.sort(V); return V[-n//3:].mean(),V.mean()
if __name__=='__main__':
    # run5.py TAG I [k] [OUT]; I=0 starts from s2 with pool file TAG_0.pool
    tag,i=sys.argv[1],int(sys.argv[2]); k=int(sys.argv[3]) if len(sys.argv)>3 else -1; out=sys.argv[4] if len(sys.argv)>4 else None
    Rp=[x for x in pickle.load(open('%s_%d.pool'%(tag,i),'rb')) if x[1]]; s_=load('s2.p') if i==0 else load('%s_%d.st'%(tag,i))
    if k>=0: r=distinct(Rp,k+1)[-1]
    else:
        C=[(robust(s_,x),x) for x in distinct(Rp,16)]; C.sort(key=lambda c:-c[0][0]-.0*c[0][1]); print('robust',[(round(x[0]),round(c[0]),round(c[1]),len(x[1])) for c,x in C[:6]]); r=C[min(-k-1,len(C)-1)][1] if k>-3 else max(C[2:] or C,key=lambda c:c[1][0])[1]
    print(desc(r))
    if i==0: inp,lt,st=pickle.load(open('s2.inp','rb')),5740,'/srv/bz/w/s2.State'
    else: inp,lt=pickle.load(open('%s_%d.p'%(tag,i),'rb'))[:2]; st='/srv/bz/w/%s_%d.State'%(tag,i)
    go(tag,st,inp,list(r[1]),lt,i,out=out)
