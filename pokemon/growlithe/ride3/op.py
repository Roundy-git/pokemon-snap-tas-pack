from pool3 import *
WMAX=45
from bn_ import bn
import random,multiprocessing as mp
def cand(zb,i,sd,n=14,secs=6,thr0=True):
    """input lists that put a ball into pool i, from cart state zb (view ahead)"""
    rg=random.Random(sd); z0=St(); C.memmove(C.byref(z0),zb,C.sizeof(z0)); out=[]; t0=time.time(); x,zz=PL[i]
    def run(p):
        w,sx,sy,k,t,c=p; z=cpy(z0); L=[]
        def s(b,a=0,d=0): L.append((b,a,d)); return co.step(z,b,a,d)
        for _ in range(w): s(0)
        while z.thr>k+t+1: s(0)
        for j in range(k):
            m=min(1,(j+1)/5,(k-j)/4); s(0,round(sx*m),round(sy*m))
        if c: s(c)
        for _ in range(t): s(0)
        if z.di<0: return None
        r=s(0x4000)
        if r!=0xA2: return None
        it=co.throw(z,r); 
        for f in range(110):
            e=co.itstep(z.blk,it)
            if e: break
        if e!=1 or z.blk!=5: return 5000,L,z,f
        return math.hypot(it.pos[0]-x,it.pos[2]-zz)+(3000 if abs(it.pos[1]-312)>3 else 0),L,z,f
    while time.time()-t0<secs:
        p=None
        for _ in range(12):
            a=(rg.randint(0,WMAX),rg.randint(-65,65),rg.randint(-40,65),rg.randint(8,34),rg.randint(0,17),rg.choice((1,2,0))); r=run(a)
            if r and (p is None or r[0]<p[0]): p=(r[0],a,r)
        if p is None: continue
        for _ in range(60):
            a=list(p[1]); j=rg.randrange(5); a[j]+=rg.choice((-8,-3,-1,1,3,8)); a[0]=max(0,a[0]); a[3]=max(4,a[3]); a[4]=max(0,min(17,a[4])); a[1]=max(-68,min(68,a[1])); a[2]=max(-68,min(68,a[2])); r=run(a)
            if r and r[0]<=p[0]: p=(r[0],a,r)
            if p[0]<60: break
        if p[0]<120: out.append((len(p[2][1])+p[2][3],p[0],p[2][1],p[2][3],tuple(p[1])))
    out.sort(key=lambda o:o[0]); return out[:n]
if __name__=='__main__':
    g=G('op',300); g.load('p486'); t0=time.time()
    while 1:
        c=g.cart(); p=c['blk']+c['m']
        if p>5.25: break
        g.step('R')
    for _ in range(6): g.step('')
    g.save('q25'); print(p,g.last,len(g.inp),'t%.0f'%(time.time()-t0)); g.e.close()
    with mp.Pool(4) as P:
        for i,o in enumerate(P.starmap(cand,[(bytes(g.z),i,1) for i in range(3)])): print(i,len(o),[(q[0],round(q[1]),q[4]) for q in o[:5]])
