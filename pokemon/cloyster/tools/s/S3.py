from S2 import *
# python S3.py out infile n secs "sl,sm;sl,sm"
def g2(a):
    sl,sm,s,secs,v=a; C.setsl(sl); C.setsm(sm); return (sl,sm),run((s,secs,v))
if __name__=='__main__':
    import multiprocessing as mp,oracle
    out,inf,n,secs=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); sls=[tuple(map(float,x.split(','))) for x in sys.argv[5].split(';')]
    R=[r[1] for f in inf.split(',') for r in pickle.load(open(f,'rb'))]; R.sort(key=lambda a:-a[0]); R=[r for r in R if r[0]>5150 or r in R[:6]][:n]
    J=[(*s,i+7,secs,R[i%len(R)][1].copy()) for s in sls for i in range(n)]
    with mp.Pool(4) as p: X=p.map(g2,J,1)
    C.setsl(200); C.setsm(200); B=[]
    for s in sls:
        r=sorted([x[1] for x in X if x[0]==s],key=lambda a:-a[0]); B+=[(s,*x) for x in r[:3]]; print(s,[round(x[0]) for x in r])
    for (d,s,v),r in zip(B,oracle.prun([photo(v) for _,_,v in B])): print(d,round(s),'game',r['score'],r['same'],r['clr'][:3],[round(float(x),2) for x in v],eye(v).round())
    pickle.dump([(x[0],x[1]) for x in X],open(out,'wb'))
