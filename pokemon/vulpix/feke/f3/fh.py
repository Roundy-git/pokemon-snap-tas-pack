# fw.py world seed mins tag : work.py's pool search, new starts aimed at Feke's setup (bonus fades out)
from rl2 import *
wf,seed,mins,TG=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; NN=eval(os.environ.get('NN','(2,5)')); C.c_float.in_dll(AL,'QMIN').value=float(os.environ.get('QMIN','3.2')); C.c_float.in_dll(AL,'QMAX').value=float(os.environ.get('QMAX','3.36')); F_=C.c_float.in_dll(AL,'FEK'); K_=C.c_float.in_dll(AL,'FARK')
w=ldw(wf); w.nrand=0; rg=random.Random(seed*7+int(time.time())); t0=time.time(); k=seed*1000000; best=0; NF=0
def A_(st,per,T,n=4,real_=1,w_=None,f=0,kf=0):
    global k
    k+=1; F_.value=f; K_.value=kf; on(bool(real_)); r=anneal(w if w_ is None else w_,n,st,per,k,T); on(False); F_.value=K_.value=0; return r
def put(r,why):
    global best,NF
    B=judge(w,r,(0,))
    if not B[0] or not('EAT' in B[3] and ('FALL' in B[3] or 'LIE' in B[3])): return 0
    NF+=1; d=B[3][B[3].index('| ')+2:]; fe=('EAT' in d)+(('FALL' in d or 'LIE' in d)); pickle.dump((B[0],r[1],B[1],r[0]),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,B[0],seed,NF),'wb'))
    if B[0]>best: best=B[0]; print('%4ds'%(time.time()-t0),TG,seed,why,B[0],'n',len(r[1]),B[3][B[3].index('main'):],sd(B[2][3]),flush=True)
    return B[0]
top=lambda n:sorted(glob.glob('/srv/v/pool/%s_*.p'%TG),reverse=True)[:n]
while time.time()-t0<mins*60-25:
    P=top(40); x=rg.random(); fk=200
    if len(P)>=8 and x<.35:
        f=P[min(len(P)-1,int(rg.expovariate(1/8.)))]; o=pickle.load(open(f,'rb')); a=[tuple(q_) for q_ in o[1]]; m=max(1,len(a)-rg.choice([1,1,2,2,3])); w2=cpw(w)
        for q_ in a[:m]: AL.doact(co.c,C.byref(w2),C.byref(Act(*q_)))
        L=[A_(None,1.2,250,rg.randint(1,3),0,w2,300,2) for _ in range(8)]; L.sort(key=lambda r:-r[0]); L=[A_(r[1],3,100,4,1,w2,fk) for r in L[:3]]; L.sort(key=lambda r:-r[0]); r=A_(L[0][1],7,50,4,1,w2,200); put((r[0],a[:m]+r[1],r[2],r[3]),'tail of %d'%o[0])
    elif len(P)<8 or x<.6:
        L=[A_(None,1.6,300,rg.randint(*NN),0,None,400,3) for _ in range(10)]; L.sort(key=lambda r:-r[0]); L=[A_(r[1],4,110,4,1,None,200,1) for r in L[:4]]; L.sort(key=lambda r:-r[0]); put(A_(L[0][1],8,50,4,1,None,fk),'new')
    else:
        f=P[min(len(P)-1,int(rg.expovariate(1/7.)))]; o=pickle.load(open(f,'rb')); put(A_(o[1],rg.choice([8,14]),rg.choice([20,40,80]),4,1,None,200),'from %d'%o[0])
print(TG,seed,'done',best)
