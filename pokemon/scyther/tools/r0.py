from base import *
import time
e=Biz('a',secs=250); t=time.time()
for q in START: e.step(*q)
print('start',e.n,cam(e),cart(e)); last=set()
for f in range(215,3600):
    e.step()
    if f%2: continue
    O=[x for x in objs(e) if x['id'] in(123,16,1007,1006,1005,1012)]
    s={(x['o'],x['id'],x['tg']) for x in O}
    if s!=last or f%300==0:
        last=s; print(f,e.w(0x80040CF4),[round(v,3) for v in cart(e)[:2]],hex(cart(e)[2]),cam(e) and [round(v) for v in cam(e)[:3]],[(x['id'],x['p'] and [round(v) for v in x['p']],round(x['t'],1),x['tg'],round(x['rad'])) for x in objs(e)] if f%300==0 or 1 else '',flush=True)
    if f==215+240: e.shot('/srv/bz/w/a0.png')
print(time.time()-t); e.close()
