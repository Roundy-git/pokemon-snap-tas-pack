# pol.py world seed secs per T0 globs : keep improving the best results (acts are from the world on), whole list or last part
from sr import *
wf,seed,secs,per,T0=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); w=ldw(wf); w.nrand=0; rg=random.Random(seed); P=[]; NR=int(os.environ.get("NR","9"))
for f in sum([glob.glob(p) for p in sys.argv[6:]],[]): 
    for o in pickle.load(open(f,'rb')): z=replay(w,o[1],o[2]); (z.nrand<=NR) and P.append((o[0],list(o[1]),o[2],o[0],o[3]))
P.sort(key=lambda o:-o[0]); P=P[:24]; t0=time.time(); k=0; new=[]
while time.time()-t0<secs-per:
    P.sort(key=lambda o:-o[0]); i=min(len(P)-1,int(rg.expovariate(1/5.))) ; p=P[i]; k+=1
    keep=max(0,len(p[1])-rg.choice([2,3,4,5])); z=cpw(w)
    for a in p[1][:keep]: AL.doact(co.c,C.byref(z),C.byref(Act(*a)))
    r=anneal(z,0,p[1][keep:],per,seed*1000+k,T0); B=judge(z,r,(-3,0,3))
    if not B[0] or replay(z,r[1],B[1]).nrand+0>NR: continue
    sc=B[0] 
    if sc>p[0]:
        n=(sc,p[1][:keep]+r[1],B[1],B[0],r[0]); P[i]=n; new.append(n)
        if B[0]>5560: print(seed,'guess',round(r[0]),'REAL',B[0],'from',round(p[0]),'n',len(n[1]),'bt',B[1],sd(B[2][3]),'|',B[3][B[3].index('main'):],flush=True)
new=[(n[3],n[1],n[2],n[4]) for n in new]; new.sort(key=lambda o:-o[0]); print(seed,k,[(o[0],round(o[3])) for o in new[:6]]); pickle.dump(new,open('pol_%s_%d.p'%(wf[2:-2],seed),'wb'))
