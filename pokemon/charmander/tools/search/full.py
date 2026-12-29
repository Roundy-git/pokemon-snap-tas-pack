from photo import *
from rl import *
# full.py SWEEPFILE IDX TAG : the whole run from the movie's start, checks the photo record is byte-identical
f,i,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3]; r=pickle.load(open(f,'rb'))[i]; L_,b=pickle.load(open('r0.p','rb')); n4=next(n for n,c in L_ if c['blk']==4); k=pickle.load(open('kick.p','rb')); t0=time.time()
e=Biz('full'+tag,secs=560); print('n4',n4,'log',len(b),flush=True); log=list(b[:n4])
for x in log[e.n if hasattr(e,'n') else 0:]: e.step(*x)
print('block 4: T',e.w(0x80040CF4),'n',e.n,cart(e)['p'],'%.0fs'%(time.time()-t0),flush=True)
for x in k: e.step(*x)
print('kick: T',e.w(0x80040CF4),cart(e)['blk'],cart(e)['p'],'%.0fs'%(time.time()-t0),flush=True)
for x in r[6]: e.step(*x)
for _ in range(6): e.step('Z')
rec=bytes(e.rd(0x800B0598,0x3a0)); same=rec==r[7]; print('photo identical',same,sum(x!=y for x,y in zip(rec,r[7])),'%.0fs'%(time.time()-t0)); O=prun([rec],n=1)[0]; print('score',O['score']); e.save('/srv/bz/w/FULL%s.State'%tag); pickle.dump((list(e.log),rec),open('full%s.p'%tag,'wb')); e.close()
