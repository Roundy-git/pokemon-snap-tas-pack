# gpol.py secs NTOP tag : small changes to the best plans, picked by the picture, judged by the game's own scorer -> pool3/
from syn import *; import glob
def one(a):
    b,n,r,secs,sd=a; rg=random.Random(sd); w=wb(b); t0=time.time(); o=[]; base=[list(x) for x in r[1]]; seen=set()
    while time.time()-t0<secs:
        A=[list(x) for x in base]; di=r[2]; bt=r[3]
        for _ in range(rg.choice([0,1,1,2,3])):
            i=rg.choice(range(len(A)))if rg.random()<.4 else len(A)-1-min(len(A)-1,int(rg.expovariate(1.2))); u=rg.random(); d=rg.choice([-3,-2,-1,1,2,3])
            if u<.35: A[i][2]=max(-80,min(80,A[i][2]+d))
            elif u<.7: A[i][3]=max(-80,min(80,A[i][3]+d))
            elif u<.85: A[i][1]=max(8,A[i][1]+rg.choice([-1,1]))
            else: A[i][6]=max(0,A[i][6]+rg.choice([-2,-1,1,2]))
        bt=bt+rg.choice([0,0,0,-4,-3,-2,-1,1,2,3,4]); k=str((A,di,bt))
        if k in seen: continue
        seen.add(k); L,z=steps(w,A,di,bt)
        if z.nrand or z.c.blk!=5 or not z.c.t&1: continue
        g=geo2(z); 
        if g[0]<5900: continue
        v=val(z,g[1],g[2],True)
        if v[0]<6170: continue
        o.append((v[0],n,[tuple(x) for x in A],di,bt,v,bytes(z))); base=A if v[0]>=6200 and rg.random()<.3 else base
    o.sort(key=lambda x:-x[0]); return o[:80]
if __name__=='__main__':
    secs=float(sys.argv[1]); NT=int(sys.argv[2]); os.makedirs('pool3',exist_ok=True); F=(sorted(glob.glob('pool3/*.p'))[-6:] if len(sys.argv)>3 else [])+sorted(glob.glob('pool2/*.p'))[-NT:]+sorted(glob.glob('pool/*.p'))[:NT]; rg=random.Random(time.time()); J=[]
    for s in range(8):
        f=F[s%len(F)] if len(sys.argv)>3 and s<6 else rg.choice(F); n=os.path.basename(f).split('_')[1]; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; J.append((bytes(w),n,pickle.load(open(f,'rb')),secs/2,rg.randrange(10**9)))
    with mp.Pool(4) as p: R=[x for q in p.imap_unordered(one,J) for x in q]
    R.sort(key=lambda x:-x[0]); R=R[:300]; print(len(R),'plans',R[0][0]); I=[];P=[]
    for x in R:
        z=wb(x[6]); e=tuple(z.c.eye)
        for i,j in ((0,0),(-1.2,0),(1.2,0),(0,1.2),(0,-1.2)): P.append(rec(z,e,at_of(e,x[5][1]+.008*i,x[5][2]+.012*j))); I.append(x)
    t=time.time(); Q=prun(P,n=4); print('scored',len(P),round(time.time()-t)); B={}
    for q,x in zip(Q,I): 
        k=str(x[1:5]); B[k]=max(B.get(k,(0,0)),(q['score'],-x[0]),key=lambda a:a[0]); x and None
    D={str(x[1:5]):x for x in R}; O=sorted(((s[0],k) for k,s in B.items()),reverse=True)
    for i,(s,k) in enumerate(O[:20]): x=D[k]; pickle.dump((0,x[2],x[3],x[4],x[5]),open('pool3/%05d_%s_%d.p'%(s,x[1],int(time.time())%10**6*100+i),'wb'))
    print([(s,D[k][1],D[k][0]) for s,k in O[:6]])
