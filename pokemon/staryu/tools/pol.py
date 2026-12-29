from final3b import *
import glob,re
def one(a):
    D,b_,sp,n,iv,seed=a; rng=np.random.default_rng(seed); A={1:{},2:{}}; base=None
    for L2 in range(90,236,2):
        r=plan(D,n,iv,sp,b_,L2,extra1=2)
        if r is None or r[3][2]>235: continue
        E,s,phi,info=r; base=(E,s[2],phi); A[2][info[2]]=(s[1],info)
    if base is None or not A[2]: return None
    L0=next(iter(A[2]))
    for x in range(0,48):
        r=plan(D,n,iv,sp,b_,L0,extra1=x)
        if r: A[1][r[3][1]]=(r[1][0],r[3])
    if not A[1]: return None
    E,s3,phi=base; k1,k2=list(A[1]),list(A[2]); memo={}
    def ev(a,b,it=12):
        if (a,b,it) not in memo: memo[a,b,it]=best(E,[A[1][a][0],A[2][b][0],s3],it,rng=np.random.default_rng(1),main=2)
        return memo[a,b,it]
    C=[(rng.choice(k1),rng.choice(k2)) for _ in range(24)]; C.sort(key=lambda c:-ev(*c)[0]); out=[]
    for a,b in C[:3]:
        for _ in range(3):
            o=(a,b); b=max(k2 if _==0 else [k for k in k2 if abs(k-b)<8],key=lambda k:ev(a,k)[0]); a=max(k1,key=lambda k:ev(k,b)[0])
            if o==(a,b): break
        q=ev(a,b,60); inf={**{k:v for k,v in A[1][a][1].items() if k==1},2:b}; st_=[A[1][a][0],A[2][b][0],s3]
        out.append((q[0],b_,sp[0],sp[1],n,iv,b,phi,q[1],q[2],q[3][1],q[3][2][:,3].tolist(),[(x[6],round(x[7]),round(x[3]%6.283,2),round(x[5],1)) for x in st_],E,st_,inf,0))
    return max(out,key=lambda x:x[0])
if __name__=='__main__':
    tag=sys.argv[1]; D=pickle.load(open('D_%s.p'%tag,'rb')); T={}; secs=float(sys.argv[2]); t=time.time()
    for f in glob.glob('J_%s_*.p'%tag)+glob.glob('H_%s_*.p'%tag):
        for x in pickle.load(open(f,'rb')): T[x[4],x[5]]=max(T.get((x[4],x[5]),0),x[0])
    if len(sys.argv)>3:
        sp=getspot(5,.0814,0)
        with mp.Pool(4) as p: H=set(sum(p.map(ps3,[(D,sp,5,379,389,s+int(sys.argv[3]),14) for s in range(4)],1),[]))
        for n,iv in H: 
            if plan(D,n,iv,sp,5,100): T[n,iv]=9999
    P=sorted(T,key=lambda k:-T[k]); print(tag,len(P),'tracks',round(time.time()-t),flush=True); R=[]; sp=getspot(5,.0814,0)
    with mp.Pool(4) as p:
        for x in p.imap_unordered(one,[(D,5,sp,n,iv,i) for i,(n,iv) in enumerate(P)]):
            if x: R.append(x)
            if time.time()-t>secs: p.terminate(); break
    R.sort(key=lambda x:-x[0]); pickle.dump(R,open('K_%s_%s.p'%(tag,sys.argv[3] if len(sys.argv)>3 else '0'),'wb')); print(len(R),'done',round(time.time()-t))
    for x in R[:4]: print('%.0f n%d %s L2 %d phi%.2f view %.2f %.2f main%d clr%s'%(x[0],x[4],x[5],x[6],x[7],x[8]%6.283,x[9],x[10]+1,x[11]),x[12],x[15],flush=True)
