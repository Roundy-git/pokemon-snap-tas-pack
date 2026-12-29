# share of tries reaching the WR, per layout and size of throw error, with a good photo aim
import sys
sys.argv=['x','1','1','med','1']
import w7,numpy as np,time
from multiprocessing import Pool
L={'v7':(248.8,296.7,58.5,1.218,.01,316.5),'v7b':(248.8,296,58.5,1.218,-.08,316),'v7c':(249.5,296.7,58.8,1.222,-.05,316.5),'cand2':(249.9,295.4,57.4,1.234,-.05,313.6)}
def j(a): n,st,z=a; w7.ST=st; return w7.one(L[n]+(z,))
if __name__=='__main__':
    Z=np.random.RandomState(77).randn(150,8); J=[(n,st,tuple(z)) for n in L for st in (.5,1.,1.5) for z in Z]
    with Pool(4) as Q: O=np.array(Q.map(j,J,chunksize=10)).reshape(len(L),3,-1)
    for n,o in zip(L,O):
        for st,v in zip((.5,1.,1.5),o): print('%-8s error %.1f frames: usual %d, >=5680 %d%%, >=5650 %d%%, best %d'%(n,st,np.median(v),100*np.mean(v>=5676),100*np.mean(v>=5646),v.max()))
