# s6.py seed secs : polish pool4 plans with the picture itself -> pool6/
import sys; import sr2; sys.modules['sr']=sr2
import s3; from s3 import *; from sr2 import *; import glob
def vq(z,y,pt):
    M=scene(z)
    if M is None: return 0
    e=tuple(a_-b_ for a_,b_ in zip(z.c.eye,z.c.vel)); a=[math.atan2(m['pos'][0]-e[0],m['pos'][2]-e[2]) for m in M]; k=min(range(3),key=lambda i:abs((a[i]-y+math.pi)%(2*math.pi)-math.pi)); s,m=compose('cave',z.c.blk,[M[k]]+[M[j] for j in range(3) if j!=k],e); f=lambda y,p:smt(fast(s,e,at_of(e,y,p),m))
    q=(f(y,pt),y,pt)
    if q[0]<5700: return q[0]
    for st in (.03,.015,.0075):
        while 1:
            c=max((f(q[1]+i*st,q[2]+j*st),q[1]+i*st,q[2]+j*st) for i,j in ((1,0),(-1,0),(0,1),(0,-1)))
            if c[0]>q[0]: q=c
            else: break
    return q[0]
def cb2(p,y,pt): t=time.time(); z=W3.from_address(p); r=vq(z,y,pt); NC[0]+=1; NC[1]+=time.time()-t; return float(r-6300 if r else -2000)
KEEP=CT_(cb2)
if __name__=='__main__':
    # s9.py seed secs start : polish plans of one start only
    s3.SM=1; sd,secs,n=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999; vl=lambda f:int(os.path.basename(f).split('_')[0]); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; CB0=CT_()
    while time.time()-t0<secs:
        k+=1; P=sorted(glob.glob('pool6/*_%s_*.p'%n),reverse=True); u=rg.random(); top=vl(P[0]) if P else 0
        if u<(.6 if top<6000 else .25):
            AL.setcb(CB0)
            if u<.12 or not P: A=sorted((anneal(w,None,rg.randint(2,5),0,1.5,k+q*7,500) for q in range(6)),key=lambda r:-r[0]); q=anneal(w,A[0][1],3,A[0][2],5,k,150); why='new'
            else: o=pickle.load(open(P[min(len(P)-1,int(rg.expovariate(.3)))],'rb')); q=anneal(w,o[1],3,o[2],8,k,rg.choice([60,150,400])); why='guess'
            v=0; a,d,T=q[1],q[2],40
        else: f=P[min(len(P)-1,int(rg.expovariate(.4)))]; o=pickle.load(open(f,'rb')); v=vl(f); a,d,T,why=o[1],o[2],rg.choice([12,30,70]),'pic'
        AL.setcb(KEEP); r=anneal(w,a,3,d,rg.choice([10,20]),k,T); L,z=steps(w,r[1],r[2],r[3])
        if r[0]<-1800: continue
        geo(z); b=val(z,C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value,True)
        if b[0]<=v or b[0]<5700: continue
        pickle.dump((r[0],r[1],r[2],r[3],b,z.nrand),open('pool6/%05d_%s_%d.p'%(b[0],n,k),'wb')); print(round(time.time()-t0),why,v,n,round(b[0]),'rand',z.nrand,len(r[1]),flush=True)
