# pol2.py R5 seed secs : polish the shared pool of a state from its best plans (exact picture score)
from rl2 import *
R,seed,secs=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); C.c_float.in_dll(AL,'QMIN').value=3.2; w=ldw('w_%s.wb'%R); w.nrand=0; rg=random.Random(seed+int(time.time())); t0=time.time(); n=0; k=seed*100000+int(time.time())%90000
def top(): return sorted(glob.glob('pool/%sF_*.p'%R),reverse=True)[:12]
while time.time()-t0<secs-6:
    P=top(); f=P[min(len(P)-1,int(rg.expovariate(1/2.)))]; o=pickle.load(open(f,'rb')); a=[tuple(x) for x in o[1]]; k+=1; T=rg.choice([10,25,60,120,200]); on(True); r=anneal(w,len(a),a,rg.choice([5,8]),k,T); on(False); B=judge(w,r,(-2,0,2)); n+=1
    if B[0]>=5650 and (B[0]>o[0] or T>50): pickle.dump((B[0],r[1],B[1],r[0]),open('pool/%sF_%05d_%d_%d.p'%(R,B[0],seed,k),'wb'))
    if B[0]>o[0]: print(R,'T',T,o[0],'->',B[0],B[3][B[3].index('main'):],sd(B[2][3])[-60:],flush=True)
print(R,seed,'runs',n,'best',top()[0])
