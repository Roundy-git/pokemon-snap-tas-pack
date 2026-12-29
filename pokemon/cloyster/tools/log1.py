from L import *
I=inputs(); e=Biz('l1',secs=300); e.step(); e.load('/srv/st/t2600.State'); R=[]
for f in range(2600,3160):
    R.append((f,cart(e),pokes(e,None),e.w(0x80040F40),items(e))); e.step(*I[f])
pickle.dump(R,open('/tmp/cl/log1.p','wb')); open('/tmp/cl/phr.bin','wb').write(e.rd(0x800B0598,0x3a0)); e.close()
