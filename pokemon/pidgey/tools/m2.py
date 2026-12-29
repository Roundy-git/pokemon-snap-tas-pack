from pol import *
def job(a):
    dt,s=a; n0=725 # c tick 725 <-> z -1013.38
    z=-1013.38+(dt-725)*2.036; dy=0 if s is None else -4.95*min(s,14-s); random.seed(dt*50+(s or 0))
    best=(-1e9,None); L.seed(random.randrange(1<<30)); L.setfz(1);L.setcon(9,9,0,.1,-1500,-600)
    for i in range(3):
        P=TAB['e'][dt+153][0]; dx,dz=P[0]-150,P[2]-z
        q=np.array([z,math.atan2(dx,dz)+.15+random.gauss(0,.1),.38+random.gauss(0,.06),dt-89,dt,dt+153,0,0,dy],'f8'); v=L.climb(D_(q),2,300)
        if v>best[0]: best=(v,q.copy())
    v,x,_=score(best[1],2); return int(x),dt,s,[round(k,3) for k in best[1][:3]]
if __name__=='__main__':
    J=[(dt,s) for dt in range(717,738,2) for s in (None,1,2,3,5,7,9,10,11,12,13)]
    with Pool(4) as p: R=p.map(job,J,chunksize=2)
    M={(r[1],r[2]):r[0] for r in R}; print('dt  ',*('%5s'%s for s in (None,1,2,3,5,7,9,10,11,12,13)))
    for dt in range(717,738,2): print(dt,*('%5d'%M[dt,s] for s in (None,1,2,3,5,7,9,10,11,12,13)))
    print(sorted(R,key=lambda r:-r[0])[:8])
