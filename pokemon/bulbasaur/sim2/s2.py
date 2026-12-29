# s2.py seed secs states [pball] : quick search, then near exact polishing -> pool2 (named by near exact score)
from sr import *
if __name__=='__main__':
    sd=int(sys.argv[1]); sec=float(sys.argv[2]); S=sys.argv[3].split(); C.c_int.in_dll(AL,'PBALL').value=int(sys.argv[4]) if len(sys.argv)>4 else 15; os.makedirs('pool2',exist_ok=True); rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999; W={}
    for n in S: w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; W[n]=w
    sc=lambda f:int(os.path.basename(f).split('_')[0])
    while time.time()-t0<sec:
        k+=1; P=sorted((f for n in S for f in glob.glob('pool2/*_%s_*.p'%n)),key=sc)[:40]
        if len(P)<12 or rg.random()<.45:
            AL.useex(0); n=rg.choice(S); L=sorted((anneal(W[n],None,rg.randint(2,6),0,.8,k*10+i,500) for i in range(6)),key=lambda r:-r[0]); r=anneal(W[n],L[0][1],3,L[0][2],3,k+7,200); why='new'
            if r[0]<5750: continue
            AL.useex(1); r=anneal(W[n],r[1],3,r[2],5,k,120)
        else:
            f=P[min(len(P)-1,int(rg.expovariate(.12)))]; n=os.path.basename(f).split('_')[1]; o=pickle.load(open(f,'rb')); AL.useex(1); r=anneal(W[n],o[1],3,o[2],6,k,rg.choice([20,60,150])); why='pol'
            if r[0]<=o[0]+1: continue
        pickle.dump(r,open('pool2/%05d_%s_%d.p'%(9999-r[0],n,k),'wb')); print(round(time.time()-t0),n,why,round(r[0]),len(r[1]),r[4],flush=True)
