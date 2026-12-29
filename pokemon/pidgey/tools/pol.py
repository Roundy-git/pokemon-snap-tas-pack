from pd import *
from ks import ev,sim
from multiprocessing import Pool
L.climb.restype=ct.c_double; L.climb.argtypes=[dp,ct.c_int,ct.c_int]; L.setfz(1); L.seed.argtypes=[ct.c_ulonglong]; L.setcon(9,9,35,.1,-1500,-600)
def polish(z,ta,tc,te,it=350,n=3,dy=None):
    best=(-1e9,None); L.seed(random.randrange(1<<30))
    L.setcon(9,9,35 if dy is None else 0,.1,-1500,-600)
    for i in range(n):
        E=(150,220,z); P=TAB['e'][te][0]; dx,dz=P[0]-150,P[2]-z; q=np.array([z,math.atan2(dx,dz)-.02+random.gauss(0,.08),.42+random.gauss(0,.06),ta,tc,te,0,0,-18.],'f8')
        s=L.climb(D_(q),2,it); 
        if s>best[0]: best=(s,q.copy())
    L.climb(D_(best[1]),2,it); v,x,_=score(best[1],2); return x,v,best[1].tolist()
def job(a):
    P,dt=a; Z,d=sim(P); c=next(n for n in Z if Z[n]>=-2469.5); aa=next(n for n in Z if Z[n]>=-2377.5); random.seed(dt)
    ph=c+dt; te=ph-597
    if TAB['e'][te][3]!=2: return (0,0,None,P,dt)
    return (*polish(Z[ph],ph-aa,dt,te),P,dt)
if __name__=='__main__':
    S=[]
    for f in ('k3_1.log','k3_2.log','k3_3.log','k3_4.log'):
        for l in open(f):
            if l[0]=='(': S.append(eval(l)[3])
    for l in open('ks1.log').read().splitlines()+open('ks2.log').read().splitlines():
        w=l.split(None,2)
        if len(w)==3 and w[0] in('6','8'):
            p=eval(w[2][:w[2].index(')]')+2]); S.append([(n,1 if x=='R' else -1) for n,x in p])
    J=[(P,dt) for P in S for dt in range(725,733)]
    with Pool(4) as po: R=po.map(job,J,chunksize=4)
    R.sort(key=lambda r:-r[0]); pickle.dump(R,open('pol.p','wb')); seen=set()
    for r in R:
        if len(r[3]) and str(r[3]) not in seen: seen.add(str(r[3])); print(int(r[0]),round(r[1]),'n',len(r[3]),'dt',r[4],[round(x,3) for x in r[2]] if r[2] else 0,r[3])
