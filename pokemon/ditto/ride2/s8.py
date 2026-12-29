# s8.py seed secs : first look at every start not looked at yet (balls, then fresh apples), most promising first
from sr2 import *; import glob
def near(w): 
    p=[(v.x,v.z) for v in w.v]; of=OFFW[w.c.blk]; return sum(math.hypot(a[0]-b[0],a[1]-b[1]) for i,a in enumerate(p) for b in p[:i])
if __name__=='__main__':
    sd,secs=int(sys.argv[1]),float(sys.argv[2]); rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999; os.makedirs('seen8',exist_ok=True)
    while time.time()-t0<secs:
        S=[]
        for f in glob.glob('sp/*.wb'):
            n=os.path.basename(f)[:-3]; w=wb(open(f,'rb').read())
            if os.path.exists('seen8/'+n) or any(v.st<0 for v in w.v) or max(abs(v.z-w.v[0].z) for v in w.v)>1500: continue
            S.append((near(w),n))
        if not S: break
        S.sort(); d,n=rg.choice(S[:4]); open('seen8/'+n,'w').close(); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; O=[]
        for _ in range(5): k+=1; O.append(anneal(w,None,3,0,1.5,k,200,0,1))
        O.sort(key=lambda r:-r[0]); best=None
        for r in O[:2]:
            if r[0]<-3000: continue
            _,z=steps(w,r[1],0,r[3]); A=[]
            for _ in range(6): k+=1; A.append(anneal(z,None,rg.randint(3,6),0,1.2,k,500))
            A.sort(key=lambda r:-r[0]); A=[anneal(z,q[1],3,q[2],3,k+7+i,200) for i,q in enumerate(A[:2])]; A.sort(key=lambda r:-r[0]); q=A[0]; a=list(r[1])+list(q[1]); j=len(r[1]); b=list(a[j]); b[6]+=r[3]; a[j]=tuple(b); x=anneal(w,a,3,q[2],7,k+21,60,2)
            if best is None or x[0]>best[0]: best=x
        if best: pickle.dump(best,open('pool4/%05d_%s_%d.p'%(6300+best[0],n,k),'wb'))
        print(round(time.time()-t0),n,round(d),best and round(6300+best[0]),flush=True)
