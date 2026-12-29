# aims.py worldfile seed secs out : from the last throw to the photo with the real camera (turn to front, look, zoom)
from ev import *
def ramp(x,y,n,k=4): return [(int(x*min(1,(i+1)/k,(n-i)/k)),int(y*min(1,(i+1)/k,(n-i)/k))) for i in range(n)]
def seqs(p,di):
    """p: tq (stall press step), use, tc (turn to front), n1,x1,y1 look, n2 rest, zoom look a,b,m1, c,d,m2, N total steps to the picture"""
    tq,use,tc,n1,x1,y1,n2,a,b,m1,c,d,m2,N=p; S=[]
    if di!=3:
        B=1 if di==2 else 2 if di==0 else 1
        S=[(0,0,0)]*tc+[(B,0,0)]+[(0,0,0)]*16
    elif use: S=[(0,0,0)]*tq+[(2,0,0)]+[(0,0,0)]*16+[(1,0,0)]+[(0,0,0)]*16
    else: S=[(0,0,0)]*tc
    S=S+[(0,*q) for q in ramp(x1,y1,n1)]+[(0,0,0)]*n2; Z=ramp(a,b,m1)+ramp(c,d,m2); S+=[(0x2000,*q) for q in Z]
    if len(S)>N: return None
    S+=[(0x2000,0,0)]*(N-len(S)); nz=sum(1 for u in S if u[0]==0x2000)
    return S if nz>=13 else None
def runs(w,S):
    z=cpw(w); H=[]
    for u in S: wstep(z,*u); H.append(cpw(z))
    return H
def sc(z,da=0,db=0,exact=False):
    s,m=scene(z,exact); e=tuple(z.c.eye); y,p=angles(e,tuple(z.c.at)); return fast(s,e,at_of(e,y+da,p+db),m)
def rob(z,exact=False):
    r=.004; q=[sc(z,a,b,exact).total for a,b in ((0,0),(r,0),(-r,0),(0,r),(0,-r))]; return .7*q[0]+.3*min(q),q
if __name__=='__main__':
    f,seed,secs,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; w=ldb(open(f,'rb').read()); w.nrand=0; rg=random.Random(seed); di=w.c.di
    z=cpw(w); TK=0
    while z.v[3].at<28.99: wstep(z,0,0,0); TK+=1
    TK-=1; print('target step',TK)
    B=[]; 
    for ag in (28,28.5,29,29.5):
        z=cpw(w); n=it(); VL.tofin(co.c,C.byref(z),fl(ag),C.byref(n)); s=shot(z); B.append((s[0],n.value,s[1],s[2]))
    b=max(B); print(b); 
    N0=b[1]; HI=[0]; g=lambda s:round(rg.gauss(0,s))
    def val(p):
        if p[1] and p[0]<5: return -9e9
        S=seqs(p,di)
        if not S: return -9e9
        H=runs(w,S); z=H[TK]; e=tuple(z.c.eye); y,pt=angles(e,tuple(z.c.at)); v=z.v[3]; ty,tp=angles(e,(v.x,v.y+45,v.z)); d=abs((y-ty+math.pi)%(2*math.pi)-math.pi)+abs(pt-tp)
        if d>.25: return 2000-3000*d
        r_=sc(z); q=r_.total-60*max(0,11-r_.ctr[0])*(r_.total>3500); 
        if q<HI[0]-400: return q-80
        q2=sc(H[TK-1]).total; q=.9*q+.1*min(q,q2); HI[0]=max(HI[0],q)
        return .5*q+.5*rob(z)[0]-2*sum(abs(x) for x in p[7:9]+p[10:12])/40
    def new():
        return [rg.randint(5,9),1,rg.randint(0,6),rg.randint(4,22),rg.randint(-80,80),rg.randint(-80,80),0,rg.randint(-50,50),rg.randint(-50,50),rg.randint(3,14),0,0,rg.choice([0,3]),TK+4]
    t0=time.time(); best=(-9e9,None)
    while time.time()-t0<secs:
        c=max(((val(p),p) for p in (new() for _ in range(40))),key=lambda q:q[0]); t1=time.time(); per=secs/2; HI[0]=0
        while time.time()-t1<per:
            f_=(time.time()-t1)/per; T=150*(1-f_)**2+3; p=list(c[1])
            for _ in range(rg.choice([1,1,2])):
                i=rg.randrange(14); s=rg.choice([1,3,10])
                if i==1:
                    if rg.random()<.1: p[1]^=1
                    continue
                if i==13: continue
                elif i in(0,2,3,6,9,12): p[i]=max(0,p[i]+rg.choice([-3,-2,-1,1,2,3]))
                else: p[i]=max(-80,min(80,p[i]+g(s)))
            v=val(p)
            if v>=c[0] or rg.random()<math.exp((v-c[0])/T): c=(v,p)
            if v>best[0]: best=(v,p)
    S=seqs(best[1],di); H=runs(w,S); z=H[TK]; print(seed,round(best[0]),best[1],'di0',di,'scores',[sc(h).total for h in H[TK-3:TK+4]],rob(z),sd(sc(z)),dsc(z)); pickle.dump(dict(S=S,p=best[1],v=best[0]),open(out,'wb'))
