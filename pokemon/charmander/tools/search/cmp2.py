from drv import *
P=L('cmp2',sys.argv[1],70); s=capS(P); q=s.copy(); n=int(sys.argv[2]); d=int(sys.argv[3]); N='idle run JUMP shake other roar 6 RUN2'.split(); yw=float(sys.argv[4]) if len(sys.argv)>4 else None
cr.AN=AN; 
for i in range(n):
    P.wait(d); c=capS(P); cr.run(q,P.T()-int(q[0]['T'])); it=[np.round(x['p']).astype(int).tolist()+[int(x['fly']),float(x['rest'])] for x in c[0]['a'][:c[0]['na']]]; iq=[np.round(x['p']).astype(int).tolist()+[int(x['fly']),float(x['rest'])] for x in q[0]['a'][:q[0]['na']] if x['on']]
    raw=[hex(z['anim'])[-5:] for z in P.ch()]
    print(P.T(),'err',cmpS(c,q),[N[x['st']]+('%d'%x['at']) for x in c[0]['c']],[N[x['st']]+('%d'%x['at']) for x in q[0]['c']],[r for r in raw if r not in('77600','76030','79ed0')],it[-1:],iq[-1:],flush=True)
print([(round(c['x']),round(c['z'])) for c in c[0]['c']],[(round(c['x']),round(c['z'])) for c in q[0]['c']]); P.e.close()
