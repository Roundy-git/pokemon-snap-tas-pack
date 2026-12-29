# let it run and watch the far Slowpoke. argv state steps
from lib import *
import sys; sys.path.insert(0,'/srv/bz'); from biz import Biz
from snapthr import S1
e=Biz('w1'+sys.argv[1],secs=60); e.step(); e.load('/srv/bz/w/%s.State'%sys.argv[1]); e.c={}
for i in range(int(sys.argv[2])):
    e.step()
    if i%25==0: s=st(e); a=S1(e,s); print(s['T'],round(s['k']+s['p'],3),[round(v) for v in a[:2]],hex(a[3])[-5:],[(round(p[0]+s['W'][0]),round(p[2]+s['W'][2])) for _,p in items(e)],flush=True)
e.close()
