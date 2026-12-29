from photo import *
out=[]
for n in sys.argv[2:]:
    r=pickle.load(open(n+'.p','rb')); q=np.frombuffer(r[4],cr.SM).copy(); T0=int(q[0]['T']); P=L('rc'+n,'/srv/bz/w/%s.State'%n,40); P.inp=list(r[0]); P.lt=r[1]; C=[]
    q0='/srv/bz/w/rc%s.State'%n
    while P.T()<T0+30:
        P.step(''); P.e.save(q0); I=list(P.inp); P.settle(14); C.append(capS(P)[0:1].copy()); P.e.load(q0); P.inp=I; P.pe=None
    P.e.close(); out.append((n,r[4],C)); print(n,T0,[int(c[0]['T']) for c in C][:8],flush=True)
pickle.dump(out,open(sys.argv[1],'wb'))
