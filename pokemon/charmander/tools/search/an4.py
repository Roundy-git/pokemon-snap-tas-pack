from photo import *
tag,I=sys.argv[1],int(sys.argv[2]); x=pickle.load(open('%s_%d.p'%(tag,I),'rb'))
P=L('aq'+tag,'/srv/bz/w/%s_%d.State'%(tag,I),70); P.inp=list(x[0]); q=capS(P); T0=P.T(); z=q.copy(); print(q.dtype['c'].base.names)
F=lambda c:'x%.1f z%.1f st%d at%.1f app%d tgt%d'%(c['x'],c['z'],c['st'],c['at'],c['app'],c['tgt'])
print([(int(a['on']),int(a['fly']),float(a['rest'])) for a in q[0]['a'][:5]])
while P.T()<T0+14:
    P.step(); g=capS(P); T=P.T(); cr.run(z,T-int(z[0]['T'])); print(T,'G',F(g[0]['c'][0]),'na',g[0]['na'],'| S',F(z[0]['c'][0]))
P.e.close()
