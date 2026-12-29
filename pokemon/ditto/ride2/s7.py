# s7.py seed secs : fresh apple plans from the balls of good plans
from sr2 import *; import glob
if __name__=='__main__':
    sd,secs=int(sys.argv[1]),float(sys.argv[2]); rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999
    while time.time()-t0<secs:
        B={}
        for f in glob.glob('pool4/*.p'):
            q=os.path.basename(f)[:-2].split('_'); v=int(q[0]); n='_'.join(q[1:3])
            if v>5200: B[n]=max(B.get(n,(0,)),(v,f))
        L=sorted(B.items(),key=lambda x:-x[1][0])[:12]; n,(v,f)=L[min(len(L)-1,int(rg.expovariate(.2)))]
        fs=sorted(glob.glob('pool4/*_%s_*.p'%n),reverse=True)[:6]; a=pickle.load(open(rg.choice(fs),'rb'))[1]; w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0
        b=[i for i,x in enumerate(a) if x[4]==0x4000]; m=b[min(2,len(b)-1)]+1
        if m>5: continue
        _,z=steps(w,a[:m],0,0); A=[]
        for _ in range(8): k+=1; A.append(anneal(z,None,rg.randint(3,6),0,1.3,k,500))
        A.sort(key=lambda r:-r[0]); A=[anneal(z,r[1],3,r[2],3,k+7+i,200) for i,r in enumerate(A[:3])]; A.sort(key=lambda r:-r[0]); q=anneal(z,A[0][1],3,A[0][2],6,k+20,80); g1=q[0]; q=anneal(w,list(a[:m])+q[1],3,q[2],8,k+21,60,2)
        f='pool4/%05d_%s_%d.p'%(6300+q[0],n,k); pickle.dump(q,open(f,'wb')); print(round(time.time()-t0),n,m,round(6300+g1),round(6300+q[0]),len(q[1]),flush=True)
