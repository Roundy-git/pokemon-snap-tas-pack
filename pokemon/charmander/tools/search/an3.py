from photo import *
tag,I=sys.argv[1],int(sys.argv[2]); x=pickle.load(open('%s_%d.p'%(tag,I),'rb'))
P=L('ap'+tag,'/srv/bz/w/%s_%d.State'%(tag,I),70); P.inp=list(x[0]); q=capS(P); T0=P.T(); z=q.copy()
A=lambda S:[tuple(np.round(a['p'],1)) for a in S[0]['a'][:int(S[0]['na'])]]
print(T0,'game',A(q),q[0]['a'][:int(q[0]['na'])])
while P.T()<T0+48:
    P.step(); g=capS(P); T=P.T(); cr.run(z,T-int(z[0]['T'])); print(T,'G',A(g)[-2:],'S',A(z)[-2:],'mon1 G',[round(float(g[0]['c'][1][k]),1) for k in 'xz'],'S',[round(float(z[0]['c'][1][k]),1) for k in 'xz'])
P.e.close()
