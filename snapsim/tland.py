import time; from cart import *
co=Course(open('/srv/bz/w/rec_river/o.start.ram','rb').read()); q=co.start()
for i in range(400): co.step(q,0x10,0,0)
t=time.time(); o=co.landings(q); print('table',round(time.time()-t,2),'s',int(o[...,4].sum()),'of',121*111,'land'); print(o[60,60],o[100,40])
t=time.time(); n=200000
for i in range(20000): L.step(co.c,C.byref(q),16,0,0)
print('steps/s',round(20000/(time.time()-t))); E=co.road(1); print(E.shape,E[:2])
