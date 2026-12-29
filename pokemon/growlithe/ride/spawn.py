# spawn.py state pool outtag secs [y] : throws into one pool; R steps in flight change the random roll; saves states where a Growlithe came out
from op import *
import feedc as FC
SEED=0x80040F40
def stall(g,n,stop=None,nr=0,c=0):
    t=0; last=-99
    while t<n:
        b=[]
        if t-last>=17: b.append(('C_Left','C_Right')[c&1]); c+=1; last=t
        if t<nr: b.append('R')
        t+=max(g.step(' '.join(b)),0)
        if stop and stop(): return t
    return t
def play(g,L,tag='p'):
    w=FC.Wd(); w.c=cpy(g.z); ZE,i,note=FC.feed(g,w,L,tag+str(os.getpid()),40); return i==len(L) or note[-3:]
def work(a):
    s,i,tag,wid,secs=a; t0=time.time(); g=G('sw%d%s'%(wid,tag),secs+30); g.load(s); out=[]
    C0=cand(bytes(g.z),i,wid*1000+int(t0)%997,n=2,secs=8)
    for q in C0:
        if time.time()-t0>secs: break
        g.load(s); ok=play(g,q[2]); T='sw_%s%d'%(tag,wid); g.save(T); c0=len([1 for b in q[2] if b[0]&3])
        if ok is not True: out.append((False,'feed',ok,0)); continue
        # the throw itself: is the item flying as planned (checked by the outcome)
        for nr in range(0,34,2):
            if time.time()-t0>secs: break
            g.load(T); base=len(g.mons()); r=[0]
            def f(): r[0]=g.mons(); return len(r[0])>base
            t=stall(g,q[3]+22,f,nr,c0); ids=[m['id'] for m in r[0]]
            if len(ids)>base:
                n='%s_%d%d'%(tag,wid,len(out)); 
                if ids.count(58)==len(ids): g.save(n)
                out.append((ids.count(58)==len(ids),n,round(g.z.m,4),nr,len(q[2])+t,round(q[1]),round(g.last,3),ids))
            else: out.append((False,nr,round(g.z.m,4),round(q[1])))
    g.e.close(); return out
if __name__=='__main__':
    s,i,tag,secs=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4])
    with mp.Pool(4) as P: R=P.map(work,[(s,i,tag,w,secs) for w in range(4)])
    R=[o for r in R for o in r]; print(len(R),'no luck',sum(len(o)==4 for o in R))
    for o in sorted([o for o in R if len(o)>4 and o[0]],key=lambda o:o[4])[:12]: print(o)
