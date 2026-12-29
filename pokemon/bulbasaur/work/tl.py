# translate/rotate real groups: where would they score best?
from rate import *; import multiprocessing as mp, glob
def go(a):
    nm,T,ms,seed=a; r=np.random.default_rng(seed); best=(0,)
    c=np.mean([[m[0],m[1]] for m in ms],0)
    t0=time.time(); cand=[]
    while time.time()-t0<6:
        q=r.uniform(1.3,1.62); x,z=rail(q,0); an=r.uniform(0,6.283); d=r.uniform(240,420); X=x+d*math.sin(an); Z=z+d*math.cos(an)
        if gnd(X,Z)[0]<0 or X>x-0 and q<1.5: continue
        th=r.normal(0,.25); k,s_=math.cos(th),math.sin(th); M=[(X+(m[0]-c[0])*k+(m[1]-c[1])*s_,Z-(m[0]-c[0])*s_+(m[1]-c[1])*k,m[2]+th,m[3],m[4]) for m in ms]
        s,b=cam(M,q-.03,q+.03,0,.4,85.3,114.7,40,80)
        cand.append((s,tuple(c),X,Z,th,q,b,M))
    cand.sort(key=lambda a:-a[0]); out=[]
    for a in cand[:2]:
        s,b=cam(a[7],a[5]-.06,a[5]+.06,0,.4,85.3,114.7,100,450); out.append((s,nm,T,a[2]-c[0],a[3]-c[1],a[4],b))
    return max(out,key=lambda a:a[0])
if __name__=='__main__':
    J=[]
    for f in glob.glob('rt_u*.p'):
        for i,o in enumerate(pickle.load(open(f,'rb'))):
            F=[l for l in o['L'] if len(l['m'])==3 and sum(AI.get(m['anim'])==9 for m in l['m'])==3]
            for l in F[::4]: J.append((f[3:-2]+'_%d'%i,l['T'],mm(l,AI),len(J)))
    print(len(J)); import random; random.seed(5); random.shuffle(J); J=J[:16]
    with mp.Pool(4) as p: r=p.map(go,J,1)
    r.sort(key=lambda a:-a[0]); pickle.dump(r,open('tl.p','wb'))
    for a in r[:14]: print(round(a[0]),a[1],a[2],'shift %.0f %.0f rot %.2f'%a[3:6]); show(a[0],a[6])
