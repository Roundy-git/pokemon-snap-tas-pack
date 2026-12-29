from drv import *
logic=0
import random
def value(s,x,rest):
    r=[list(a) for a in rest]
    if r and r[0][0]<x[0]+47: r[0][0]=x[0]+47
    return evalx(s,[x]+r)[0]
def go(tag,st,inp,plan,lt,i0,eps=6,lim=95,out=None,win=10):
    t0=time.time(); P=L(tag,st,lim+25); P.inp=list(inp); P.lt=lt; [P.step() for _ in range(6)]; P.settle(); st0=capS(P); a=plan[0]; rest=plan[1:]; T0=int(a[0]); pre=(len(P.inp),dict(P.vy),P.pe,P.cv); best=(0,); SA=[]; rng=random.Random(int(time.time())); vals=[]
    z_=st0.copy(); AN.dothr(vp(z_),arr([a]).ctypes.data_as(dp)); AN.pmin.restype=ct.c_double; pm=AN.pmin(ct.c_double(float(z_[0]['p'])),ct.c_double(a[1])); a=(a[0],a[1],max(a[2],pm)); print('  lowest aim there %.3f, using %.3f'%(pm,a[2]))
    w0=max(T0-win,lt+46); q0=capS(P); AN.doaim(vp(q0),ct.c_double(a[1]))
    if q0[0]['cf']: P.step('C_Left' if wr(a[1]-aim(P.e)[1])>0 else 'C_Right'); P.wait(18); print('  C turn')
    P.aimat(a[1],a[2],w0-14); near='/srv/bz/w/%s_near%d.State'%(tag,__import__('os').getpid()); P.e.save(near); nr=(len(P.inp),dict(P.vy),P.pe,P.cv); nin=list(P.inp)
    for k in range(40):
        if time.time()-t0>lim*.45: break
        if k: P.e.load(near); P.inp=list(nin); P.vy=dict(nr[1]); P.pe=nr[2]; P.cv=nr[3]
        P.aimat(a[1]+rng.gauss(0,.002)*(k>0),a[2]+rng.gauss(0,.002)*(k>0),w0-4); P.settle(); base=capS(P)
        if k==0: cr.run(q0,P.T()-int(q0[0]['T'])); print('  base: cart %.4f crowd'%(base[0]['p']-q0[0]['p']),cmpS(base,q0),'plan from sim %.0f from game %.0f'%(value(q0,a,rest),value(base,a,rest)),flush=True)
        nz=9
        while P.T()<T0+win:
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
        o=max(range(len(K)),key=lambda i:R[i][0]); print('  re-planned',sorted([round(x[0]) for x in R])[::-1][:10],'took',round(K[o][0]),'->',round(R[o][0]))
        BB=K[o][3]
        if R[o][0]>best[0]: best=(R[o][0],K[o][2],*K[o][1]); rest=R[o][1]
    if not vals: print('  aim now',aim(P.e)[1:],'wanted',a); P.e.close(); return 0
    print('  samples',len(vals),'best sim',round(best[0]),'top',sorted([round(v) for v in vals])[-6:],'T%d (plan %d)'%(best[2],T0),'%.0fs'%(time.time()-t0),flush=True)
    P.e.load(st); P.inp=P.inp[:pre[0]]; P.vy=dict(pre[1]); P.pe=pre[2]; P.cv=pre[3]
    for j in best[1][pre[0]:]: P.step(*j)
    assert P.T()==best[2],(P.T(),best[2]); P.step('A'); P.lt=best[2]
    while P.T()<best[2]+2: P.step()
    P.settle()
    c=capS(P); w=final(c,rest)[0]
    q=BB.copy(); AN.dothr(vp(q),arr([best[2:5]]).ctypes.data_as(dp)); cr.run(q,int(c[0]['T'])-int(q[0]['T'])); print('  DIFF T',int(c[0]['T']),int(q[0]['T']),'p %.5f yw %.4f vr %.4f k %d %d'%(c[0]['p']-q[0]['p'],wr(c[0]['yw']-q[0]['yw']),c[0]['vr']-q[0]['vr'],c[0]['k'],q[0]['k']),'xz',[(round(float(a['x']-b['x']),2),round(float(a['z']-b['z']),2)) for a,b in zip(c[0]['c'],q[0]['c'])],'at',c[0]['c']['at']-q[0]['c']['at'],'st',c[0]['c']['st'],q[0]['c']['st'],'tgt',c[0]['c']['tgt'],q[0]['c']['tgt'],'yaw',np.round(c[0]['c']['yaw']-q[0]['c']['yaw'],2),'apples',[np.round(a['p'],1).tolist()+np.round(a['v'],2).tolist()+[int(a['fly']),float(a['rest'])] for a in c[0]['a'][:c[0]['na']]],'SIM',[np.round(a['p'],1).tolist()+np.round(a['v'],2).tolist()+[int(a['fly']),float(a['rest'])] for a in q[0]['a'][:q[0]['na']] if a['on']],'simval',final(q,rest)[0])
    c0=c; tg='%s_%d'%(out or tag,i0+1); P.e.save('/srv/bz/w/%s.State'%tg); pickle.dump((list(P.inp),P.lt,rest,w,c.tobytes()),open(tg+'.p','wb')); print('  real state after throw: rest scores %.0f'%w,'%.0fs'%(time.time()-t0)); P.e.close(); return w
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
