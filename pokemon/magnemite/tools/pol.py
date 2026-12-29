from o9 import *
import glob
terrain(False); na,seed,secs=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); S=Sc((.14,.1,float(np.interp(.14,R_['P'],rH)),0.),SPAWN); P=[]
for f in glob.glob('o9_%d_*.p'%na)+glob.glob('pol_%d_*.p'%na):
    P+=[(ev(S,q,na)[0],q) for v,q in pickle.load(open(f,'rb'))[2]]
P.sort(key=lambda r:-r[0]); P=[p for p in P if p[0]>4850][:12]; print(len(P),[int(p[0]) for p in P])
B=anneal(S,na,seed,secs,q0=[p[1] for p in P],s0=[.02,.05,.08,.03][seed%4],it=6000); pickle.dump((na,.14,B),open('pol_%d_%d.p'%(na,seed),'wb')); print('##',na,seed,[int(b[0]) for b in B[:8]])
for v,q in B[:2]: show(S,q,na)
