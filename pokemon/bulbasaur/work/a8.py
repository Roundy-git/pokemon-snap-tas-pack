from G import *
g=P('a8'); e=g.e; g.load('H0'); LOG=[]; g.on=lambda s:LOG.append(full(s)); t0=time.time()
def until(T): 
    while g.T<T: g.step()
trk(g,T_land(g,1130,-2990)); ride(g,30); print(g.desc()); g.save('I1'); until(1410)
trk(g,T_land(g,1370,-3380)); ride(g,30); print(g.desc()); g.save('I2'); until(1540)
trk(g,T_land(g,1650,-4330)); ride(g,60); print(g.desc()); g.save('I3')
T1=g.T; stall(g,lambda:g.T>1720,pr=1); print(g.desc()); g.save('I4')
trk(g,T_land(g,1600,-3880)); ride(g,30); print(g.desc()); g.save('I5')
stall(g,lambda:g.T>2150,pr=1); g.save('I6')
pickle.dump(LOG,open('log8.p','wb')); print(time.time()-t0); e.shot('/srv/bz/w/bb3.png'); e.close()
