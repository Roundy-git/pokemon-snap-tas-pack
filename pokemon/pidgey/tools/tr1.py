from pg import *
e=Biz('t1',secs=110); L=[]; t0=time.time()
for i in range(110): e.step()
for i in range(3): e.step('A')
for i in range(5): e.step()
for i in range(3): e.step('A')
while e.n<590: e.step()
e.save('/srv/bz/w/p590.State'); print('start',time.time()-t0,tick(e))
objs=[p['obj'] for p in pokes(e,(16,))]
while tick(e)<1500 and time.time()-t0<95:
    e.step(); L.append((e.n,tick(e),e.rf(0x80366BA4),e.rf(0x80366BA8),cam(e)[0],pokes(e,(16,))))
pickle.dump((objs,L),open('tr1.p','wb')); print(e.n,tick(e),time.time()-t0); e.close()
