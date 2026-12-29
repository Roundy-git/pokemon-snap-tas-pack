from zb import *; import time; from multiprocessing import Pool
# c2 dip rate secs tag gap1 gap2
DM,RT,SEC,TAG=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
if len(sys.argv)>5: L.setgap(float(sys.argv[5]),float(sys.argv[6]))
L.setdip(DM); L.setrate(RT); idx=lambda z: float(np.searchsorted(RAIL[:,3],z))
MAINS=[0,2,0,2,1]
def f(k):
    t=time.time(); rng=np.random.default_rng(k+int(1000*DM)); Q=[]; n=0
    # screening: many short anneals, then refine the best
    while time.time()-t<SEC*.6:
        a=MAINS[(n+k)%5]; z0=rng.uniform(-2640,-400); L.setlim(idx(z0),idx(z0+500)); v,x,q=anneal(a,1500,int(rng.integers(1e9))); Q.append((v,x,a,q)); n+=1
    Q.sort(key=lambda r:-r[0]); L.setlim(0,len(RAIL)-1); O=[]; i=0
    while time.time()-t<SEC and i<len(Q): r=Q[i]; v,x,q=anneal(r[2],12000,i+1,r[3]); O.append((v,x,r[2],q)); i+=1
    return O
if __name__=='__main__':
    with Pool(4) as p: Q=sum(p.map(f,range(4)),[])
    print(DM,RT,len(Q)); Q.sort(key=lambda r:-r[0]); pickle.dump(Q,open('c2_%s.p'%TAG,'wb'))
    from oracle import prun
    z=[photo(r[2],r[3]) for r in Q[:8]]; o=prun(z)
    for r,k in zip(Q[:8],o):
        q=r[3]; print(round(r[0]),r[1],'REAL',k['score'],k['clr'][:3],'main',r[2],'ages',q[:3].round().tolist(),'eye',eye(q).round().tolist(),'off',round(q[4]),'ph',int(q[7])%32,'dip',q[8:].round().tolist())
