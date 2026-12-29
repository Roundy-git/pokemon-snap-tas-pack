import sys
sys.argv=['j12','1','1.3','rec']
import j12; from j12 import *
NS=np.random.RandomState(9).randn(60,8)
C=[('rec now',(247,296,293,58,1.2178,0.,17)),('rec now k1 -1',(247,296,293,57,1.2178,0.,17)),('rec p-',(247,296,293,58,1.208,0.,17)),('rec la.55',(245,296.5,293.2,58,1.213,.56,12)),('rec la.3',(245,296.5,293.2,58,1.213,.3,13)),('rec la.55 rel-2',(245,296.5,291.2,58,1.213,.56,12)),('rec la.7 p1.194',(246,298,293.2,58,1.194,.7,13))]
with Pool(4) as Q:
    for n,c in C:
        for st in (1.3,):
            v=np.array(Q.map(one,[tuple(c)+(z,) for z in NS],chunksize=5)); print(n,c,np.percentile(v,[10,25,50,75,90,100]).round(),'>=5680 %.0f%%'%(100*np.mean(v>=5680)),flush=True)
