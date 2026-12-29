from photo import *
tag,I=sys.argv[1],int(sys.argv[2]); x=pickle.load(open('%s_%d.p'%(tag,I),'rb'))
P=L('ao'+tag,'/srv/bz/w/%s_%d.State'%(tag,I),70); P.inp=list(x[0]); q=capS(P); T0=P.T(); z=q.copy(); last={}; print('T0',T0,'st',q[0]['c']['st'][:6],q[0]['c']['at'][:6]); lz={}
while P.T()<T0+150:
    P.step('',0,-20 if P.T()<T0+30 else 0); g=capS(P); T=P.T(); cr.run(z,T-int(z[0]['T']))
    for w,(S,D) in(('game',(g,last)),('SIM ',(z,lz))):
        for i in range(6):
            c=S[0]['c'][i]; k=(int(c['st']),float(c['at'])); o=D.get(i)
            if o and (o[0]!=k[0] or k[1]<o[1]) : print(T,w,'mon',i,'st/at %d %.1f -> %d %.1f'%(o[0],o[1],*k),'pos %.0f %.0f'%(c['x'],c['z']))
            D[i]=k
P.e.close()
