# aimT.py tag out : finer grid on the real photo, then smooth aim plans that end exactly there
from judge import *; import struct; from seqA import seq; from aimA import runa
def job(a):
    b,T,ty,tp,sd,secs=a; w=wb(b); rg=random.Random(sd)
    def f(p):
        S=seq(p,T)
        if S is None: return 1e9
        z=runa(w,S); e,at=z.c.eye,z.c.at
        if not z.c.zoom: return 1e3
        return math.hypot((math.atan2(at[0]-e[0],at[2]-e[2])-ty+math.pi)%(2*math.pi)-math.pi,math.atan2(at[1]-e[1],math.hypot(at[0]-e[0],at[2]-e[2]))-tp)*1000+.02*(max(0,max(abs(p[1]),abs(p[2]))-60)+abs(p[5])*.3+abs(p[6])*.3)
    new=lambda:[rg.randint(0,4),rg.randint(20,80),rg.randint(20,80),rg.randint(15,30),0,rg.randint(-40,40),rg.randint(-40,40),rg.randint(3,14),rg.randint(0,4)]
    lo=[0,-80,-80,4,0,-60,-60,2,0]; hi=[20,80,80,60,20,60,60,40,14]; B=min((f(p),p) for p in (new() for _ in range(300))); c=B; t0=time.time()
    while time.time()-t0<secs:
        u=(time.time()-t0)/secs; p=list(c[1])
        for _ in range(rg.choice([1,1,2])): i=rg.randrange(9); p[i]=max(lo[i],min(hi[i],p[i]+round(rg.gauss(0,rg.choice([1,3,10])))))
        v=f(p)
        if v<=c[0] or rg.random()<math.exp((c[0]-v)/(20*(1-u)**2+.1)): c=(v,p)
        if v<B[0]: B=(v,p)
    return B,T,(ty,tp)
if __name__=='__main__':
    tag,T=sys.argv[1],int(sys.argv[2]); p,q=pickle.load(open('PH_%s.p'%tag,'rb'))[0]; c=struct.unpack('>6f',p[0][8:32]); e=c[:3]; y=math.atan2(c[3]-e[0],c[5]-e[2]); pt=math.atan2(c[4]-e[1],math.hypot(c[3]-e[0],c[5]-e[2])); D=[(a*.002,b_*.0025) for a in range(-9,5) for b_ in range(-10,8)]; R=[]
    for a,b_ in D: r=bytearray(p[0]); r[20:32]=struct.pack('>3f',*at_of(e,y+a,pt+b_)); R.append(bytes(r))
    Q=prun(R,n=4); V={d:x['score'] for d,x in zip(D,Q)}; av=lambda d:V[d]+.25*np.mean([V.get((round(d[0]+i*.002,6),round(d[1]+j*.0025,6)),6000) for i,j in ((1,0),(-1,0),(0,1),(0,-1))]); V={(round(a,6),round(b_,6)):v for (a,b_),v in V.items()}; o=sorted(V,key=av,reverse=True)[:12]
    print([(V[d],d) for d in o]); b=open('/srv/ga/st/w_%s.wb'%tag,'rb').read()
    with mp.Pool(4) as P: R=P.map(job,[(b,T,y+d[0],pt+d[1],s,14) for d in o for s in (11,12,13)],1)
    R.sort(key=lambda r:r[0][0]); [print(round(r[0][0],2),r[0][1],round(r[2][0]-y,4),round(r[2][1]-pt,4)) for r in R[:8]]
    pickle.dump([((6180,r[0][1]),T) for r in R],open('aim_%s.p'%tag,'wb'))
