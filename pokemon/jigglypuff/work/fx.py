import mxh; from mxh import *
def f2(a):
    e,ts,m=a; t5=ts+3593-3765+e; t6=ts+3593-4243+e; Q=[st('s',ts),st('5',t5),st('6',t6)]; ey=eye(m,0)
    s,mt=compose('cave',4,Q,ey); q=best_aim(s,mt,ey,seeds=[(-1.37+(.4-m)*2.5,-.005)],grid=.8,ring=2,top=2,steps=(.35,.17,.08))
    return q[0],e,ts,round(m,4),round(float(q[1]),4),round(float(q[2]),4),[x['time'] for x in Q]
if __name__=='__main__':
    es=[int(x) for x in sys.argv[1].split(',')]; t0=time.time()
    J=[(e,ts,m) for e in es for ts in range(1380,1391) for m in np.arange(.386,.418,.002)]
    with Pool(4) as p: R=p.map(f2,J,chunksize=4)
    R.sort(key=lambda r:-r[0]); print(len(R),time.time()-t0); [print(r) for r in R[:14]]
    for e in es: print(e,sum(r[0]>=6580 for r in R if r[1]==e),sum(r[0]>=6570 for r in R if r[1]==e))
