# aimA.py state out secs [Tmin Tmax] : smooth aim from a synced world to the best photo step
from judge import *
sys.path.insert(0,'/srv/ga')
RM=8
def push(x,y,n):
    m=max(abs(x),abs(y)); o=[]
    for i in range(n): k=min(1,(i+1)*RM/max(m,1),(n-i)*RM/max(m,1)); o.append((int(round(x*k)),int(round(y*k))))
    return o
def seq(p,T):
    w0,x1,y1,n1,gp,x2,y2,n2,zq=p; S=[(0,0,0)]*w0+[(0,*q) for q in push(x1,y1,n1)]+[(0,0,0)]*gp; Z=[(0x2000,0,0)]*zq+[(0x2000,*q) for q in push(x2,y2,n2)]; r=T-len(S)-len(Z)
    if r<2 or len(Z)+r<15: return None
    return S+Z+[(0x2000,0,0)]*r
def runa(w,S):
    z=cpw(w); p=z
    for u in S: p=cpw(z); wstep(z,*u)
    VL.photo(C.byref(z),C.byref(p)); return z
CA={}
def ev(z,rob=True):
    M=sceneA(z); e=tuple(z.c.eye); at=tuple(z.c.at); k=tuple(round(q,1) for q in e)+tuple((m['anim'],m['time'],round(m['pos'][0],1),round(m['yaw'],2)) for m in M)
    if k not in CA:
        if len(CA)>200: CA.clear()
        a=[math.atan2(m['pos'][0]-e[0],m['pos'][2]-e[2]) for m in M]; CA[k]=[compose('volcano',z.c.blk,[M[i]]+[M[j] for j in range(3) if j!=i],teye(e)) for i in range(3)],a
    C_,a=CA[k]; y=math.atan2(at[0]-e[0],at[2]-e[2]); pt=math.atan2(at[1]-e[1],math.hypot(at[0]-e[0],at[2]-e[2])); i=min(range(3),key=lambda i:abs(a[i]-y)); s,m=C_[i]; f=lambda d,q:fast(s,e,at_of(e,y+d,pt+q),m).total
    v=f(0,0)
    if rob and v>5000: v=.75*v+.25*min(f(d,q) for d,q in ((.005,0),(-.005,0),(0,.005),(0,-.005)))
    return v,y,pt,i
def solve(a):
    b,T,sd,secs,tg=a; w=wb(b); rg=random.Random(sd); ty,tp=tg
    def f(p):
        S=seq(p,T)
        if S is None: return -1e9
        z=runa(w,S); e,at=z.c.eye,z.c.at; y=math.atan2(at[0]-e[0],at[2]-e[2]); pt=math.atan2(at[1]-e[1],math.hypot(at[0]-e[0],at[2]-e[2])); d=abs((y-ty+math.pi)%(2*math.pi)-math.pi)+abs(pt-tp)
        if not z.c.zoom: return 1000-5000*d
        if d>.12: return 4000-3000*d
        return ev(z)[0]
    new=lambda:[rg.randint(0,4),rg.randint(-80,80),rg.randint(-80,80),rg.randint(4,30),rg.randint(0,4),rg.randint(-60,60),rg.randint(-60,60),rg.randint(4,20),rg.randint(0,6)]
    lo=[0,-80,-80,4,0,-70,-70,2,0]; hi=[40,80,80,60,30,70,70,40,14]; t0=time.time(); B=(-1e9,None)
    while time.time()-t0<secs:
        c=max(((f(p),p) for p in (new() for _ in range(80))),key=lambda q:q[0]); t1=time.time(); per=secs/2.2
        while time.time()-t1<per and time.time()-t0<secs:
            u=(time.time()-t1)/per; tt=200*(1-u)**2+4; p=list(c[1])
            for _ in range(rg.choice([1,1,2])): i=rg.randrange(9); p[i]=max(lo[i],min(hi[i],p[i]+round(rg.gauss(0,rg.choice([1,3,12])))))
            v=f(p)
            if v>=c[0] or rg.random()<math.exp((v-c[0])/tt): c=(v,p)
            if v>B[0]: B=(v,p)
    return B,T
def pt_(a): b,T,=a; w=wb(b); z=runa(w,[(0,0,0)]*(T-16)+[(0x2000,0,0)]*16); return pic(z),T,[(SN[v.st],round(v.at,1)) for v in z.v],round(z.c.m,4)
if __name__=='__main__':
    n,o,secs=sys.argv[1],sys.argv[2],float(sys.argv[3]); lo,hi=map(int,sys.argv[4:6]); b=open('/srv/ga/st/w_%s.wb'%n,'rb').read(); w=wb(b)
    with mp.Pool(4) as P:
        X=P.map(pt_,[(b,T) for T in range(lo,hi) if not (w.c.t+T)&1],1)
        for x in X: print(x[1],(w.c.t+x[1])&1,round(x[0][0]),x[2],x[3])
        Y=sorted(X,key=lambda x:-x[0][0])[:3]; R=P.map(solve,[(b,x[1],s,secs,(x[0][1],x[0][2])) for x in Y for s in (1,2,3,4)],1)
    R.sort(key=lambda r:-r[0][0]); pickle.dump(R,open('aim_%s.p'%o,'wb'))
    for r in R: print(round(r[0][0]),'T',r[1],r[0][1],'plain',round(ev(runa(w,seq(r[0][1],r[1])))[0]) if r[0][1] else '')
