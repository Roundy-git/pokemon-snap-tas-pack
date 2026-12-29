# op.py : replay the 6010 ride with the simulator beside it, save states, log Pokemon and items
from ds import *; sys.path.insert(0,'/srv/bb'); from join import *
L,j=full('N2_11','/srv/bb/shots/N2_11_6010.p'); print(len(L)); a,b,nm=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
g=G(nm,150); t0=time.time(); LOG=[]
if a: g.load('m%d'%a)
for k in range(a,min(b,len(L))):
    if k<700 and (g.z is None): 
        g.step(*L[k]); continue
    n=g.step(*L[k]); LOG.append((k,n,round(g.last,3),g.z.t if g.z else 0,g.z.blk+g.z.m if g.z else 0,[dict(m) for m in g.mons()],g.items(),g.T()))
    if (k+1)%200==0: g.save('m%d'%(k+1)); print(k+1,round(time.time()-t0),'q%.3f'%(g.z.blk+g.z.m),'err',round(g.last,3),gsc(g),flush=True)
print('photo same',bytes(g.e.rd(0x800B0598,0x3a0))==j[3],'max err',g.err,g.lag[:8]); pickle.dump(LOG,open('log_%s.p'%nm,'wb')); g.e.close()
