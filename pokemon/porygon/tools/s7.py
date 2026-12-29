from p3 import *
from multiprocessing import Pool
def go(a):
    s,lo,hi,it=a; L.setlim(lo,hi,.5); L.setwho(1); return search(s,50,it)
if __name__=='__main__':
    sd=int(sys.argv[1])
    with Pool(4) as p: R=np.concatenate(p.map(go,[(sd,4.2,4.26,3000),(sd+1,4.24,4.3,3000),(sd+2,4.26,4.32,3000),(sd+3,4.22,4.34,3000)],chunksize=1))
    R=R[np.argsort(-R[:,17])]; np.save('/tmp/w/s7_%d.npy'%sd,R); print(len(R),[int(x) for x in R[:,17]])
    for q,r in zip(R[:5],prun([ph(q,1) for q in R[:5]])): print('   ',q[17],'REAL',r['score'],r['same'],r['clr'][:3],r['tot'][:3],'m',round(q[0],3),'c',round(q[1],2),[round(float(x),2) for x in full(q,1)[2:16]])
