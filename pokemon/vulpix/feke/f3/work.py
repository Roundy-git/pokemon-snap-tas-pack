# work.py world seed mins : new starts and polishing of a shared pool (pool/WORLD_*.p), exact picture score
from rl2 import *
wf,seed,mins=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); wn=wf[2:].split('.')[0]; QM=float(os.environ.get('QMIN','0')); C.c_float.in_dll(AL,'QMIN').value=QM; NN=eval(os.environ.get('NN','(2,6)')); TG_='F' if QM else '';  w=ldw(wf); w.nrand=0; rg=random.Random(seed*7+int(time.time())); t0=time.time(); k=seed*1000000; best=0; NF=0
def put(r,why):
    global best,NF
    B=judge(w,r,(0,))
    if not B[0]: return 0
    NF+=1; pickle.dump((B[0],r[1],B[1],r[0]),open('pool/%s_%05d_%d_%d.p'%(wn+TG_,B[0],seed,NF),'wb'))
    if B[0]>best: best=B[0]; print('%4ds'%(time.time()-t0),wn,seed,why,B[0],'n',len(r[1]),B[3][B[3].index('main'):],sd(B[2][3]),flush=True)
    return B[0]
def an_(st,per,T,n=4,real_=1,w_=None):
    global k
    k+=1; on(bool(real_)); r=anneal(w if w_ is None else w_,n,st,per,k,T); on(False); return r
while time.time()-t0<mins*60:
    P=sorted(glob.glob('pool/%s_*.p'%(wn+TG_)),reverse=True)[:40]
    x=rg.random()
    if len(P)>=8 and x<.5:
        f=P[min(len(P)-1,int(rg.expovariate(1/8.)))]; o=pickle.load(open(f,'rb')); a=[tuple(q_) for q_ in o[1]]; m=max(1,len(a)-rg.choice([1,2,2,3,3,4])); w2=cpw(w)
        for q_ in a[:m]: AL.doact(co.c,C.byref(w2),C.byref(Act(*q_)))
        L=[an_(None,1.2,250,rg.randint(1,4),0,w2) for _ in range(10)]; L.sort(key=lambda r:-r[0]); L=[an_(r[1],3,100,w_=w2) for r in L[:4]]; L.sort(key=lambda r:-r[0]); r=an_(L[0][1],7,60,w_=w2); put((r[0],a[:m]+r[1],r[2],r[3]),'tail of %d'%o[0])
    elif len(P)<8 or x<.65:
        L=[an_(None,1.5,250,rg.randint(*NN),0) for _ in range(12)]; L.sort(key=lambda r:-r[0]); L=[an_(r[1],4,110) for r in L[:4]]; L.sort(key=lambda r:-r[0]); put(an_(L[0][1],8,60),'new')
    else:
        # spread: not the same solution family twice
        f=P[min(len(P)-1,int(rg.expovariate(1/7.)))]; o=pickle.load(open(f,'rb')); put(an_(o[1],rg.choice([8,14]),rg.choice([30,60,110])),'from %d'%o[0])
print(wn,seed,'done',best)
