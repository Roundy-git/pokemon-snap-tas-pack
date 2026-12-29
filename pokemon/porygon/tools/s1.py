from po import *
from multiprocessing import Pool
lo,hi=float(sys.argv[1]),float(sys.argv[2])
def go(s): L.setlim(lo,hi,.5); return search(s,40)
if __name__=='__main__':
    with Pool(4) as p: R=np.concatenate(p.map(go,range(4)))
    R=R[np.argsort(-R[:,12])]; print(len(R)); np.save('/tmp/w/s1_%s.npy'%sys.argv[1],R)
    for q,r in zip(R[:8],prun([ph(q) for q in R[:8]])): print(round(q[12]),q[13],'REAL',r['score'],r['same'],r['clr'][:3],r['tot'][:3],'m',round(q[0],3),'c',round(q[1],2),[round(x,2) for x in q[2:12]],[round(x) for x in q[14:20]])
