import sys,pickle; sys.path[:0]=['/srv/bz','/tmp/w/emu','/srv/lp']
from biz import *; from c2 import pokes
tag=sys.argv[1]; hold=sys.argv[2]
class G(Biz): f=0
e=G('rd'+tag,secs=560); L=[]; seen=set()
M=0x80366BA4
def cap(full):
    b=e.w(M+8); blk=e.w(b) if b>>24==0x80 else None
    r=dict(n=e.n,seed=e.w(0x80040F40),ls=e.w(0x80040CF4),df=e.w(0x80040CF8),mt=e.rf(M),blk=blk)
    if full: r['p']=[(p['id'],p['ud'][0x88//4],p['P'],p['t'],p['flags'],p['ud'][0x90//4],p['obj']) for p in pokes(e)]
    return r
for i in range(5200):
    b='A' if i in(5,7) else ('R' if i>=197 and hold=='R' else '')
    e.step(b)
    if i<200: 
        L.append(cap(False)); continue
    L.append(cap(i%6==0))
    if i%6==0:
        for p in L[-1]['p']:
            if p[6] not in seen: seen.add(p[6]); print(i,L[-1]['blk'],round(L[-1]['mt'],3),p[0],p[1],p[2] and [round(q) for q in p[2]],flush=True)
    if i%200==0: e.shot('/srv/bz/w/%s_%d.png'%(tag,i))
    if L[-1]['blk'] is None and i>1500 and i%50==0: print('noblk',i)
pickle.dump(L,open('/srv/lp/%s.p'%tag,'wb')); e.close()
