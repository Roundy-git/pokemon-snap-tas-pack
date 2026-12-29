# branch.py FROM TAG secs seed : from a saved ride state, many variants of the next throw IN THE GAME; for each the rest is scored from the true state
from live import *; import tune as TU
FR,tag,secs,seed=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); v=pickle.load(open('/tmp/%s.p'%FR,'rb')); b=open('/tmp/%s.wb'%FR,'rb').read(); R=[tuple(a) for a in v[1][1:]]; a=R[0]; R[0]=a[:6]+(max(0,a[6]-v[4]),); bt=v[2]; rg=random.Random(seed); t0=time.time()
g=G('b%s%d'%(tag,seed),3000); g.load(FR); g.save(tag+'%d_c'%seed); best=0; tried=set(); n=0
def ev(b_,acts,bt_):
    TU.w=W3.from_buffer_copy(b_); TU.w.nrand=0; return en_(acts,bt_)
def en_(acts,bt_): return TU.en(acts,0,bt_,0,0,0,(-4,-2,0,2,4,8))
while time.time()-t0<secs:
    x=[list(q) for q in R]
    if n or seed%4:
        for _ in range(rg.choice([1,2])):
            i=rg.choice([1,2,2,3,3,6]); x[0][i]+=rg.choice([-3,-2,-1,1,2,3])
        x[0][1]=max(8,x[0][1]); x[0][6]=max(0,x[0][6]); x[0][2]=max(-80,min(80,x[0][2])); x[0][3]=max(-80,min(80,x[0][3]))
    x=[tuple(q) for q in x]
    if x[0] in tried: n+=1; continue
    tried.add(x[0]); n+=1; p=TU.tune(b,x,bt,2.5,seed*1000+n) if 0 else None
    s=ev(b,x,bt)
    if s[0]<5250: continue
    L,_=lst(wb(b),x[:1],[]); tl=8
    if len(x)>1: z_=wb(bytes(_)); z_.nrand=0; L2,_=lst(z_,x[1:2],[]); tl=min(8,([k for k,u in enumerate(L2) if u!=(0,0,0)]+[8])[0])
    L=L+[(0,0,0)]*tl; g.load(tag+'%d_c'%seed); ZE,i,note=feed(g,wb(b),L,'b%s%d'%(tag,seed))
    if i<len(L): print('no',x[0],flush=True); continue
    b2=sync(bytes(ZE[len(L)]),g); r=[tuple(q) for q in x[1:]]
    if r: r[0]=r[0][:6]+(max(0,r[0][6]-tl),)
    q=TU.tune(b2,r,s[2],14,seed*1000+n,12) if r else (ev(b2,[],max(22,s[2]-tl))[5:6] or (0,))+([],max(22,s[2]-tl),ev(b2,[],max(22,s[2]-tl))[0])
    print('%4ds'%(time.time()-t0),x[0],'sim',s[5],'-> game',q[0],round(q[3]),flush=True)
    if q[3]>best:
        best=q[3]; nm='%s_%05d_%d_%d'%(tag,q[0],seed,n); g.save(nm); open('/tmp/%s.wb'%nm,'wb').write(b2); pickle.dump((q[0],[x[0]]+[(c[:6]+(c[6]+tl,)) if k==0 else c for k,c in enumerate(q[1])],q[2],list(v[3])+[x[0]],tl),open('/tmp/%s.p'%nm,'wb'))
g.e.close(); print('done',n,round(best))
