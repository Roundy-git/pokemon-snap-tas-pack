from S2 import *
def g3(a):
    m,s,secs,v=a; C.setsl(0); C.setsm(0); C.setym(m)
    if v is not None:
        for i in range(3):
            if m>>i&1: v[8+i]=v[5+i]*math.pi/60
    return m,run((s,secs,v))
if __name__=='__main__':
    import multiprocessing as mp,oracle
    n,secs=int(sys.argv[1]),float(sys.argv[2]); ms=[int(x) for x in sys.argv[3].split(',')]
    R=[r[1] for f in('s/a1.p','s/S2_0.p') for r in pickle.load(open(f,'rb'))if r[0] in((0.,0.),0.)]; R=[r for r in R if r[0]>5250]; R.sort(key=lambda a:-a[0])
    J=[(m,i+31,secs,R[i%len(R)][1].copy() if i%2 else None) for m in ms for i in range(n)]
    with mp.Pool(4) as p: X=p.map(g3,J,1)
    C.setsl(200); C.setsm(200); B=[]
    for m in ms:
        r=sorted([x[1] for x in X if x[0]==m],key=lambda a:-a[0]); B+=[(m,*x) for x in r[:2]]; print(m,[round(x[0]) for x in r])
    for b in B:
        for i in range(3):
            if b[0]>>i&1: b[2][8+i]=b[2][5+i]*math.pi/60
    for (d,s,v),r in zip(B,oracle.prun([photo(v) for _,_,v in B])): print(d,round(s),'game',r['score'],r['same'],r['clr'][:3],[round(float(x),2) for x in v],eye(v).round())
    pickle.dump(X,open('s/Y_%s.p'%sys.argv[3],'wb'))
