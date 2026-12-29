from sim import *
from multiprocessing import Pool
B=(728,882,630,-29.7,0.)
def job(a):
    dt,te,ta,dy,z0=a; z=-1007.3+z0; ys=[2.966-.003*z0/3+.003*i for i in range(5)]; ps=[.33+.007*i for i in range(5)]
    v=sorted((r['score'] for r in prun([photo((150,220,z),y,p,[('e',te,dy),('c',dt,0),('a',ta,0)]) for y in ys for p in ps])),reverse=True)
    return a,v[0],v[3],round(sum(v[:12])/12)
if __name__=='__main__':
    J=[(c,882,a,d,z) for c in (727,728) for a in (625,626,627,628) for z in (-2.5,-1.,1.) for d in (-29.7,)]+[(c,882,a,-24.75,z) for c in (727,728) for a in (626,627) for z in (-1.5,0)]
    with Pool(4) as p:
        for r in p.imap(job,J): print(r,flush=True)
