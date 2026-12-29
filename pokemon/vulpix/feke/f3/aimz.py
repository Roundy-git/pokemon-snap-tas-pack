import os
# aimz.py world file idx seed secs out : from the last throw to the photo with the real camera. inputs per step
from rl2 import *
def seqz(p):
    """p: n1,x1,y1 (look), n2 rest, then Z held: zx1,zy1,m1, zx2,zy2,m2, rest m3, then A"""
    n1,x1,y1,n2,a,b,m1,c,d,m2,m3=p
    ramp=lambda x,y,n,k=4:[(int(x*min(1,(i+1)/k,(n-i)/k)),int(y*min(1,(i+1)/k,(n-i)/k))) for i in range(n)]
    S=[(0,0,0)]*2+[(0,*q) for q in ramp(x1,y1,n1)]+[(0,0,0)]*n2; Z=ramp(a,b,m1)+ramp(c,d,m2); Z+=[(0,0)]*max(m3,12-len(Z)); S+=[(0x2000,*q) for q in Z]+[(0xA000,0,0)]
    if TF: S=S[:-1][:TF]+[(0x2000,0,0)]*max(0,TF+2-len(S[:-1][:TF]))+[(0xA000,0,0)]
    return S
TF=int(os.environ.get('TF','0'))  # step whose picture the game really shows
def runz(z0,S):
    if TF:
        z=cpw(z0)
        for u in S[:TF]: wstep(z,*u)
        z.pp=z; return z,1
    z=cpw(z0); r=0; p=z; pp=z
    for u in S: pp=p; p=cpw(z); r=wstep(z,*u)
    p.pp=pp; return p,r   # the photo shows the step before the press
def rob(z,exact=False):
    # worst of small aim errors: the main one must stay in the middle
    s,m=scene(z,exact); e=z.c.eye[:]; at=z.c.at[:]; y,pt=angles(e,at); r_=.003 if TF else .007; from_=[(0,0),(r_,0),(-r_,0),(0,r_),(0,-r_)]; q=[fast(s,e,at_of(e,y+a,pt+b),m).total for a,b in from_]; return (.8*q[0]+.2*min(q) if TF else .5*q[0]+.5*min(q)),q
def sc(z,exact=False):
    s,m=scene(z,exact); return fast(s,z.c.eye[:],z.c.at[:],m)
if __name__=='__main__':
    wf,f,idx,seed,secs,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; w=ldw(wf) if not wf.endswith('.wb') else (lambda z,b:(C.memmove(C.byref(z),b,C.sizeof(z)),z)[1])(W3(),open(wf,'rb').read()); w.nrand=0; rg=random.Random(seed); o=pickle.load(open(f,'rb')); o=o[idx] if isinstance(o,list) else o
    z0=cpw(w)
    for a in o[1]: AL.doact(co.c,C.byref(z0),C.byref(Act(*a)))
    zt=replay(w,o[1],o[2]); b=shot(zt); bt=o[2]; print('target',b[0],b[1],b[2],'bt',bt)
    HI=[0]
    def val(p):
        S=seqz(p)
        if len(S)<14: return -9e9,None
        z,r=runz(z0,S)
        if not r or z.c.blk!=3: return -9e9,None
        e=z.c.eye; at=z.c.at; y,pt=angles(e[:],at[:]); d=abs((y-b[1]+math.pi)%(2*math.pi)-math.pi)+abs(pt-b[2]); 
        if d>.12: return 3000-3000*d-60*max(0,abs(len(S)-bt)-3),z
        q=sc(z).total-60*max(0,abs(len(S)-bt)-4)
        if q>3500 and q>HI[0]-150:
            q2=sc(z.pp).total; HI[0]=max(HI[0],min(q,q2)); q=min(q,q2)
            if q>HI[0]-60: q=rob(z)[0] if TF else .5*rob(z)[0]+.5*rob(z.pp)[0]
            else: q-=40
        elif q>3500: q-=80
        return (q if q>2500 else 2500-60*max(0,abs(len(S)-bt)-3)),z
    n0=max(6,(bt-30)//2)
    def new(): return [rg.choice([0,0,rg.randint(4,20)]),rg.randint(-80,80),rg.randint(-80,80),rg.choice([0,0,rg.randint(0,20)]),rg.randint(-80,80),rg.randint(-80,80),rg.randint(6,24),rg.randint(-30,30),rg.randint(-30,30),rg.choice([0,5,8]),rg.randint(2,4)]
    t0=time.time(); best=(-9e9,None); 
    while time.time()-t0<secs:
        c=max(((val(p)[0],p) for p in (new() for _ in range(30))),key=lambda q:q[0]); t1=time.time(); per=min(12,secs/3)
        while time.time()-t1<per:
            f_=(time.time()-t1)/per; HI[0]=0 if f_<.02 else HI[0]; T=150*(1-f_)**2+3; p=list(c[1])
            for _ in range(rg.choice([1,1,2])):
                i=rg.randrange(11); s=rg.choice([1,3,10])
                if i in(0,3,6,9,10): p[i]=max(2 if i==10 else 0,p[i]+rg.choice([-3,-2,-1,1,2,3]))
                else: p[i]=max(-80,min(80,p[i]+round(rg.gauss(0,s))))
            v=val(p)[0]
            if v>=c[0] or rg.random()<math.exp((v-c[0])/T): c=(v,p)
            if v>best[0]: best=(v,p)
    S=seqz(best[1]); z,_=runz(z0,S); r=sc(z,False); print(seed,'best',best,'len',len(S),sd(r),rob(z)); pickle.dump(dict(acts=o[1],S=S,p=best[1],v=best[0],world=wf),open(out,'wb'))
