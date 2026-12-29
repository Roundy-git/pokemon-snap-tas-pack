# beam search: bring V1 along a road of way points
from vs import *; import random
CB=dict(l=0x2,r=0x1,d=0x4,n=0)
def ldw(f):
    if f.endswith('.wb'): z=W3(); C.memmove(C.byref(z),open(f,'rb').read(),C.sizeof(z)); return z
    b,m,i,u=pickle.load(open(f,'rb')); z=St(); C.memmove(C.byref(z),b,C.sizeof(z)); return world(z,m,i)[0]
wx=lambda w,k:(w.v[k].x+OFFW[w.c.blk][0],w.v[k].z+OFFW[w.c.blk][1])
q=lambda w:w.c.blk+w.c.m
RT=[(1208,3788),(700,3250),(300,2850),(60,2500),(-100,2350),(-450,1950)]
def left(p,rt=RT):
    # remaining length along way points
    b=9e9
    L=[math.dist(rt[i],rt[i+1]) for i in range(len(rt)-1)]
    for i in range(len(rt)-1):
        a,c=rt[i],rt[i+1]; t=((p[0]-a[0])*(c[0]-a[0])+(p[1]-a[1])*(c[1]-a[1]))/L[i]**2; t=max(0,min(1,t)); d=math.hypot(p[0]-a[0]-t*(c[0]-a[0]),p[1]-a[1]-t*(c[1]-a[1])); v=1.3*d+(1-t)*L[i]+sum(L[i+1:]); b=min(b,v)
    return b
def run(w,acts,log=None):
    for (h,n,x,y) in acts:
        for i in range(n): wstep(w,h if not(h&0xC00F) or i==0 else h&~0xC00F,x,y)
        # buttons only on the first step
def act(rg,old=None):
    if old and rg.random()<.75:
        c,n,x,y,k,r=old; s=rg.choice([2,6,15]); return (c,max(14,int(n+rg.gauss(0,s/3))),max(-80,min(80,int(x+rg.gauss(0,s)))),max(-80,min(80,int(y+rg.gauss(0,s)))),k,r)
    return (rg.choice('nnnnnnlr'),rg.randint(24,60),rg.randint(-80,80),rg.randint(-80,80),0x8000,0)
def do(w,a):
    c,n,x,y,k,r=a; h=0x10 if r else 0
    if CB[c]: run(w,[(h|CB[c],1,0,0),(h,15,0,0)])
    run(w,[(h,n,x,y)]); 
    if w.c.thr>0: return 0
    r=wstep(w,h|k,x,y); wstep(w,h,0,0); return r in(0xA3,0xA2)
def look(w,n):
    z=cpw(w); run(z,[(0,n,0,0)]); return z
if __name__=='__main__':
    seed=int(sys.argv[1]); secs=float(sys.argv[2]); rg=random.Random(seed); w0=ldw(sys.argv[3]); D=int(sys.argv[4]); K=12; t0=time.time()
    beam=[(0,w0,[])]
    for d in range(D):
        C_=[]; te=t0+secs*(d+1)/D; loc={}
        while time.time()<te:
            for bi,(s,w,h) in enumerate(beam):
                if q(w)>3.05: continue
                a=act(rg,rg.choice(loc[bi])[1] if bi in loc else None); z=cpw(w)
                if not do(z,a): continue
                f=look(z,150); p=wx(f,0); e=left(p)-(0 if f.v[0].st in(APP,EAT) else -200)+ .25*(z.step-w0.step)
                l=loc.setdefault(bi,[]); l.append((e,a)); l.sort(key=lambda t:t[0]); del l[5:]
                C_.append((e,z,h+[a],p,q(z)))
            if len(C_)>4000: C_.sort(key=lambda t:t[0]); del C_[400:]
        C_.sort(key=lambda t:t[0]); beam=[]; cnt={}
        for c in C_:
            k=tuple(map(str,c[2][:-1])); 
            if cnt.get(k,0)>=3: continue
            cnt[k]=cnt.get(k,0)+1; beam.append(c[:3])
            if len(beam)==1: print(seed,d,round(c[0]),'V1',[round(v) for v in c[3]],'q %.2f'%c[4],c[2][-1],'step',c[1].step,flush=True)
            if len(beam)==K: break
    pickle.dump([(b[0],b[2]) for b in beam],open('lure_%d.p'%seed,'wb'))
