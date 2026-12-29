# raq.py state tag secs seed T0 pool : anneal plans with the real picture score
from evq import *
CAP=1.17
def view(z,o):
    e=eye(z); v=z.v[o[2]]; y,p=angles(e,(v.x,v.y+45,v.z)); return e,y+o[0],p+o[1]
def quick(z,o,full=0):
    s,m=scene(z); e,y,p=view(z,o)
    def f(a,b):
        r=fast(s,e,at_of(e,y+a,p+b),m)
        return r.total
    q=f(0,0); best=(q,o)
    if full:
        for a,b in ((.02,0),(-.02,0),(0,.02),(0,-.02),(.006,0),(-.006,0),(0,.006),(0,-.006)):
            q=f(a,b)
            if q>best[0]: best=(q,(o[0]+a,o[1]+b,o[2]))
    return best
clip=lambda v,a,b:max(a,min(b,v))
def mut(a,sz,rg):
    c,n,x,y,k,r,w=a; u=rg.random()
    if u<.6: s=1+25*sz*rg.random(); x=clip(x+round(rg.gauss(0,s)),-80,80); y=clip(y+round(rg.gauss(0,s)),-80,80); n=clip(n+round(rg.gauss(0,2)),4,70) if rg.random()<.3 else n
    elif u<.75: n=clip(n+round(rg.gauss(0,1+6*sz)),4,70)
    elif u<.93: w=clip(w+rg.choice((-2,-1,-1,1,1,2)),-24,20)
    elif u<.96: c=rg.choice((0,1,2,4,8))
    elif u<.98: x=rg.randint(-80,80); y=rg.randint(-80,80)
    else: r^=2
    return (c,n,x,y,k,r,w)
def refine(w,R,T,o,secs,T0,rg,nrpen=60):
    PN=lambda z,Q:nrpen*z.nrand+8*len(Q)
    z=fin(w,R,T); cur=quick(z,o,1)[0]-PN(z,R); best=(cur,R,T,o); t0=time.time(); ev=0
    while time.time()-t0<secs:
        f=(time.time()-t0)/secs; Te=T0*(1-f)**2+4; Q=list(R); T2=T; o2=o; u=rg.random(); sz=1-f
        if u<.10: k=rg.choice([.004,.015,.04]); o2=(o[0]+rg.gauss(0,k),o[1]+rg.gauss(0,k),o[2])
        elif u<.25: T2=int(clip(T+round(rg.gauss(0,1+12*sz)),55,330))
        else:
            i=min(len(Q)-1,int(len(Q)*rg.random()**.5)); Q[i]=mut(Q[i],sz*rg.random(),rg)
            if rg.random()<.2: i=rg.randrange(len(Q)); Q[i]=mut(Q[i],sz,rg)
            if u<.29 and len(Q)<12: j=rg.randint(0,len(Q)); Q.insert(j,(rg.choice([0,1,2,8]),rg.randint(4,25),rg.randint(-80,80),rg.randint(-80,80),0x8000,rg.choice((0,2)),-rg.randint(0,4)))
            elif u<.33 and len(Q)>1: Q.pop(rg.randrange(len(Q)))
        ev+=1; z=fin(w,Q,T2)
        if z is None or z.nrand>6 or z.c.blk+z.c.m>CAP+.002: continue
        q,o2=quick(z,o2,rg.random()<.3); v=q-PN(z,Q)
        if v>=cur or rg.random()<math.exp((v-cur)/Te): cur,R,T,o=v,Q,T2,o2
        if v>best[0]: best=(v,Q,T2,o2)
    return best,ev
if __name__=='__main__':
    st_,tag,secs,seed,T0,pool=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; w=ldb(open('st/%s.wb'%st_,'rb').read()); w.nrand=0; w.near=1e9; w.step=0; rg=random.Random(seed*771+int(time.time()))
    os.makedirs(pool,exist_ok=True); per=float(sys.argv[7]) if len(sys.argv)>7 else secs-2; t0=time.time(); k=0
    while time.time()-t0<secs-per*.6:
        P=[]
        for f in glob.glob('pq_%s_*.p'%tag): P+=[(q[0]-60*fin(w,q[1],q[2]).nrand,q[1],q[2],None) for q in pickle.load(open(f,'rb'))]
        for f in glob.glob(pool+'/*.p'):
            try: P.append(pickle.load(open(f,'rb')))
            except Exception: pass
        P.sort(key=lambda q:-q[0]); q=P[min(len(P)-1,int(rg.expovariate(1/(1+seed%4*1.5))))]
        R,T,o=q[1:4]; z=fin(w,R,T); b=shot(z); r=b[3]
        L=[i for i,v in enumerate(z.v) if v.st>=EMG]; mi=L[r.idx]; v=z.v[mi]; y,p=angles(eye(z),(v.x,v.y+45,v.z)); o=((b[1]-y+math.pi)%(2*math.pi)-math.pi,b[2]-p,mi)
        B,ev=refine(w,R,T,o,per,T0,rg); z=fin(w,B[1],B[2]); b=shot(z); k+=1; s=b[0]-60*z.nrand
        pickle.dump((s,B[1],B[2],B[3],b[0]),open('%s/%05d_%d_%d.p'%(pool,s,int(time.time())%1000000,seed),'wb')); print(seed,'from',round(q[0]),'PIC',b[0],'ev',ev,'n',len(B[1]),'T',B[2],'step',z.step,'nr',z.nrand,sd(b[3]),dsc(z),flush=True)
