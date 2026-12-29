from lo import *
f,k=sys.argv[1],int(sys.argv[2]); D=pickle.load(open([g for g in glob.glob('/srv/bz/j/lo_?.p') if f in pickle.load(open(g,'rb'))][0],'rb'))[f]; r=open(f,'rb').read(); rng=np.random.default_rng(k)
top=sorted(D['R'],key=lambda x:-x[1])[:12]; Q=[top[int(rng.integers(12))][2]+rng.normal(size=2)*[.002,.0012] for _ in range(900)]; R=prun([reaim(r,*q) for q in Q],n=1); O=[(z['score'],sm(z),q,z['clr'][:2],z['tot'][:2]) for q,z in zip(Q,R)]; pickle.dump(O,open('/srv/bz/j/dn_%d.p'%k,'wb'))
