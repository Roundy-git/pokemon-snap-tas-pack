from bot import *
from cs import *
M=0x80366BA4
def getC(e):
    bl=e.w(M+8); c=CC(); c.blk=e.w(bl); c.m=e.rf(M); c.ms=e.rf(M+0x24); c.sm=e.rf(M+0x28)
    uv=e.w(bl+0x14); cp=e.w(bl+0x18); c.at=e.rf(uv+0x4c)
    for j in(0,1):
        d=e.w(cp+4*(j+1)); c.tl[j]=e.rf(d+0x74); a=e.w(d+0x6c)
        while a>>24==0x80:
            q=e.rd(a+4,2)
            if q[0] in(4,8):
                p=int(q[0]==8); c.t[2*j+p]=e.rf(a+0xc); at=c.at-c.t[2*j+p]; ks=[k for k in SKEY if k[0]==c.blk and k[1]==j and k[2]==p]; i=min(range(len(ks)),key=lambda i:abs(ks[i][3]-at)); assert abs(ks[i][3]-at)<.01; c.ki[2*j+p]=i
            a=e.w(a)
        ev=sorted({k[3] for k in SKEY if k[0]==c.blk and k[1]==j}); c.ev[j]=sum(1 for x in ev if x<=c.at); nx=[x for x in ev if x>c.at][:1] or [100]; c.tl[j]=np.float32(c.tl[j])+np.float32(nx[0]-round(c.at+c.tl[j]))
    return c
SKEY=[]
for b_ in (3,4,5):
    K_,_=pickle.load(open('/srv/st/sk%d.p'%b_,'rb'))
    for (bb,j,pid,kind,*_r),(at,t,_v) in K_.items(): SKEY.append((b_,j,int(pid==8),int(round(at-t))))
X.psrch.argtypes=[ct.POINTER(CC)]+[ct.c_float]*4+[ct.c_int,ct.c_long,ct.c_int,ct.c_int,ct.c_int,ct.c_double,ct.c_double]+[ct.c_int]*5+[ct.POINTER(ct.c_int)]
X.hitj.argtypes=[ct.POINTER(CC),ct.c_int]
def psrch(c,sr0,sN,sR,spot,blk,n0,n1,pr=-1,maxiv=3,maxout=50,it=300000,seed=1,lat=.5):
    o=(ct.c_int*(10*maxout))(); n=X.psrch(c,sr0,sN,sR,lat,seed,it,blk,spot[1],spot[2],spot[0],2e-5,n0,n1,pr,maxiv,maxout,o)
    return [(o[10*i],[(o[10*i+2+2*q],o[10*i+3+2*q]) for q in range(o[10*i+1])]) for i in range(n)]
import multiprocessing as mp
def _ps(a):
    by,kw,seed,it=a; c=CC(); ct.memmove(ct.byref(c),by,len(by)); return psrch(c,*kw[0],seed=seed,it=it,**kw[1])
def psrchm(c,sr0,sN,sR,spot,blk,n0,n1,it=2000000,seeds=8,**k):
    by=ct.string_at(ct.byref(c),ct.sizeof(c))
    with mp.get_context('fork').Pool(4) as p: r=p.map(_ps,[(by,((sr0,sN,sR,spot,blk,n0,n1),k),s+1,it) for s in range(seeds)],1)
    return sum(r,[])
