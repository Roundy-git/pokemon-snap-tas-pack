from g import *
class Wd: pass
def cpw(w): z=Wd(); z.c=cpy(w.c); return z
def wstep(z,b,x,y): return co.step(z.c,b,x,y)
from bn_ import bn
TOL=[2e-4]
def close(a,b): q=TOL[0]; return abs(a.pitch-b.pitch)<q and abs(a.ax-b.ax)<q and abs(a.ay-b.ay)<q and abs(a.yaw-b.yaw)<q and a.thr==b.thr and a.zoom==b.zoom and max(abs(p-q_) for p,q_ in zip(a.eye,b.eye))<.05 and max(abs(p-q_) for p,q_ in zip(a.at,b.at))<.01
def ioff(g,ZE,k,j): return 0
def feed(g,w,L,tag,secs=100,pr=1):
    """returns list of simulator worlds' last state, number of steps done, notes"""
    ZE=[cpw(w)]; 
    for u in L: z=cpw(ZE[-1]); wstep(z,*u); ZE.append(z)
    i=0; sn=[]; t0=time.time(); note=[]; alt={}; N=len(L); fr=0; ins=[]; pn=0; OF={}
    nxt=lambda i:L[i] if i<N else (0x2000,0,0)
    while i<N and time.time()-t0<secs:
        c=[nxt(i)]
        for k in (1,2):
            if nxt(i+k)!=c[0] : c.append(nxt(i+k)); break
        if i and L[i-1]!=c[0]: c.append(L[i-1])
        c=list(dict.fromkeys(c)); a=alt.get(fr,0)
        if len(c)>1 or a: 
            p='/tmp/tk_%s_%d.State'%(tag,fr%12); g.e.save(p); sn.append((fr,i,p,len(g.inp),cpy(g.z),g.up,len(c))); sn=sn[-12:]
        if a>=len(c): ok=False
        else:
            u=c[a]; pool=g.up; n=g.step(bn(u[0]),u[1],u[2]); ok=True
            i2=i+n
            if n>2 or n>1 and pn: ok=False
            elif i2<=N and g.last<.02 or i2>N: 
                ok=i2<=N and close(g.z,ZE[i2].c)
                if not ok:
                    for h in g.H:
                        k=i2+h.t-g.z.t
                        if i<=k<=N and k-i<=2 and close(h,ZE[k].c): g.z=h; g.Hz=h; n=k-i; i2=k; ok=not(n>1 and pn); break
            elif g.last>=.02: note.append((i,'half',round(g.last,2)))
            if ok and n==1:
                for j in (i2-3,i2-4,i2-5,i2-6,i2-7,i2-8):
                    if 0<=j<N and L[j][0]&0xC000 and not L[j][0]&0x2000: OF.setdefault(j,{})[i2]=ioff(g,ZE,i2,j)
                j=max([x for x in OF if x>=N-9],default=-1) if i2==N else i2-8
                if 0<=j<N and j in OF and len(OF[j])>2:
                    q=[OF[j][a] for a in OF[j] if a>=min(j+4,N-2)]
                    if q.count(0)*2<len(q):
                        note.append((j,'throw',q)); ok=False
                        while len(sn)>1 and sn[-1][1]>j+1: sn.pop()
            if ok: i=i2; fr+=1; pn=n; continue
        # back
        while sn:
            f_,i_,p,li,z_,up,nc=sn.pop(); al=alt.get(f_,0)+1
            for k in [k for k in alt if k>f_]: del alt[k]
            if al<nc: alt[f_]=al; break
        else: return ZE,i,note+['stuck at %d'%i]
        g.e.load(p); g.e.c={}; del g.inp[li:]; g.z=cpy(z_); g.up=up; g.up2=up; fr=f_; i=i_; pn=0; note.append(('back',i_,al))
    return ZE,i,note
