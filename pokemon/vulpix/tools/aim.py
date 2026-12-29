from g import *
import random
def wpos(blk,p): return (p[0]+OFFW[blk][0],p[1],p[2]+OFFW[blk][1])
def flight(z,kind,sph=()):
    """throw from z (state right after the step that threw). -> list of (x,y,z world, event), item"""
    it=co.throw(z,kind); P=co.flight(z.blk,it,[(s[0]-OFFW[z.blk][0],s[1],s[2]-OFFW[z.blk][1],s[3]) for s in sph],n=500); return P,it
def firsthit(P): i=np.nonzero(P[:,3])[0]; return int(i[0]) if len(i) else len(P)-1
def aimfor(z,tgt,ns,hold=0x10,which='rest',btn=0x8000,maxs=70,its=140,seed=0,pit=None):
    """best (err,n,x,y) : stick (x,y) for n steps then throw, item ends (or first lands) at tgt=(x,z)"""
    rg=random.Random(seed); B=[]
    def tr(n,x,y):
        q=cpy(z)
        for _ in range(n): co.step(q,hold,int(x),int(y))
        k=co.step(q,hold|btn,int(x),int(y))
        if k not in(0xA3,0xA2): return 9e9,None
        P,it=flight(q,k)
        if it.state==0 and which=='rest': return 9e8,None
        p=wpos(q.blk,P[-1] if which=='rest' else P[firsthit(P)]); return math.hypot(p[0]-tgt[0],p[2]-tgt[1]),(len(P),firsthit(P),p)
    for n in ns:
        c=min(((tr(n,x,y),x,y) for x in range(-maxs,maxs+1,maxs//4) for y in range(-maxs,maxs+1,maxs//4)),key=lambda a:a[0][0]); s=maxs/5
        b=c
        for i in range(its):
            x=max(-maxs,min(maxs,round(b[1]+rg.gauss(0,s)))); y=max(-maxs,min(maxs,round(b[2]+rg.gauss(0,s)))); t=tr(n,x,y)
            if t[0]<b[0][0]: b=(t,x,y)
            s=max(1,s*.97)
        B.append((b[0][0],n,b[1],b[2],b[0][1]))
    return sorted(B,key=lambda a:a[0])
