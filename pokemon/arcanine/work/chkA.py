import sys; sys.path[:0]=['/srv/ga']
from b import *
d=pickle.load(open('/srv/bz/w/arc.p','rb')); e=Biz('mc',movie='/srv/bz/w/arc.bk2',stop=False,secs=115)
import inspect
n=d['base']
for i in range(n+3): e.q('A')
b=bytes(e.rd(0x800B0598,0x3a0)); print('identical',b==d['b'],sum(x!=y for x,y in zip(b,d['b']))); e.close()
