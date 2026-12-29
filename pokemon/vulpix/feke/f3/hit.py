# hit.py world poolglob secs seed tag : real Pester Ball (and camera) for a ride whose last knock over was assumed
from rl2 import *
wf,pat,secs,seed,TG=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; F_=C.c_float.in_dll(AL,'FEK'); C.c_float.in_dll(AL,'QMIN').value=3.1; C.c_float.in_dll(AL,'QMAX').value=3.4; w=ldw(wf); w.nrand=0; t0=time.time(); k=seed*1000; rg=random.Random(seed); best={}
Fs=sorted(glob.glob('/srv/v/pool/'+pat),reverse=True)[:int(os.environ.get('NF','4'))]
while time.time()-t0<secs-9:
    f=rg.choice(Fs); o=pickle.load(open(f,'rb')); a=[tuple(x) for x in o[1]]; w2=cpw(w)
    for q_ in a: AL.doact(co.c,C.byref(w2),C.byref(Act(*q_)))
    L=[]; F_.value=400
    for _ in range(5): k+=1; on(False); L.append(anneal(w2,1,None,.6,k,250))
    L.sort(key=lambda r:-r[0]); r=L[0]; F_.value=100; on(True); k+=1; r=anneal(w2,1,r[1],2,k,60); F_.value=0; k+=1; r=anneal(w2,len(r[1]),r[1],3,k,25); on(False); r=(r[0],a+r[1],r[2]); B=judge(w,r,(-2,0,2))
    if B[0]: pickle.dump((B[0],r[1],B[1],0),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,B[0],seed,k),'wb'))
    if B[0]>best.get(f,0): best[f]=B[0]; print(os.path.basename(f),o[0],'->',B[0],r[1][len(a):],'bt',B[1],B[3][B[3].index('main'):],sd(B[2][3]),flush=True)
