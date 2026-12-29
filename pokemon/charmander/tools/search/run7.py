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
    t0=time.time(); P=L(tag,st,150); P.inp=list(inp); P.lt=lt; sn=snap(P); [P.step() for _ in range(6)]; P.settle(14); st0=capS(P); a=plan[0]; rest=plan[1:]; T0=int(a[0]); best=(0,); SA=[]; rng=random.Random(int(time.time())); vals=[]
    z_=st0.copy(); AN.dothr(vp(z_),arr([a]).ctypes.data_as(dp)); AN.pmin.restype=ct.c_double; pm=AN.pmin(ct.c_double(float(z_[0]['p'])),ct.c_double(a[1])); a=(a[0],a[1],max(a[2],pm)); print('  lowest aim there %.3f, using %.3f'%(pm,a[2]))
    w0=max(T0-win,lt+46); q0=capS(P); AN.doaim(vp(q0),ct.c_double(a[1]))
    if q0[0]['cf']: P.step('C_Left' if wr(a[1]-aim(P.e)[1])>0 else 'C_Right'); P.wait(18); print('  C turn')
    P.aimat(a[1],a[2],w0-14); near='/srv/bz/w/%s_near%d.State'%(tag,__import__('os').getpid()); P.e.save(near); nr=snap(P)
    PX=.00433; W=12; NEAR=[]; CAND=[]
    for k in range(3 if rest else 4):
        if time.time()-t0>32: break
        if k: back(P,st,(inp,*sn[1:])); P.aimat(a[1]+rng.gauss(0,.012),a[2]+rng.gauss(0,.012),w0-14); near=near+'k'; P.e.save(near); nr=snap(P)
        P.aimat(a[1],a[2],w0-6); P.settle(14); 
        for _ in range(3): P.step()
        P.settle(14); base=capS(P); b0=list(P.inp); tr=[]
        while P.T()<max(T0+W,P.T()+0) or len(tr)<12:
            P.step(); E,y,p=aim(P.e); tr.append((P.T()-int(P.done),y,p,P.done or P.frz,snap(P)[0][-1]))
            if len(tr)>40: break
        NEAR.append((near,nr,b0)); d0=(wr(a[1]-tr[4][1]),a[2]-tr[4][2]); ci,cj=round(d0[0]/PX),round(d0[1]/PX); G=[]
        for f,(T,y,p,ok,_) in enumerate(tr):
            if not ok or T<lt+46: continue
            for di in range(-5,6):
                for dj in range(-5,6):
                    I,J=ci+di,cj+dj
                    if max(abs(I),abs(J))+5<=f+1: G.append((T,y+I*PX,p+J*PX,f,I,J))
        with mp.get_context('fork').Pool(2) as po: V=po.starmap(value,[(base,g[:3],rest) for g in G],chunksize=40)
        CAND+=[(v,g,k,base) for v,g in zip(V,G)]; print('  approach',k,'aim',np.round(aim(P.e)[1:],3),'options',len(G),'best',sorted([round(v) for v in V])[::-1][:5],'%.0fs'%(time.time()-t0),flush=True)
    if CAND:
        CAND.sort(key=lambda z:-z[0]); vals=CAND; n1=18; K=[]
        for z in CAND[:n1]+rng.sample(CAND[n1:],min(18 if rest else 6,len(CAND[n1:]))):
            v,g,k,base=z; inp_=list(NEAR[k][2])
            for q in range(g[3]+1):
                I,J=g[4],g[5]; inp_.append(('',(-25 if I>0 else 25) if q<abs(I) else 0,(14 if J>0 else -14) if q<abs(J) else 0))
            K.append((v,g[:3],inp_,base,k))
        J=[]
        for z in K:
            q=z[3].copy(); AN.dothr(vp(q),arr([z[1]]).ctypes.data_as(dp)); J.append((q.tobytes(),rng.randrange(9999),1.5,rest or None,60,int(z[1][0])+47))
        with mp.get_context('fork').Pool(2) as po: R=po.map(job,J,chunksize=1)
        R=[max(x,(z[0],rest),key=lambda q:q[0]) for x,z in zip(R,K)]
        od=sorted(range(len(K)),key=lambda i:-R[i][0]); print('  re-planned',[(round(K[i][0]),round(R[i][0])) for i in od[:8]],'%.0fs'%(time.time()-t0),flush=True)
        # throw the best tries for real and re-plan from the real result
        F=[]; 
        for i in od:
            if time.time()-t0>(100 if rest else 130): break
            nf,nz_,_=NEAR[K[i][4]]; back(P,nf,nz_)
            for j in K[i][2][len(nz_[0]):]: P.step(*j)
            if P.T()-int(P.done)!=K[i][1][0]: print('   replay slip',P.T(),K[i][1][0]); continue
            ra=aim(P.e)[1:]; P.step('A')
            while P.T()<K[i][1][0]+2: P.step()
            P.settle(14); c=capS(P); f='/srv/bz/w/%s_try%d_%d.State'%(tag,__import__('os').getpid(),len(F)); P.e.save(f); F.append((c,f,list(P.inp),K[i][1][0],R[i][1],final(c,R[i][1])[0],round(R[i][0]),round(wr(ra[0]-K[i][1][1]),4),round(ra[1]-K[i][1][2],4))); pickle.dump([(y[2],y[3],y[4],y[5],y[0].tobytes(),y[1]) for y in F],open('%s_%d.tries'%(out or tag,i0+1),'wb'))
        P.e.close(); print('  real throws',len(F),'(real, sim, aim error)',[(round(x[5]),)+x[6:] for x in F],'%.0fs'%(time.time()-t0),flush=True)
        with mp.get_context('fork').Pool(2) as po: Q=po.map(job,[(x[0].tobytes(),rng.randrange(9999),1.5,list(x[4]) or None,60,x[3]+47) for x in F],chunksize=1)
        V=[max((x[5],x[4]),(q[0],q[1]),key=lambda z:z[0]) for x,q in zip(F,Q)]; o=max(range(len(F)),key=lambda i:V[i][0]); x=F[o]
        import os
        for n_,i_ in enumerate(sorted(range(len(F)),key=lambda i:-F[i][5] if True else 0)[:3]):   # best states with nothing changed in the plan
            y_=F[i_]; f0=final(y_[0],[])[0]; tt='%s_%d_t%d'%(out or tag,i0+1,n_); os.system('cp %s /srv/bz/w/%s.State'%(y_[1],tt)); pickle.dump((y_[2],y_[3],y_[4],y_[5],y_[0].tobytes()),open(tt+'.p','wb'))
        tg='%s_%d'%(out or tag,i0+1); os.system('cp %s /srv/bz/w/%s.State; rm -f /srv/bz/w/%s_try%d_*.State %s*'%(x[1],tg,tag,os.getpid(),NEAR[0][0])); pickle.dump((x[2],x[3],V[o][1],V[o][0],x[0].tobytes()),open(tg+'.p','wb')); print('  re-planned from real',sorted([round(v[0]) for v in V])[::-1],'throws left',len(V[o][1]),'%.0fs'%(time.time()-t0)); print('  real state after throw: rest scores %.0f'%V[o][0]); return V[o][0]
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
    print(r[0],r[1])
    if i==0: inp,lt,st=pickle.load(open('s2.inp','rb')),5740,'/srv/bz/w/s2.State'
    else: inp,lt=pickle.load(open('%s_%d.p'%(tag,i),'rb'))[:2]; st='/srv/bz/w/%s_%d.State'%(tag,i)
    go(tag,st,inp,list(r[1]),lt,i,out=out)
