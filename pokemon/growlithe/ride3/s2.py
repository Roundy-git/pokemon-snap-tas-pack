# s2.py seed mins : pool of apple plans over all openings
from s3 import *
import glob
sd,mins=int(sys.argv[1]),float(sys.argv[2]); os.makedirs('pool',exist_ok=True); rg=random.Random(sd+int(time.time())); S=(sys.argv[3] if len(sys.argv)>3 else 'd0').split(); W={}
for n in S: w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; W[n]=w
t0=time.time(); k=sd*100000+int(time.time())%9999*7
while time.time()-t0<mins*60:
    P=sorted((f for n in S for f in glob.glob('pool/*_%s_*.p'%n)),key=lambda f:int(os.path.basename(f).split('_')[0]))[:25]; k+=1
    if len(P)<12 or rg.random()<.3:
        n=rg.choice(S); L=[]
        for _ in range(8): k+=1; L.append(anneal(W[n],None,rg.randint(3,6),0,1.5,k,500))
        L.sort(key=lambda r:-r[0]); L=[anneal(W[n],r[1],3,r[2],4,k+7,200) for r in L[:3]]; L.sort(key=lambda r:-r[0]); r=anneal(W[n],L[0][1],3,L[0][2],8,k+9,80); why='new'
    else:
        f=P[min(len(P)-1,int(rg.expovariate(.2)))]; n=f.split('_')[1]; o=pickle.load(open(f,'rb')); r=anneal(W[n],o[1],3,o[2],14,k,rg.choice([20,60,150,300])); why='mut'; why2=os.path.basename(f)[:5]
    L,z=steps(W[n],*r[1:4])
    if z.nrand: continue
    a_=geo2(z); b=val(z,a_[1],a_[2],True)[0]; b=b-abs(r[0]+6600-b)*.0
    if why!='new' and b<=6600-int(why2)+.5: continue
    f='pool/%05d_%s_%d.p'%(6600-b,n,k); pickle.dump(r,open(f,'wb')); print(round(time.time()-t0),n,why,round(b),round(6600+r[0]),len(r[1]),flush=True)
