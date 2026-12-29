# yaw of Starmie 2 and 3 free: what would a timed turn be worth in the ride we have?
from t33 import *
TS=pickle.load(open('T15.p','rb'))
def an(a):
    seed,S,free=a; g=np.random.default_rng(seed); t0=time.time(); base=yw0(S); best=cur=None
    while time.time()-t0<42:
        if cur is None: c=[11388.,list(base)]
        else:
            c=[cur[1][0],list(cur[1][1])]; u=g.random()
            if u<.35: c[0]=float(np.clip(c[0]+g.normal(0,15),11330,11450))
            else:
                i=free[g.integers(len(free))]; c[1][i]=float(g.uniform(0,6.283)) if g.random()<.25 else c[1][i]+float(g.normal(0,.12))
        z=fine(S,c[1],c[0],24,int(g.integers(1e6)),cur[0][1:] if cur else None)
        if z[0]<4600: z=max(z,fine(S,c[1],c[0],12,1))
        T=25*(1-(time.time()-t0)/42)+1
        if cur is None or z[0]>=cur[0][0] or g.random()<np.exp((z[0]-cur[0][0])/T): cur=(z,c)
        if best is None or z[0]>best[0][0]: best=(z,c)
    return best,S,free,[round(float(np.degrees(wr(best[1][1][i]-base[i]))%360)) for i in(1,2)]
def yw0(S):
    o=pickle.load(open('t42_0.p','rb'))[2]; o=[q for q in o if q[2]==-30 and q[3]==-15][0]; M=[x for x in mons_of(o[0]) if x['id']==121]; e={}
    for x in M:
        for k in(1,2,3):
            if np.linalg.norm(PT[k]-OFF6-np.array(x['pos']),axis=1).min()<1: e[k]=x['yaw']
    return [e[1],e[2]+.0606*(S[1]-203),e[3]+.046*(S[2]-197)]
if __name__=='__main__':
    J=[(s,S,f) for S in((320,203,197),(318,201,195)) for f in((1,2),(1,),(2,)) for s in range(2 if f==(1,2) else 1)]
    with mp.get_context('fork').Pool(4) as p:
        for r in sorted(p.map(an,J,1),key=lambda r:-r[0][0][0]): print(r[0][0][0],r[1],'free',[i+1 for i in r[2]],'extra turn deg S2,S3',r[3],round(r[0][1][0]),np.round(r[0][0][1:],3))
