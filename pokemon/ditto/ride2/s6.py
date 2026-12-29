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
    s3.SM=1; sd,secs=int(sys.argv[1]),float(sys.argv[2]); os.makedirs('pool6',exist_ok=True); rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999; AL.setcb(KEEP); nm=lambda f:'_'.join(os.path.basename(f).split('_')[1:3]); vl=lambda f:int(os.path.basename(f).split('_')[0])
    while time.time()-t0<secs:
        k+=1; B={}
        for f in glob.glob('pool6/*.p'): B.setdefault(nm(f),[]).append((vl(f),f))
        P=sorted((x for l in B.values() for x in sorted(l,reverse=True)[:3]),reverse=True)
        c={}
        for f in glob.glob('pool4/*.p'):
            if vl(f)>5650: c.setdefault(nm(f),[]).append((vl(f),f))
        Q=sorted((x for l in c.values() for x in sorted(l,reverse=True)[:2]),reverse=True)
        if len(P)>=4 and rg.random()<.7: v,f=P[min(len(P)-1,int(rg.expovariate(.3)))]
        else: v,f=Q[min(len(Q)-1,int(rg.expovariate(.3)))]
        n=nm(f); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0
        r=anneal(w,o[1],3,o[2],20,k,rg.choice([15,40,90]),2); L,z=steps(w,r[1],r[2],r[3])
        if r[0]<-1800: continue
        geo(z); b=val(z,C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value,True); 
        if f.startswith('pool6') and b[0]<=v: continue
        pickle.dump((r[0],r[1],r[2],r[3],b,z.nrand),open('pool6/%05d_%s_%d.p'%(b[0],n,k),'wb')); print(round(time.time()-t0),f[:12],n,round(b[0]),'rand',z.nrand,len(r[1]),NC[0],round(1000*NC[1]/max(1,NC[0]),1),'ms',flush=True)
