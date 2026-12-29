from G import *
tag,ta,qa,qc=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
g=P(tag); e=g.e; g.load('r60'); LOG=[]; g.on=lambda s:LOG.append(full(s)) if s.T%4<2 else 0; t0=time.time()
def to(q):
    while g.q()[0]<q: g.step('R')
trk(g,T_hit((600,149,-2747),r=50),'B'); to(qa); stall(g,lambda:g.T>=ta); print(g.desc())
trk(g,T_land(g,870,-2950)); print(g.desc(),flush=True); g.save(tag+'a')
to(qc); print(g.desc(),flush=True)
trk(g,T_hit((1368,263,-4224),r=60),'B'); ride(g,60); print(g.desc(),time.time()-t0); g.save(tag)
pickle.dump(LOG,open('log_%s.p'%tag,'wb')); e.close()
