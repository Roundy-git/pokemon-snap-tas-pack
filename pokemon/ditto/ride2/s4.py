# s4.py seed secs : for every recorded start: balls, then apples (quick guess), then everything together (balls and apples may mix) -> pool4/
from sr2 import *; import glob
if __name__=='__main__':
    sd,secs=int(sys.argv[1]),float(sys.argv[2]); os.makedirs('pool4',exist_ok=True); rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999
    while time.time()-t0<secs:
        S=[f for f in glob.glob('sp/*.wb') if wb(open(f,'rb').read()).v[0].z>-1500 and all(v.st>=0 for v in wb(open(f,'rb').read()).v)]; done={}; best={}
        for f in glob.glob('pool4/*.p'): n='_'.join(os.path.basename(f).split('_')[1:3]); v=int(os.path.basename(f).split('_')[0]); done[n]=done.get(n,0)+1; best[n]=max(best.get(n,-9999),v)
        S=[f for f in S if done.get(os.path.basename(f)[:-3],0)<1] or sorted(S,key=lambda f:-best.get(os.path.basename(f)[:-3],0))[:max(3,len(S)//4)]
        f=rg.choice(S); n=os.path.basename(f)[:-3]; w=wb(open(f,'rb').read()); w.nrand=0; O=[]
        for _ in range(3):
            k+=1; r=anneal(w,None,3,0,2,k,200,0,1); O.append(r)
        O.sort(key=lambda r:-r[0]); r=O[0]
        if r[0]<-3000: print(n,'no opening',round(r[0]),flush=True); open('pool4/-9999_%s_%d.p'%(n,k),'wb').write(pickle.dumps(r)); continue
        L,z=steps(w,r[1],0,r[3]); A=[]
        for _ in range(5): k+=1; A.append(anneal(z,None,rg.randint(3,6),0,1.5,k,500))
        A.sort(key=lambda r:-r[0]); q=anneal(z,A[0][1],3,A[0][2],4,k+7,150)
        a=list(r[1])+list(q[1]); b=list(a[len(r[1])]); 
        while r[3]>0 and b[6]+r[3]>240: break
        b[6]+=r[3]; a[len(r[1])]=tuple(b)
        x=anneal(w,a,3,q[2],8,k+9,100,2) if len(a)<=20 else (-9e9,)
        print(round(time.time()-t0),n,'balls',round(r[0]),'apples',round(q[0]),'together',round(x[0]),len(x[1]),flush=True)
        pickle.dump(x,open('pool4/%05d_%s_%d.p'%(6300+x[0],n,k),'wb'))
