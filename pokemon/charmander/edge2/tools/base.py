import sys,pickle,glob,time; sys.path[:0]=['/srv/sim/s','/srv/bz/score']
import numpy as np
from lib import *; from search import *
from ph import fast
N='/mnt/project-files/pokemon/charmander/new/'
def photo(f,i=0): return pickle.load(open(N+f,'rb'))[i]
if __name__=='__main__':
    from score import prun
    F=[('sw_N84_7_6663_931.p',0),('sw_N84_7_6663_901.p',0),('sw_N84_7_6663_912.p',3),('sw_N38_7_6675_94.p',0),('sw_N38_7_6675_201.p',0),('sw_W2_7_6628_1.p',0),('sw_W2_7_6628_22.p',5)]
    R=[photo(*f) for f in F]; B=[next(x for x in r if isinstance(x,(bytes,bytearray)) and len(x)==0x3a0) if any(isinstance(x,(bytes,bytearray)) for x in r) else r[7][1] for r in R]
    O=prun(B)
    for f,r,b,o in zip(F,R,B,O):
        e,at,lv,bl,lk=view_of(b); m=mons_of(b); t=time.time(); s,M=compose(lv,bl,m,e); q=fast(s,e,at,M); y,p=angles(e,at)
        print(f,'stored',r[0],'game',o['score'],'same',o['same'],'sim',q.total,'level',lv,'blk',bl,'eye',np.round(e,1),'yaw/pit',round(y,3),round(p,3),'n',len(m),'%.1fs'%(time.time()-t),flush=True)
        if f==F[0]:
            print(o['clr'],o['tot'],o['px'],o['pic'])
            for x in m: print(x,'dist',round(float(np.hypot(x['pos'][0]-e[0],x['pos'][2]-e[2]))))
            pickle.dump(b,open('best.p','wb'))
            print('best aim',best_aim(s,M,e))
