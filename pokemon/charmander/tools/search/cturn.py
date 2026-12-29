from drv import *
Tc,mode=int(sys.argv[1]),sys.argv[2]; P=L('ct%s%d'%(mode,Tc),'/srv/bz/w/s1_8.State',75); R=[]
def rec(s): L.look(s); R.append((s.T(),gp(s),*s.pe[0],aim(s.e)[1],view(s.e)[1]))
for a in((-1.24,.07,5892),(-1.08,.12,5969),(-1.42,-.1,6122)): P.aimat(*a)
P.on=rec; P.aimat(-1.6,-.17,Tc); P.step('C_Left'); t0=P.T()
if mode=='u': P.wait(40); P.aimat(.3,-.1,6420)
else:
    for i in range(30): P.step()
    P.aimat(.2,-.1,t0+60)
    while P.T()<6420: P.step('Z',-40 if P.T()%20<4 else 0,0)
np.save('ct_%s%d.npy'%(mode,Tc),np.array(R)); P.e.close()
