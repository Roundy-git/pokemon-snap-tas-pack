# aim.py world T seed secs out : smooth aim from a synced world to a photo at step T (picture shows step T)
import sr2; sys_=__import__('sys'); sys_.modules['sr']=sr2
from s3 import *
RM=6
def push(x,y,n):
    """smooth push of n steps: goes up and down at most RM per step"""
    m=max(abs(x),abs(y)); o=[]
    for i in range(n):
        k=min(1,(i+1)*RM/max(m,1),(n-i)*RM/max(m,1)); o.append((int(round(x*k)),int(round(y*k))))
    return o
def seq(p,T):
    """p: wait, x1,y1,n1, gap, x2,y2,n2 ; Z pressed when the second push starts"""
    w0,x1,y1,n1,gp,x2,y2,n2,zq=p; S=[(0,0,0)]*w0+[(0,*q) for q in push(x1,y1,n1)]+[(0,0,0)]*gp
    Z=[(0x2000,0,0)]*zq+[(0x2000,*q) for q in push(x2,y2,n2)]; r=T-len(S)-len(Z)
    if r<2 or len(Z)+r<16: return None
    return S+Z+[(0x2000,0,0)]*r
def runa(w,S):
    z=cpw(w); p=z
    for u in S: p=cpw(z); wstep(z,*u)
    z.cam=(tuple(p.c.eye),tuple(p.c.at)); return z   # the photo: Pokemon of this step, camera of the step before
CA={}
def ev(z,rob=True,full=False):
    M=scene(z)
    if M is None: return 0
    e,at=z.cam; k=tuple(round(q,2) for q in e)+tuple((m['time'],round(m['pos'][0],1),round(m['yaw'],2)) for m in M)
    if k not in CA:
        a=[math.atan2(m['pos'][0]-e[0],m['pos'][2]-e[2]) for m in M]; CA.clear() if len(CA)>200 else 0; CA[k]=[compose('cave',z.c.blk,[M[i]]+[M[j] for j in range(3) if j!=i],e) for i in range(3)],a
    C_,a=CA[k]; y=math.atan2(at[0]-e[0],at[2]-e[2]); pt=math.atan2(at[1]-e[1],math.hypot(at[0]-e[0],at[2]-e[2])); i=min(range(3),key=lambda i:abs(a[i]-y)); s,m=C_[i]
    v=fast(s,e,tuple(at),m).total
    if full: return v,y,pt,i
    if rob and v>5000: v=.7*v+.3*min(fast(s,e,at_of(e,y+d,pt+q),m).total for d,q in ((.006,0),(-.006,0),(0,.006),(0,-.006)))
    return v
def solve(w,T,sd,secs):
    rg=random.Random(sd); zz=runa(w,[(0,0,0)]*T); geo(zz); ty,tp=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value; C.memmove(C.byref(zz.c,St.eye.offset),(fl*3)(*zz.cam[0]),12); b0=val(zz,ty,tp,True); ty,tp=b0[1],b0[2]
    def f(p):
        S=seq(p,T)
        if S is None: return -1e9
        z=runa(w,S); e,at=z.cam; y=math.atan2(at[0]-e[0],at[2]-e[2]); pt=math.atan2(at[1]-e[1],math.hypot(at[0]-e[0],at[2]-e[2])); d=abs((y-ty+math.pi)%(2*math.pi)-math.pi)+abs(pt-tp)
        if not z.c.zoom: return 1000-5000*d
        if d>.15: return 4000-3000*d
        return ev(z)
    new=lambda:[rg.randint(0,10),rg.randint(-80,80),rg.randint(-80,80),rg.randint(8,60),rg.randint(0,10),rg.randint(-50,50),rg.randint(-50,50),rg.randint(4,24),rg.randint(0,6)]
    lo=[0,-80,-80,4,0,-60,-60,2,0]; hi=[60,80,80,100,40,60,60,40,14]; t0=time.time(); B=(-1e9,None)
    while time.time()-t0<secs:
        c=max(((f(p),p) for p in (new() for _ in range(60))),key=lambda q:q[0]); t1=time.time(); per=max(6,secs/2.2)
        while time.time()-t1<per and time.time()-t0<secs:
            u=(time.time()-t1)/per; tt=200*(1-u)**2+4; p=list(c[1])
            for _ in range(rg.choice([1,1,2])): i=rg.randrange(9); p[i]=max(lo[i],min(hi[i],p[i]+round(rg.gauss(0,rg.choice([1,3,12])))))
            v=f(p)
            if v>=c[0] or rg.random()<math.exp((v-c[0])/tt): c=(v,p)
            if v>B[0]: B=(v,p)
    return B,b0
def jb(a): b,T,sd,secs=a; return solve(wb(b),T,sd,secs)
