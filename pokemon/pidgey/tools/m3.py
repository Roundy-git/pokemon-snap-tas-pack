from pol import *
def job(a):
    dt,s,oz=a; z=-1013.38+(dt-726)*2.036+oz; dy=-4.95*min(s,14-s); random.seed(dt*50+s+int(oz*9)); L.setfz(1)
    best=(-1e9,None); L.seed(random.randrange(1<<30)); L.setcon(9,9,0,.1,-1500,-600)
    for i in range(4):
        P=TAB['e'][dt+154][0]; dx,dz=P[0]-150,P[2]-z
        q=np.array([z,math.atan2(dx,dz)+.17+random.gauss(0,.05),.38+random.gauss(0,.05),dt-89,dt,dt+154,0,0,dy],'f8'); v=L.climb(D_(q),2,350)
        if v>best[0]: best=(v,q.copy())
    v,x,_=score(best[1],2); return int(x),dt,s,oz,[round(float(k),3) for k in best[1][1:3]]
J=[(dt,s,oz) for dt in (728,729,730,731) for s in (7,9,10,11) for oz in (-3,0,3)]
if __name__=='__main__':
    with Pool(4) as p: R=p.map(job,J,chunksize=2)
    M={(r[1],r[2],r[3]):r[0] for r in R}
    for oz in(-3,0,3):
        for dt in (728,729,730,731): print(oz,dt,*("%5d"%M[dt,s,oz] for s in (7,9,10,11)))
    print(sorted(R,key=lambda r:-r[0])[:14])
