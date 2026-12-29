import pickle,math,numpy as np
def traj(f,who,x0):
    L=pickle.load(open(f,'rb')); R=[]
    for l in L:
        for q in l[2]:
            if q[0]==who: R.append((l[1],[q[1][0]+(4000 if q[1][0]<3000 else 0),q[1][1],q[1][2]],q[2],q[3]))
    i=next(i for i in range(3,len(R)) if abs(R[i][1][0]-R[i-1][1][0])>.01 and R[i][0]>3890)
    out=[]; an=1; pt=None
    for k in range(i,len(R)):
        s,P,y,t=R[k]
        if pt is not None and t<pt-1e-3 or (an==4 and pt is not None and t<pt):
            if an==1: an=3
            elif an==3: an=4
            elif an==4: an=5
            elif an==5 and abs(P[1]-R[-1][1][1])<30 and abs(P[0]-x0)<1 : an=0
        if an==5 and abs(P[0]-x0)<.2 : an=0
        pt=t; out.append((s,P,y,t,an))
    s0=out[0][0]-(2 if out[0][3]>1 else 1)
    return [(s-s0,P,y,t,a) for s,P,y,t,a in out],[ (s,P,y,t) for s,P,y,t in R[:i]]
A,Aw=traj('/tmp/w/hit_A3.p','ed818',5069.1); B,Bw=traj('/tmp/w/hit_B.p','f1398',5240.8)
if __name__=='__main__':
    for n,T in(('A',A),('B',B)):
        print(n,len(T)); la=None
        for x in T:
            if x[4]!=la: print('  ',x[0],[round(c,1) for c in x[1]],round(x[2],3),round(x[3],2),x[4]); la=x[4]
        print('  end',T[-1])
