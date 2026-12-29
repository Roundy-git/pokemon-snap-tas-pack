from G import *
n,x,z,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
g=P(out); e=g.e; g.load(n); t0=time.time(); print(g.desc()); LOG=[]; g.on=lambda s:LOG.append(full(s)) if s.T%4<2 else 0
trk(g,T_land(g,x,z)); T1=g.T; ride(g,20); g.save(out+'a'); print(g.desc(),flush=True)
stall(g,lambda:g.T>T1+420 or time.time()-t0>75,pr=1); g.save(out); pickle.dump(LOG,open('log_%s.p'%out,'wb')); print(time.time()-t0); e.close()
