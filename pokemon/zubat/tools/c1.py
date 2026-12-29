from zb import *; import time; from multiprocessing import Pool
DM=float(sys.argv[1]); IT=int(sys.argv[2]); N=int(sys.argv[3])
L.setdip(DM)
def f(j):
    a,lo,hi,s=j; L.setlim(lo,hi); L.setdip(DM); v,x,q=anneal(a,IT,s); return v,x,a,q
if __name__=='__main__':
    t=time.time(); n=len(RAIL); print(n,[len(p) for p in PA]); idx=lambda z: float(np.searchsorted(RAIL[:,3],z))
    J=[(a,idx(z0),idx(z0+430),s) for s in range(N) for a in range(3) for z0 in range(-2640,-60,430)]
    with Pool(4) as p: Q=p.map(f,J,chunksize=1)
    print(round(time.time()-t)); Q.sort(key=lambda r:-r[0]); pickle.dump(Q,open('c1_%g.p'%DM,'wb'))
    from oracle import prun
    z=[photo(r[2],r[3]) for r in Q[:12]]; o=prun(z)
    for r,k in zip(Q[:12],o):
        q=r[3]; w=score(r[2],q)[2]; print(round(r[0]),r[1],'REAL',k['score'],k['clr'][:3],'main',r[2],'ages',q[:3].round().tolist(),'cartz',eye(q).round().tolist(),'ph',int(q[7])%32,'dip',q[8:].round().tolist(),'clr',w[:,3].tolist(),'tot',w[:,2].tolist())
