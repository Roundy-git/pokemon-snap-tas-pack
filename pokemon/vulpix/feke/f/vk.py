# vk.py world seed mins tag : place all three with apples only; the final knock over is free (solved later by hit.py)
from rl2 import *
import ctypes as ct
wf,seed,mins,TG=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; NN=eval(os.environ.get('NN','(1,4)'))
g_=lambda n,t=C.c_int:t.in_dll(AL,n)
g_('QMIN',C.c_float).value=3.1; g_('QMAX',C.c_float).value=float(os.environ.get('QMAX','3.4')); g_('VIRT').value=1; g_('APPLE').value=1; VT,VC=eval(os.environ.get('VM','(0,9)')); g_('VT').value=VT; g_('VC').value=VC; AL.vtail.restype=C.c_float
def vt(w,acts):
    z=cpw(w)
    for a in acts: AL.doact(co.c,C.byref(z),C.byref(Act(*a)))
    bt=C.c_int(); o=W3(); g=AL.vtail(co.c,C.byref(z),C.byref(bt),C.byref(o)); return g,bt.value,g_('VK').value,g_('VJ').value,o
def judv(w,acts):
    a_=g_('VGT').value,g_('VGK').value; g_('VGT').value=1; g_('VGK').value=2; g,bt,k,j,o=vt(w,acts); g_('VGT').value,g_('VGK').value=a_
    if g<0 or o.nrand: return (0,)
    b=shot(o); return b[0],bt,k,j,o,b,desc(o)
if __name__=='__main__':
    w=ldw(wf); w.nrand=0; rg=random.Random(seed*7+int(time.time())); t0=time.time(); k=seed*1000000; best=0; NF=0; PN=float(os.environ.get('PN','.45'))
    def A_(st,per,T,n=4,real_=1,w_=None):
        global k
        k+=1; on(bool(real_)); r=anneal(w if w_ is None else w_,n,st,per,k,T); on(False); return r
    def put(a,why):
        global best,NF
        B=judv(w,a)
        if not B[0]: return
        NF+=1; pickle.dump((B[0],a,B[1],B[2],B[3],VT,VC),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,B[0],seed,NF),'wb'))
        if B[0]>best: best=B[0]; print('%4ds'%(time.time()-t0),TG,seed,why,B[0],'n',len(a),'knock',B[2],'V%d'%(B[3]+1),'photo',B[1],B[6][B[6].index('main'):],sd(B[5][3]),flush=True)
    while time.time()-t0<mins*60-20:
        P=sorted(glob.glob('/srv/v/pool/%s_*.p'%TG),reverse=True)[:30]
        if len(P)>=8 and rg.random()<float(os.environ.get('PT','0')):
            seen=set(); Q=[]
            for f in sorted(glob.glob('/srv/v/pool/%s_*.p'%TG),reverse=True)[:250]:
                o=pickle.load(open(f,'rb')); key=tuple((x[2]//8,x[3]//8) for x in o[1][:-1])
                if key not in seen: seen.add(key); Q.append(o)
            o=Q[min(len(Q)-1,int(rg.expovariate(1/8.)))]; a=[tuple(x) for x in o[1]]; m=max(1,len(a)-rg.choice([1,1,2])); w2=cpw(w)
            for q_ in a[:m]: AL.doact(co.c,C.byref(w2),C.byref(Act(*q_)))
            L=[A_(None,2.5,300,rg.choice([1,1,2]),0,w2) for _ in range(6)]; L.sort(key=lambda r:-r[0]); L=[A_(r[1],4,80,4,1,w2) for r in L[:3]]
            for r in L: put(a[:m]+r[1],'tail of %d'%o[0])
            continue
        if len(P)<8 or rg.random()<PN:
            n_=rg.randint(*NN); L=[A_(None,2,300,n_,0) for _ in range(5)]; L.sort(key=lambda r:-r[0]); L=[A_(r[1],9,110,4,0) for r in L[:3]]; L.sort(key=lambda r:-r[0]); [put(A_(r[1],8,40)[1],'new') for r in L[:2]]
        else:
            seen=set(); Q=[]
            for f in sorted(glob.glob('/srv/v/pool/%s_*.p'%TG),reverse=True)[:150]:
                o=pickle.load(open(f,'rb')); key=(o[4],o[3]//6,o[1][0][2]//12,len(o[1]))
                if key not in seen: seen.add(key); Q.append(f)
            P=Q[:12]; g_('VGT').value=2; g_('VGK').value=2; f=P[min(len(P)-1,int(rg.expovariate(1/4.)))]; o=pickle.load(open(f,'rb')); put(A_([tuple(x) for x in o[1]],rg.choice([10,16]),rg.choice([12,30,60,110]))[1],'from %d'%o[0]); g_('VGT').value=5; g_('VGK').value=4
    print(TG,seed,'done',best)
