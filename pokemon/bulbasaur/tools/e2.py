from G import *
# e2.py TAG SRC t1 t2 t3 stop
tag,src=sys.argv[1:3]; t=[int(a) for a in sys.argv[3:7]]
g=P(tag); e=g.e; g.load(src); LOG=[]; g.on=lambda s:LOG.append(full(s)) if s.T%4<2 else 0; t0=time.time()
for i,(T,p) in enumerate(zip(t,[(1134,-2994),(1369,-3381),(1650,-4310)])):
    if g.T<T: stall(g,lambda:g.T>=T-30,'')
    trk(g,T_land(g,*p)); ride(g,2); print(g.desc(),flush=True); g.save(tag+'abc'[i])
stall(g,lambda:g.T>t[3]-400,pr=0); stall(g,lambda:g.T>t[3],pr=1); g.save(tag)
pickle.dump(LOG,open('log_%s.p'%tag,'wb')); print(time.time()-t0); e.close()
