from drv import *
P=L('rl%s'%'_'.join(sys.argv[1:]),'/srv/bz/w/s1_8.State',75); R=[]
def rec(s): L.look(s); R.append((s.T(),gp(s),*s.pe[0],aim(s.e)[1]))
P.on=rec
if sys.argv[1]=='A':
    for a in distinct(pickle.load(open('g1.p','rb')),1)[0][1]: P.aimat(a[1],a[2],int(a[0]))
    P.aimat(-1.5,-.2,6480)
else: P.aimat(float(sys.argv[1]),float(sys.argv[2]) if len(sys.argv)>2 else 0,6330)
np.save('rail2_%s.npy'%'_'.join(sys.argv[1:]),np.array(R)); P.e.close()
