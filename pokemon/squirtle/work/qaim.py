# qaim.py state T seed secs out : from the last throw: hold like tofq, turn to di 1, look, zoom, picture at step T
from evq import *
def ramp(x,y,n,k=4): return [(int(x*min(1,(i+1)/k,(n-i)/k)),int(y*min(1,(i+1)/k,(n-i)/k))) for i in range(n)]
def sc(z,da=0,db=0,exact=False):
    s,m=scene(z,exact); e=tuple(z.c.eye); y,p=angles(e,tuple(z.c.at)); return fast(s,e,at_of(e,y+da,p+db),m)
def holdseq(w,T,TL,fd=1):
    z=cpw(w); S=[]
    for t in range(T,0,-1):
        di=z.c.di
        if z.c.turn: u=(0,0,0)
        elif t<=TL:
            if di==fd: break
            u=(1 if di==0 else 2 if di==2 else 2 if fd==0 else 1,0,0)
        else: u=(2 if di==1 else 1,0,0)
        wstep(z,*u); S.append(u)
    return S,z
def tail(p,N):
    n0,n1,x1,y1,n2,a,b,m1,c,d,m2=p; S=[(0,0,0)]*n0+[(0,*q) for q in ramp(x1,y1,n1)]+[(0,0,0)]*n2+[(0x2000,*q) for q in ramp(a,b,m1)+ramp(c,d,m2)]
    if len(S)>N-2: return None
    S+=[(0x2000,0,0)]*(N-len(S)); return S if sum(1 for u in S if u[0])>=13 else None
def runs(w,S):
    z=cpw(w); H=[]
    for u in S: wstep(z,*u); H.append(cpw(z))
    return H
if __name__=='__main__':
    f,T,seed,secs,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; w=ldb(open('st/%s.wb'%f,'rb').read()); w.nrand=0; rg=random.Random(seed); res=[]
    CD=[]; KK=set()
    for T_ in range(T-5,T+6):
        if (w.c.t+T_)&1: continue  # only even steps are drawn
        for TL in range(38,90,3):
          for fd in (0,1):
            S0,z0=holdseq(w,T_,TL,fd); n=T_-len(S0)
            if n<21: continue
            z=cpw(z0); [wstep(z,0,0,0) for _ in range(n)]; ey=angles(tuple(z.c.eye),tuple(z.c.at))[0]; key=(T_,round(z.c.m,5),fd,n); 
            if key in KK: continue
            KK.add(key); b=shot(z); dy=abs((b[1]-ey+math.pi)%(2*math.pi)-math.pi); CD.append((b[0]-300*max(0,dy-.035*(n-14)),T_,TL,fd,b[1],b[2],b[0],round(dy,2),n))
    CD.sort(reverse=True); 
    if seed==1: print(*[[round(float(x),3) for x in c] for c in CD[:9]],sep='\n')
    c_=CD[(seed-1)%4]; b0=c_[6]; T_,TL,fd,by,bp=c_[1:6]; S0,z0=holdseq(w,T_,TL,fd); N=T_-len(S0)
    def val(p):
        S=tail(p,N+4)
        if not S: return -9e9
        z=cpw(z0); zs=[]
        for i,u in enumerate(S):
            wstep(z,*u)
            if i in(N-2,N-1,N): zs.append(cpw(z))
        z=zs[1]; y,pt=angles(tuple(z.c.eye),tuple(z.c.at)); d=abs((y-by+math.pi)%(2*math.pi)-math.pi)+abs(pt-bp); r=sc(z).total
        if r<4500: return 2500-3000*d
        o=[sc(z,a,b).total for a,b in((.004,0),(-.004,0),(0,.004),(0,-.004))] if r>b0-300 else [r-100]
        return .7*r+.15*min(o)+.15*min(sc(zs[0]).total,sc(zs[2]).total)-sum(abs(x) for x in p[5:7]+p[8:10])/60
    new=lambda:[rg.randint(0,3),rg.randint(4,18),rg.randint(-80,80),rg.randint(-80,80),0,rg.randint(-50,50),rg.randint(-50,50),rg.randint(3,14),0,0,rg.choice([0,3])]
    t0=time.time(); c=max(((val(p),p) for p in (new() for _ in range(300))),key=lambda q:q[0]); best=c
    while time.time()-t0<secs:
        f_=(time.time()-t0)/secs; Te=150*(1-f_)**2+3; p=list(c[1])
        for _ in range(rg.choice([1,1,2])):
            i=rg.randrange(11)
            if i in(0,1,4,7,10): p[i]=max(0,p[i]+rg.choice([-3,-2,-1,1,2,3]))
            else: p[i]=max(-80,min(80,p[i]+round(rg.gauss(0,rg.choice([1,3,10])))))
        v=val(p)
        if v>=c[0] or rg.random()<math.exp((v-c[0])/Te): c=(v,p)
        if v>best[0]: best=(v,p)
    S=S0+tail(best[1],N+8); H=runs(w,S); z=H[T_-1]; print(seed,round(best[0]),best[1],'T',T_,TL,'di',fd,'max',b0,'scores',[sc(h).total for h in H[T_-4:T_+3]],sd(sc(z)),dsc(z)); pickle.dump(dict(S=S,T=T_,p=best[1],v=best[0]),open(out,'wb'))
