from drv import *
# single throw then compare flight, bounces and crowd every 12 steps
P=L('ex3','/srv/bz/w/s1_8.State',60); P.lt=P.T()-60; P.wait(12); q=capS(P); a=eval(sys.argv[1]); aa=arr([a]); AN.dothr(vp(q),aa.ctypes.data_as(dp)); P.aimat(a[1],a[2],a[0]-1); A_=aim(P.e); P.step('A'); T1=P.T()
# rerun the simulation with the achieved aim
q=None; 
while len(items(P.e))<1: P.step()
s0=capS(P); T0=P.T(); q=s0.copy(); N='idle run JUMP shake other roar 6 RUN2'.split()
for i in range(14):
    for _ in range(9): P.step()
    c=capS(P); cr.run(q,P.T()-int(q[0]['T'])); it=[np.round(x['p']).astype(int).tolist()+[int(x['fly'])] for x in c[0]['a'][:c[0]['na']]]; iq=[np.round(x['p']).astype(int).tolist()+[int(x['fly'])] for x in q[0]['a'][:q[0]['na']] if x['on']]
    print(P.T()-T0,'err',cmpS(c,q),[N[x['st']] for x in c[0]['c']],[N[x['st']] for x in q[0]['c']],'dp %.4f'%(c[0]['p']-q[0]['p']),it[-2:],iq[-2:],flush=True)
P.e.close()
