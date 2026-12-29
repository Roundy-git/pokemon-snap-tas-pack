from raq import *
from multiprocessing import Pool
src,dst,k=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(dst,exist_ok=True)
def job(f):
    q=pickle.load(open(f,'rb')); w=ldb(open('st/pa.wb','rb').read()); w.nrand=0; w.near=1e9; w.step=0; B=[]
    for T in range(max(66,q[2]-8),q[2]+9):
        z=fin(w,q[1],T)
        if z is None: continue
        s=quick(z,q[3],1)[0]-60*z.nrand; B.append((s,T))
    if not B: return None
    s,T=max(B); pickle.dump((s,q[1],T,q[3],s+120),open('%s/%05d_%s'%(dst,max(0,s),f.split('/')[-1][6:]),'wb')); return s,T-q[2]
if __name__=='__main__':
    F=[f for d in src.split(',') for f in sorted(glob.glob(d+'/*.p'),reverse=True)[:k]]
    with Pool(4) as p: print(sorted([r for r in p.map(job,F) if r],reverse=True)[:20])
