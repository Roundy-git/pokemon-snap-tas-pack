# pools: S = rides with C-turn stalls, F = free jump times and any place on the track (ceiling only)
import sys;A_=sys.argv;sys.argv=['x'];exec(open('/tmp/sh/s/S.py').read().split("if __name")[0])
import multiprocessing as mp; C.poolst.argtypes=[ct.c_uint64,ct.c_int,dp,ct.c_int,dp]
from scipy.spatial import cKDTree
def f(s):
    a=np.zeros((400000,6));R=np.zeros((400000,14));m=C.poolst(s,60000,P(a),400000,P(R));return a[:m],R[:m].astype('f4')
if __name__=='__main__':
    if A_[1]=='S':
        with mp.Pool(4) as p: X=p.map(f,range(1,5),1)
        a=np.concatenate([x[0] for x in X]);b=np.concatenate([x[1] for x in X])
    else:
        g=np.random.default_rng(1); N=700000; a=np.c_[g.integers(20,205,(N,4)),g.uniform(1.75,2.75,N),g.uniform(0,1,N)].astype('f8'); L=np.array([len(p)-6 for p in PP]); a[:,:4]=np.where(a[:,:4]>=L,300,a[:,:4]); b=np.zeros((N,1),'f4')
    _,u=np.unique(np.round(a*[.5,.5,.5,.5,250,20]).astype('i4'),axis=0,return_index=True);a=a[u];b=b[u]
    d,nb=cKDTree(a*[1/3,1/3,1/3,1/4,250,25]).query(a*[1/3,1/3,1/3,1/4,250,25],k=25,workers=4); print(A_[1],a.shape); np.savez('pool1%s.npz'%A_[1],a=a,b=b,nb=nb[:,1:].astype('i4'))
