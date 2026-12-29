import os; os.environ.setdefault('LIB','sim3.so')
from S import *
K3=pickle.load(open('/tmp/cl/s/K3.p','rb')).copy(); C.setk3.argtypes=[dp,ct.c_int]; C.setk3(P(K3),len(K3)); C.setsl.argtypes=[ct.c_double]; C.setcon(0,119,56); K4=pickle.load(open('/tmp/cl/s/K4.p','rb')); C.setk4.argtypes=[dp]*3; C.setk4(*[P(x) for x in K4]); C.setsm.argtypes=[ct.c_double]
def go(a):
    sl,s,secs=a; C.setsl(sl); return sl,run((s,secs,None))
def K(v): return float(C.k3m(v[0],v[1]))
C.k3m.restype=ct.c_double if hasattr(C,'k3m') else None
if __name__=='__main__':
    import multiprocessing as mp,oracle
    SLS=[float(x) for x in sys.argv[2].split(',')]; n=int(sys.argv[1]); secs=float(sys.argv[3])
    with mp.Pool(4) as p: R=p.map(go,[(d,s,secs) for d in SLS for s in range(100,100+n)],1)
    B=[]
    for d in SLS:
        r=sorted([x[1] for x in R if x[0]==d],key=lambda a:-a[0]); B+=[(d,*x) for x in r[:4]]; print(d,[round(x[0]) for x in r])
    C.setsl(200)
    for (d,s,v),r in zip(B,oracle.prun([photo(v) for _,_,v in B])): print(d,round(s),'game',r['score'],r['same'],r['clr'][:3],[round(float(x),2) for x in v],eye(v).round())
    pickle.dump(R,open('s/S2_%s.p'%sys.argv[2],'wb'))
