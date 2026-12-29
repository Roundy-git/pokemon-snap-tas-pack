from S2 import *
from S5 import g3
import glob
if __name__=='__main__':
    import multiprocessing as mp,oracle
    n,secs=int(sys.argv[1]),float(sys.argv[2]); ms=[int(x) for x in sys.argv[3].split(',')]; tag=sys.argv[4]
    A=[]
    for f in glob.glob('s/Y_*.p')+glob.glob('s/Z_*.p'): A+=pickle.load(open(f,'rb'))
    J=[]
    for m in ms:
        # any solution whose locks include m is valid for m
        R=[]
        for mm,r in A:
            if (mm&m)==m and r[0]>0:
                v=r[1].copy()
                for i in range(3):
                    if mm>>i&1: v[8+i]=v[5+i]*math.pi/60
                R.append((r[0],v))
        if m==0: R+=[r[1] for f in('s/a1.p',) for r in pickle.load(open(f,'rb'))if r[0]==(0.,0.)]
        R.sort(key=lambda a:-a[0]); R=R[:max(4,n//2)]
        J+=[(m,int(tag)*100+i,secs,R[i%len(R)][1].copy()) for i in range(n)]
    with mp.Pool(4) as p: X=p.map(g3,J,1)
    C.setsl(200); C.setsm(200); B=[]
    for m in ms:
        r=sorted([x[1] for x in X if x[0]==m],key=lambda a:-a[0]); B+=[(m,*x) for x in r[:4]]; print(m,[round(x[0]) for x in r])
    for b in B:
        for i in range(3):
            if b[0]>>i&1: b[2][8+i]=b[2][5+i]*math.pi/60
    for (d,s,v),r in zip(B,oracle.prun([photo(v) for _,_,v in B])): print(d,round(s),'game',r['score'],r['same'],r['clr'][:3],[round(float(x),2) for x in v],eye(v).round())
    pickle.dump(X,open('s/Z_%s.p'%tag,'wb'))
