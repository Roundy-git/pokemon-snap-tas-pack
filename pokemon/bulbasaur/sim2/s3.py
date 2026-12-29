# s3.py seed secs states pool pball : like s2, but keeps the pool spread over the start states
from sr import *
if __name__=='__main__':
    sd=int(sys.argv[1]); sec=float(sys.argv[2]); S=sys.argv[3].split(); PD=sys.argv[4]; C.c_int.in_dll(AL,'PBALL').value=int(sys.argv[5]); C.c_int.in_dll(AL,'KIND').value=int(sys.argv[6]) if len(sys.argv)>6 else 0; C.c_int.in_dll(AL,'MINT').value=int(os.environ.get('MINT','30')); os.makedirs(PD,exist_ok=True); rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999; W={}
    for n in S: w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; W[n]=w
    sc=lambda f:int(os.path.basename(f).split('_')[0]); best={}
    while time.time()-t0<sec:
        k+=1; P=sorted(glob.glob(PD+'/*.p'),key=sc); c={}; Q=[]
        for f in P:
            n=f.split('_')[1]; c[n]=c.get(n,0)+1
            if c[n]<=4 and n in W: Q.append(f)
        f_=(time.time()-t0)/sec
        if len(Q)<16 or rg.random()<.7-.5*f_:
            AL.useex(0); n=rg.choice(S); L=sorted((anneal(W[n],None,rg.randint(2,7),0,.8,k*10+i,500) for i in range(6)),key=lambda r:-r[0]); r=anneal(W[n],L[0][1],3,L[0][2],3,k+7,200); why='new'
            if r[0]<5600: continue
            AL.useex(1); r=anneal(W[n],r[1],3,r[2],5,k,120)
        else:
            f=Q[min(len(Q)-1,int(rg.expovariate(.10)))]; n=os.path.basename(f).split('_')[1]; o=pickle.load(open(f,'rb')); AL.useex(1); r=anneal(W[n],o[1],3,o[2],6,k,rg.choice([20,60,150])); why='pol'
            if r[0]<=o[0]+1: continue
        pickle.dump(r,open(PD+'/%05d_%s_%d.p'%(9999-r[0],n,k),'wb')); print(round(time.time()-t0),n,why,round(r[0]),len(r[1]),r[4],flush=True)
