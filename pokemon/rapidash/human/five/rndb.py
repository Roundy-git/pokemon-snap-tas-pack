# bmap.py tag base.k n0 k yaws pits tend : from a recorded run's inputs up to step n0, throw at k with each aim; stops of middle, right, left
from hm import *
tag,base,n0,A,sa,st_,seed,TE,who=sys.argv[1],sys.argv[2],int(sys.argv[3]),eval(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]),sys.argv[9]; r=2; rng=np.random.RandomState(seed)
I=pickle.load(open(base,'rb')); h=H('bm'+tag,secs=110); h.load(); T=time.time(); R=[]
for b,x,y in I[:n0]: h.step(b,x,y)
h.e.save(W_+'BM'+tag+'.State')
def st():
    e=h.e; o={}
    for x,n in ((P1,'M'),(P3,'R'),(P2,'L')):
        a=h.ad(x)
        if a: o[n]=AN.get(e.w(e.w(a+0x58)+0x80)&0xffff,0)
    return o
while time.time()-T<74:
    k3=A[0]+int(round(st_*rng.randn())); yw,pt=A[1]+sa*rng.randn(),A[2]+sa*rng.randn(); h.load('BM'+tag,n0); h.sx=h.sy=0
    while h.k<k3: h.to(yw,pt,'R' if who=='M' else '',mx=78,sl=40,gain=1100)
    a=aimof(h); h.e.step('A',0,0); h.e.step('A',0,0); h.k+=2; o={}
    while h.k<TE:
        h.e.step('R' if h.k<k3+2+r else '',0,0); h.k+=1
        if h.k<k3+8: continue
        for n,v in st().items():
            if v==5 and n not in o and not(n=='L' and h.k<295): o[n]=h.k
        if who in o: break
    R.append((k3,round(a[0],3),round(a[1],3),o.get('M'),o.get('R'),o.get('L'))); print(*R[-1],flush=True)
h.e.close(); pickle.dump(R,open('rb_%s.p'%tag,'wb'))
