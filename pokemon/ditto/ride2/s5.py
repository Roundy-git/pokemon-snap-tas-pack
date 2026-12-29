# s5.py seed secs : keep improving pool4 plans, best two of every start
from sr2 import *; import glob
if __name__=='__main__':
    sd,secs=int(sys.argv[1]),float(sys.argv[2]); rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999
    while time.time()-t0<secs:
        B={}
        for f in glob.glob('pool4/*.p'):
            q=os.path.basename(f)[:-2].split('_'); v=int(q[0]); 
            if v>4500: B.setdefault('_'.join(q[1:3]),[]).append((v,f))
        P=sorted((x for l in B.values() for x in sorted(l,reverse=True)[:2]),reverse=True)[:50]
        v,f=P[min(len(P)-1,int(rg.expovariate(.09)))]; n='_'.join(os.path.basename(f).split('_')[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; k+=1; a=o[1]; u=rg.random()
        if u<.4:
            b=[i for i,x in enumerate(a) if x[4]==0x4000]; m=b[-1]+1; L,z=steps(w,a[:m],0,0)
            A=[]
            for _ in range(4): k+=1; A.append(anneal(z,None,rg.randint(3,6),0,1.5,k,500))
            A.sort(key=lambda r:-r[0]); q=anneal(z,A[0][1],3,A[0][2],6,k+7,150); q=anneal(w,list(a[:m])+q[1],3,q[2],8,k+8,60,2); why='apples'
        else: q=anneal(w,a,3,o[2],rg.choice([6,12]),k,rg.choice([30,100,250,500]),2); why='mix'
        if 6300+q[0]<=v+(0 if why=='mix' else -400): continue
        pickle.dump(q,open('pool4/%05d_%s_%d.p'%(6300+q[0],n,k),'wb')); print(round(time.time()-t0),n,why,v,round(6300+q[0]),len(q[1]),flush=True)
