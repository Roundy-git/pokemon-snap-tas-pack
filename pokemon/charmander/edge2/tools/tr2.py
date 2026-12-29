from photo import *
tag,I=sys.argv[1],int(sys.argv[2]); r=pickle.load(open('%s_%d.p'%(tag,I),'rb')); q=np.frombuffer(r[4],cr.SM).copy()
T0=int(q['T'][0]);P=L('tq'+tag,'/srv/bz/w/%s_%d.State'%(tag,I),50); P.inp=list(r[0]); P.lt=r[1]; last=None
while P.T()<T0+22:
    c=capS(P); T=int(c[0]['T'])
    if T!=last:
        last=T; k=T-int(q['T'][0])
        if k>0: AN.run(q.ctypes.data_as(ct.c_void_p),k)
        x,y=c[0]['c'][0],q[0]['c'][0]; i=int(x['tgt']); g=lambda z,u:[tuple(np.round(z['a'][j]['p'],0).astype(int))+(int(z['a'][j]['fly']),) for j in range(int(z['na'])) if z['a'][j]['on']]
        print(T,'yaw %.3f/%.3f st %d/%d at %.1f/%.1f tgt %d/%d'%(x['yaw'],y['yaw'],x['st'],y['st'],x['at'],y['at'],x['tgt'],y['tgt']),np.round([x['x']-y['x'],x['z']-y['z']],1),'real',g(c[0],0)[-3:],'sim',g(q[0],0)[-3:],flush=True)
    P.step('')
P.e.close()
