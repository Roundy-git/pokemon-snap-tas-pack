from gb import *
e=Biz('a1',secs=200); t=time.time(); e.step(); e.load('/srv/bz/w/V60.State'); e.c={}; e.log=[]
while time.time()-t<85:
    e.step(); c=cart(e)
    if e.n%200==0: print(e.n,T(e),c)
    if c[1]>=.80: break
e.save('/srv/bz/w/V80.State'); pickle.dump(e.log,open('/srv/bz/w/V80.log','wb')); print('saved',len(e.log),T(e),cart(e),[(q['p'],q['yaw']) for q in geos(e)]); e.close()
