# h1.py seed secs states wanted_hits pball : like s1 but every plan must have direct ball hits
from sr import *
sd=int(sys.argv[1]); sec=float(sys.argv[2]); S=sys.argv[3].split(); C.c_int.in_dll(AL,'WANTH').value=int(sys.argv[4]); C.c_int.in_dll(AL,'PBALL').value=int(sys.argv[5]); d='poolh%s'%sys.argv[4]; os.makedirs(d,exist_ok=True); rg=random.Random(sd); t0=time.time(); k=sd*100000; W={}
for n in S: w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; W[n]=w
while time.time()-t0<sec:
    k+=1; P=sorted((f for n in S for f in glob.glob(d+'/*_%s_*.p'%n)))[:30]
    if len(P)<10 or rg.random()<.5:
        n=rg.choice(S); L=sorted((anneal(W[n],None,rg.randint(3,6),0,1.5,k*10+i,500) for i in range(5)),key=lambda r:-r[0]); r=anneal(W[n],L[0][1],3,L[0][2],4,k+7,200); why='new'
    else:
        f=P[min(len(P)-1,int(rg.expovariate(.15)))]; n=f.split('_')[1]; o=pickle.load(open(f,'rb')); r=anneal(W[n],o[1],3,o[2],5,k,rg.choice([30,100,250])); why='pol'
        if r[0]<=o[0]+1: continue
    pickle.dump(r,open(d+'/%05d_%s_%d.p'%(9999-r[0],n,k),'wb')); print(round(time.time()-t0),n,why,round(r[0]),len(r[1]),r[4],flush=True)
