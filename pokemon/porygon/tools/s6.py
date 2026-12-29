from p3 import *
from multiprocessing import Pool
def go(a):
    s,lo,hi,w=a; L.setlim(lo,hi,0); L.setwho(w); return a,search(s,20,900)
if __name__=='__main__':
    Z=[(1,4.2,4.25,1),(4,4.25,4.3,1),(5,4.3,4.36,1),(6,4.35,4.45,1)]
    with Pool(4) as p: X=p.map(go,Z,chunksize=1)
    for a,R in X:
        R=R[np.argsort(-R[:,17])]; print(a,len(R)); np.save('/tmp/w/s6_%d.npy'%a[0],R)
        for q,r in zip(R[:2],prun([ph(q,a[3]) for q in R[:2]]) if len(R) else []): print('   ',q[17],'REAL',r['score'],r['same'],r['clr'][:3],r['tot'][:3],'m',round(q[0],3),'c',round(q[1],2),[round(float(x),2) for x in full(q,a[3])[2:16]])
