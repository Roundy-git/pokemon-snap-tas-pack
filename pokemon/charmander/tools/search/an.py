from photo import *
tag,I=sys.argv[1],int(sys.argv[2]); s=np.frombuffer(pickle.load(open('%s_%d.p'%(tag,I),'rb'))[4],cr.SM).copy(); f=final(s,[]); print('sim',f[0],f[2][:3])
P=L('an'+tag,'/srv/bz/w/%s_%d.State'%(tag,I),70); q=capS(P); T0=P.T(); print('start T',T0,'p',gp(P),'k',q[0]['k'],'yw',q[0]['yw'])
o=f[2][2]; z=q.copy(); z[0]['ty']=z[0]['yw']
if q[0]['k']==0 and float(q[0]['yw'])<-.75: AN.ctl(vp(z)); P.step('C_Left')
elif 0: pass
AN.doaim(vp(z),ct.c_double(o[1])); print('sim cf',z[0]['cf'],'k',z[0]['k'])
n=0
while P.T()<f[2][0]+14:
    P.aimat(o[1],-.35,P.T()+12); g=capS(P); w=q.copy(); cr.run(w,P.T()-T0); cr.run(z,P.T()-int(z[0]['T']))
    print(P.T(),'game p%.4f sim p%.4f'%(gp(P),z[0]['p']),'aim',np.round(aim(P.e)[1:],2),'sim yw %.2f'%z[0]['yw'],'k',g[0]['k'],z[0]['k'],'crowd',cmpS(g,z),'st',g[0]['c']['st'][:6],z[0]['c']['st'][:6],'at',np.round(g[0]['c']['at'][:6]),np.round(z[0]['c']['at'][:6]),'sc %.0f'%pano(np.array(P.pe[0]),mons(g[0]))[0])
P.e.close()
