# lead.py seed secs tag : one Vulpix is already down (pre_*.p), lead the other two over with 1-3 apples; photo must be taken while it is still down
from rl2 import *
import collections
seed,secs,TG=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; g_=lambda n,t=C.c_int:t.in_dll(AL,n)
g_('QMAX',C.c_float).value=3.4; g_('QMIN',C.c_float).value=float(os.environ.get('QN','3.09')); g_('DOWN').value=1; g_('APPLE').value=1
P=sum([pickle.load(open(f,'rb')) for f in glob.glob('/srv/v/e/pre_*.p')],[]); rg=random.Random(seed); P=[p for p in P if p[0] in os.environ.get('WF',p[0]).split(',')]; rg.shuffle(P); W={}; t0=time.time(); k=seed*10**6; best=0; R=[]; n0=n1=0
def dnat(z): return sum(v.st in(FALL,LIE,GETUP) for v in z.v)
def full(w,a,bt):
    z=replay(w,a,bt)
    if z.nrand or not dnat(z): return (0,)
    b=shot(z); return (b[0],b,desc(z),z)
i=0
for f in sorted(sum([glob.glob('/srv/v/pool/'+p) for p in os.environ.get('SD','none').split(',')],[]),key=lambda f:-int(f.split('_')[-3]))[:14]:
    o=pickle.load(open(f,'rb'))
    if len(o)<4 or not isinstance(o[3],str): continue
    R.append([o[0],o[3],[tuple(x) for x in o[1]],rg.choice([0,0,1]),o[2]])
while time.time()-t0<secs-6:
    if not (len(R)>=12 and rg.random()<float(os.environ.get("PJ",".5"))):
        o=P[i%len(P)]; i+=1; w=W.setdefault(o[0],ldw(o[0])); w.nrand=0; z=cpw(w)
        for a in o[1]: AL.doact(co.c,C.byref(z),C.byref(Act(*a)))
        L=[]
        for n in (1,2,3): k+=1; r=anneal(z,n,None,.35,k,300); L.append(r)
        r=max(L,key=lambda r:r[0]); n0+=1; a=[tuple(x) for x in o[1]]+r[1]; g=r[0]; R.append([g,o[0],a,0,r[2]])
    else:
        R.sort(key=lambda r:-(r[0]-120*r[3])); c=R[min(len(R)-1,int(rg.expovariate(1/3.)))]; c[3]+=1; w=W.setdefault(c[1],ldw(c[1])); w.nrand=0; on(True); k+=1; r=anneal(w,len(c[2]),c[2],float(os.environ.get("PR","6")),k,rg.choice(eval(os.environ.get("TS","[20,60,120]")))); on(False); n1+=1
        if r[0]<3000: continue
        b=full(w,r[1],r[2])
        if r[0]>c[0]+30: R.append([r[0],c[1],r[1],0,r[2]])
        if b[0]: 
            pickle.dump((b[0],r[1],r[2],c[1]),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,b[0],seed,k),'wb'))
            if b[0]>best: best=b[0]; print('%4d'%(time.time()-t0),seed,best,c[1],'n',len(r[1]),''.join('AP'[x[4]==0x4000] for x in r[1]),'bt',r[2],b[2][b[2].index('V'):],flush=True)
R.sort(key=lambda r:-r[0]); print(seed,'starts',n0,'joint',n1,'best guesses',[round(r[0]) for r in R[:8]],'best real',best)
