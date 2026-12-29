from photo import *
# game vs simulator over the real photo path (smooth turn, then zoom)
tag=sys.argv[1]; x=pickle.load(open(tag+'.p','rb')); P=L('ax'+tag,'/srv/bz/w/%s.State'%tag,70)
for i in range(6): P.step()
P.settle(14); q=capS(P); z=q.copy(); f=final(q,[]); print('sim',f[0],f[2][:2] if f[2] else ''); 
yt=float(sys.argv[2]); Tz=int(sys.argv[3]); AN.doaim(vp(z),ct.c_double(yt)); C=[q]; last=0
px=py=0
while P.T()<Tz+45:
    if P.T()<Tz: P.aimat(yt,-.36,min(Tz,P.T()+300) if 0 else P.T()+1) if 0 else None
    if P.T()<Tz:
        E,y,p=aim(P.e); dy,dp_=wr(yt-y),-.36-p; X=max(-72,min(72,-dy*900)); V=max(-72,min(72,dp_*900)); X=max(px-12,min(px+12,X)); V=max(py-12,min(py+12,V)); px,py=X,V; P.step('',int(X) if abs(dy)>.003 else 0,int(V) if abs(dp_)>.003 else 0)
    else: P.step('Z')
    if P.done:
        g=capS(P); T=int(g[0]['T']); cr.run(z,T-int(z[0]['T'])); C.append(g)
        if len(C)%3==0 or P.T()>Tz: print(T,'Z' if P.T()>Tz else '','p err %.5f'%(gp(P)-z[0]['p']),'aim %.3f sim %.3f vr %.3f sim %.3f'%(aim(P.e)[1],z[0]['yw'],g[0]['vr'],z[0]['vr']),'crowd',np.round([math.hypot(a['x']-b['x'],a['z']-b['z']) for a,b in zip(g[0]['c'],z[0]['c'])],1),'dat',np.round(g[0]['c']['at']-z[0]['c']['at'],1),'score real %.0f sim %.0f'%(pano(np.array(P.pe[0]),mons(g[0]))[0],pano(eyeS(z),mons(z[0]))[0]))
P.e.close()
