import en2h; from en2h import *
IDX={k:{t:i for i,(t,_) in enumerate(ST[k])} for k in ST}
def st(k,t):
    for d in(0,1,-1):
        if t+d in IDX[k]: return ST[k][IDX[k][t+d]][1]
def f(a):
    ts,t5,t6=a; Q=[st('s',ts),st('5',t5),st('6',t6)]; B=(0,0)
    for m in np.arange(.388,.42,.002):
        e=eye(m,0); s,mt=compose('cave',4,Q,e); q=best_aim(s,mt,e,seeds=[(-1.37+(.4-m)*2.5,-.005)],grid=.8,ring=2,top=2,steps=(.35,.17,.08))
        if q[0]>B[0]: B=(q[0],m,round(float(q[1]),4),round(float(q[2]),4))
    return a,B
if __name__=='__main__':
    J=[(1380+a,1209+b,732+c) for a in (1,2,4,5,6,7,8,9,10,11) for b in range(1,8) for c in (0,2,3,4)]
    t0=time.time()
    with Pool(4) as p: R=p.map(f,J,chunksize=1)
    print(time.time()-t0); R.sort(key=lambda r:-r[1][0]); [print(r[0],'d5',r[0][0]-r[0][1],'d6',r[0][0]-r[0][2],r[1]) for r in R[:40]]; pickle.dump(R,open('/srv/jp/mxh.p','wb'))
