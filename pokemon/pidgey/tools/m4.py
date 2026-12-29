from pol import *
def job(a):
    dt,dy,oz,ta,ec=a; z=-1007.3+(dt-729)*2.036+oz; random.seed(hash(a)); L.setfz(1)
    best=(-1e9,None); L.seed(random.randrange(1<<30)); L.setcon(9,9,0,.1,-1500,-600)
    for i in range(3):
        q=np.array([z,2.978-.004*oz+random.gauss(0,.02),.38+random.gauss(0,.03),ta+dt-729,dt,dt+ec,0,0,dy],'f8'); v=L.climb(D_(q),2,300)
        if v>best[0]: best=(v,q.copy())
    v,x,_=score(best[1],2); return int(x),round(v),a,[round(float(k),3) for k in best[1][1:3]]
J=[(dt,dy,oz,ta,ec) for dt in (728,729,730) for dy in (-24.75,-29.7) for oz in (-3,0,3) for ta in (630,635,640,645,655) for ec in (150,154)]
if __name__=='__main__':
    with Pool(4) as p: R=p.map(job,J,chunksize=2)
    R.sort(key=lambda r:-r[1]); print(*R[:22],sep='\n')
    for k,i in (('dt',0),('dy',1),('oz',2),('ta',3),('ec',4)): print(k,{v:max(r[1] for r in R if r[2][i]==v) for v in sorted({r[2][i] for r in R})})
