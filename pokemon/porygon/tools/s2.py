from po2 import *
from multiprocessing import Pool
def go(a):
    s,lo,hi,w=a
    if w: wide()
    L.setlim(lo,hi,0); R=search(s,24,2000); return (a,R)
if __name__=='__main__':
    wide()
    with Pool(4) as p: X=p.map(go,[(0,3.78,3.86,0),(1,3.84,3.90,0),(2,3.88,3.95,0),(3,3.80,3.92,0),(4,3.95,4.1,1),(5,4.1,4.25,1),(6,4.25,4.45,1),(7,4.45,5,1)],chunksize=1)
    for a,R in X:
        R=R[np.argsort(-R[:,13])]; print(a,len(R),[int(x) for x in R[:6,13]])
        for q in R[:2]: print('   ',round(q[12]),q[13],'m',round(q[0],3),'c',round(q[1],2),[round(float(x),2) for x in q[2:12]],[round(x) for x in q[14:20]])
    R=np.concatenate([r for a,r in X[:4]]); R=R[np.argsort(-R[:,13])]; np.save('/tmp/w/s2.npy',R)
    print([(r['score'],r['same'],r['clr'][:3],r['tot'][:3]) for r in prun([ph(q) for q in R[:12]])])
