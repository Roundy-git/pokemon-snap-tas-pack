import sys; sys.path.insert(0,'/srv/gw'); sys.path.insert(0,'/srv/bz/score')
from g import G
from b import *
import types
e=Biz('icy0',movie='/srv/bz/w/icy.bk2',stop=False,secs=100); t=time.time()
s=types.SimpleNamespace(e=e); R=[]
for i in range(4640):
    if i in(2690,2990,4240,4500,4545): e.save('/srv/arc/i%d.State'%i)
    e.q('A'); e.c={}
    if i<2650: continue
    c=cart(e); c['seed']=e.w(0x80040F40)
    if c['blk']>=0 and c['blk']<6: c['mons']=G.mons(s,(58,59)); c['items']=G.items(s)
    R.append((i+1,c))
b=bytes(e.rd(0x800B0598,0x3a0*3)); open('icy_ph.bin','wb').write(b); pickle.dump(R,open('icyrec.p','wb')); e.close(); print(round(time.time()-t))
from score import prun
print(prun([b[k*0x3a0:(k+1)*0x3a0] for k in range(3) if any(b[k*0x3a0:(k+1)*0x3a0])]))
