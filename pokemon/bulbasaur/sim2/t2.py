from pa import *; import time
d=pickle.load(open('/srv/bb/shots/N2_11_6010.p','rb'))[3]; e,a,_,_,_=view_of(d); M=mons_of(d)[:3]; y,pt=angles(e,a)
ms=(Mn*4)(*[Mn(*q['pos'],q['yaw'],q['anim'],int(q['time'])) for q in M]); ey=(F*3)(*e); o=(I*10)()
PL.pe_eval(ey,F(y),F(pt),3,ms,o); print(o[:],'real 768 530 780 / 799 577 780')
t=time.time(); [PL.pe_eval(ey,F(y),F(pt),3,ms,o) for _ in range(5000)]; print((time.time()-t)/5000*1e6,'us')
# random views vs exact sim, no scenery hiding (scene keeps it but compare clr)
r=np.random.default_rng(0); setcells([(-800,100,1300)]); R=[]
for i in range(150):
    M2=[dict(q,time=float(r.integers(176)) if q['anim']==9 else q['time'],yaw=float(r.uniform(0,6.28)),pos=(q['pos'][0],q['pos'][1]+30,q['pos'][2])) for q in M]
    s,m=compose('river',1,M2,e); yy,pp=y+r.normal()*.08,pt+r.normal()*.06+.05; q=fast(s,e,at_of(e,yy,pp),m); ms=(Mn*4)(*[Mn(*q_['pos'],q_['yaw'],q_['anim'],int(q_['time'])) for q_ in M2])
    if q.idx<0: continue
    R.append((i,ms,yy,pp,list(q.clr)[:3],list(q.tot)[:3],q.total))
for ep in (0,.1,.2,.3):
    PL.pe_eps(ep); D=[];DT=[];V=[]
    for i,ms,yy,pp,c,t,tt in R:
        v=PL.pe_eval(ey,F(yy),F(pp),3,ms,o); D+=[o[2+k]-c[k] for k in range(3)]; DT+=[(o[6+k]-t[k])/max(t[k],1) for k in range(3)]; V.append(v-tt)
    print(ep,'clr diff mean %.1f sd %.1f | tot rel mean %.3f sd %.3f | score diff med %.0f, 10/90%% %s'%(np.mean(D),np.std(D),np.mean(DT),np.std(DT),np.median(V),np.percentile(V,[10,90]).round()))
