from L import *
e=Biz('rr2',secs=300); e.step(); e.load('/srv/st/t2600.State'); R=[]
t0=time.time()
for f in range(900):
    c=cart(e); R.append((f,c,[m for m in pokes(e,(91,90,1020))],e.w(0x80040F40)))
    if c['blk']>=5 or time.time()-t0>95: break
    e.step('C_Right R' if f in(0,20) else 'R')
pickle.dump(R,open('/tmp/cl/rail_R2.p','wb')); e.close()
