from drv import *
P=L('v0','/srv/bz/w/h1_1.State',60)
for j,(y,p) in enumerate([(-1.95,.27),(-1.6,.1),(-1.7,-.1),(-1.5,.2),(-1.6,0),(-1.4,.1)]):
    P.aimat(y,p,P.T()+50+j%2); A_=aim(P.e); T0=P.T(); p0=gp(P); E0=np.array(P.pe[0]); old={q['o'] for q in items(P.e)}; P.step('A'); L_=[]
    for k in range(4):
        n=[q for q in items(P.e) if q['o'] not in old]
        if n: q=n[0]; L_.append((P.T(),np.array(q['p']),np.array(q['v'])))
        P.step()
    s=cr.new(); s[0]['p']=p0; r=.0007; E=np.zeros(3); AN.geteye(vp(s),E.ctypes.data_as(dp)); s[0]['p']=p0+r; E2=np.zeros(3); AN.geteye(vp(s),E2.ctypes.data_as(dp)); cv=(E2-E); v=np.array(vel(E0,A_[1],A_[2],cv)); hv=np.hypot(v[0],v[2])
    for T1,pp,vv in L_[:3]:
        k=np.hypot(pp[0]-E0[0],pp[2]-E0[2])/(hv*.5); kr=round(k); q=pp-vv*0; back=pp.copy(); vb=vv.copy()
        for _ in range(kr): back-=vb*.5; vb[1]+=.6
        print('press T%d seen T%d steps moved %.2f  spawn-eye'%(T0,T1,k),np.round(back-E0,1),'v0-pred',np.round(vb-v,2))
P.e.close()
