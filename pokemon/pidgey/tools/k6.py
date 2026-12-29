from ks4 import *
B=[(603, 1), (622, 1), (644, 1), (663, 1), (682, -1), (701, -1), (724, -1), (753, -1), (775, 1), (797, 1), (829, 1), (1044, -1)]
c0,a0,z0,_=st(B)
def go(s):
    random.seed(s); t=time.time(); R={}
    while time.time()-t<50:
        P=[list(p) for p in B]
        for i in range(6 if s%2 else 7,12): 
            P[i][0]+=int(random.gauss(0,[2,2,4,8,6][i-7] if i>6 else 2)); 
            if i<11 and random.random()<.2: P[i][1]*=-1
        P=[tuple(p) for p in P]
        if sum(p[1] for p in P)%4!=sum(p[1] for p in B)%4 or any(P[m+1][0]-P[m][0]<20 for m in range(5,11)): continue
        Z,d=sim(P); c=next(n for n in Z if Z[n]>=-2469.5)
        if c!=c0: continue
        a=next(n for n in Z if Z[n]>=-2377.5)
        if a-a0 not in(2,3): continue
        # require stable crossing (moving, not on the edge of a pause)
        z=Z[1483]-z0
        P=P[:11]+[(P[11][0]-round((z+.5)/.63),P[11][1])]; z=st(P)[2]-z0
        if abs(z+.5)<.8: R[str(P)]=(a-a0,round(z,1),round(Z[c0]+2469.5,1),round(Z[c0-1]+2469.5,1),P[6:])
    return list(R.values())
if __name__=='__main__':
    with Pool(4) as p: R=sum(p.map(go,range(4)),[])
    print(len(R)); R.sort(key=lambda r:abs(r[2]-(sim(B)[0][c0]+2469.5))); seen=set()
    for r in R:
        k=(r[4][2][0]//3,r[4][3][0]//3,r[4][2][1]);
        if k not in seen: seen.add(k); print(r)
        if len(seen)>14: break
