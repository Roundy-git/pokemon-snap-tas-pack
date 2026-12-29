from sim import *
from multiprocessing import Pool
def job(a):
    dt,te,ta,dy,oz=a; z=-1007.3+(te-882)*2.036+oz; L=[(y,p) for y in [2.963+.005*i for i in range(5)] for p in [.325+.015*i for i in range(5)]]
    s=2.0*0; R=prun([photo((150,220,z),y-.003*oz*0,p,[('e',te,dy),('c',dt,0),('a',ta,0)]) for y,p in L]); v=sorted(((r['score'],r['same'],l) for r,l in zip(R,L)),reverse=True)
    return v[0][0],round(sum(x[0] for x in v[:10])/10),sum(x[0]>=5650 for x in v),a,v[0][1:]
if __name__=='__main__':
    J=[(c,882,ta,dy,oz) for c in (727,728,729) for ta in (626,630) for dy in (-24.75,-29.7) for oz in (-3,0,3,6)]
    J+=[(728,882,630,-19.8,0),(728,882,630,-34.65,0),(728,882,622,-29.7,3)]
    with Pool(4) as p: R=p.map(job,J,chunksize=1)
    R.sort(reverse=True); print(*R[:30],sep='\n')
