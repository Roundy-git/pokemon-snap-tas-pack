# fine.py tag y pt secs : many smooth aims ending close to the wanted spot, judged by the game's own scorer
from syn import *
tag,ty,tp,secs=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); BK=int(open('st/back_%s'%tag).read())
def go(sd):
    rg=random.Random(sd); w=wb(open('st/w_%s.wb'%tag,'rb').read()); w.nrand=0; base=[b[1] for b,_ in pickle.load(open('aim_%s.p'%tag,'rb'))[1]]; t0=time.time(); o={}
    def f(p):
        S=seq(p,BK)
        if S is None: return 9,None,0,0
        z=runa(w,S); e,at=z.cam; y=math.atan2(at[0]-e[0],at[2]-e[2]); q=math.asin((at[1]-e[1])/20); return (max(abs(y-ty)/.012,abs(q-tp)/.007) if z.c.zoom else 9),z,y,q
    lo=[0,-65,-65,4,0,-60,-60,2,0]; hi=[12,65,65,30,12,60,60,26,14]
    while time.time()-t0<secs:
        p=list(rg.choice(base)); c=f(p)[0]
        for _ in range(400):
            q=list(p)
            for _ in range(rg.choice([1,1,2])): i=rg.randrange(9); q[i]=max(lo[i],min(hi[i],q[i]+rg.choice([-9,-4,-2,-1,1,2,4,9])))
            d,z,y,t=f(q)
            if d<=c or rg.random()<.05: p,c=q,d
            if d<1:
                k=(round(y,4),round(t,4)); m=abs(q[1])+abs(q[2])+abs(q[5])+abs(q[6]); 
                if k not in o or m<o[k][0]: o[k]=(m,q,rec(z,*z.cam))
    return o
if __name__=='__main__':
    with mp.Pool(4) as P: R=P.map(go,range(4))
    D={}
    for o in R:
        for k,v in o.items():
            if k not in D or v[0]<D[k][0]: D[k]=v
    K=list(D); random.shuffle(K); K=K[:1400]; print(len(D),'aims'); Q=prun([D[k][2] for k in K],n=4); X=sorted(zip([q['score'] for q in Q],K),key=lambda x:(-x[0],D[x[1]][0])); print([(s,k,D[k][:2]) for s,k in X[:8]]); 
    pickle.dump((BK,[((s,D[k][1]),(s,)+k) for s,k in X[:10]]),open('aim_%s.p'%(tag+'f'),'wb'))
