from po2 import *
from multiprocessing import Pool
def go(s): wide(); L.setlim(3.94,4.1,0); return search(s,35,2500)
if __name__=='__main__':
    wide()
    global gy
    import po
    po.gy=lambda x,z: float(HW[int((z-1190)/4+.5),int((x-1700)/4+.5)])
    with Pool(4) as p: R=np.concatenate(p.map(go,range(10,14)))
    R=R[np.argsort(-R[:,13])]; np.save('/tmp/w/s3.npy',R); print(len(R))
    for q,r in zip(R[:10],prun([po.ph(q) for q in R[:10]])): print(q[13],'REAL',r['score'],r['same'],r['clr'][:3],r['tot'][:3],'m',round(q[0],3),'c',round(q[1],2),[round(float(x),2) for x in q[2:12]])
