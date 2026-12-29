# s1.py seed secs state.. : quick search from saved real states
from sr import *
if __name__=='__main__':
    sd=int(sys.argv[1]); sec=float(sys.argv[2]); S=sys.argv[3].split(); os.makedirs('pool',exist_ok=True); rg=random.Random(sd); t0=time.time(); k=sd*100000; W={}
    for n in S:
        w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; W[n]=w
    while time.time()-t0<sec:
        k+=1; P=sorted((f for n in S for f in glob.glob('pool/*_%s_*.p'%n)))[:30]
        if len(P)<10 or rg.random()<.5:
            n=rg.choice(S); L=sorted((anneal(W[n],None,rg.randint(3,6),0,1.2,k*10+i,500) for i in range(5)),key=lambda r:-r[0]); r=anneal(W[n],L[0][1],3,L[0][2],4,k+7,200); why='new'
        else:
            f=P[min(len(P)-1,int(rg.expovariate(.15)))]; n=f.split('_')[1]; o=pickle.load(open(f,'rb')); r=anneal(W[n],o[1],3,o[2],5,k,rg.choice([30,100,250])); why='pol'
            if r[0]<=o[0]+1: continue
        pickle.dump(r,open('pool/%05d_%s_%d.p'%(9999-r[0],n,k),'wb')); print(round(time.time()-t0),n,why,round(r[0]),len(r[1]),r[4],flush=True)
