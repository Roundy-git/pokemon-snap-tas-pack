# fine.py world seed secs file idx : small changes of all throws, judged by the picture itself
from sr import *; import lure; run=lure.run
def shot2(z,sd_):
    s,m=scene(z); e=eye(z); b=best_aim(s,m,e,seeds=[sd_],grid=2.,ring=1,top=1,steps=(1.,.5,.25)); return b
def ft(z0,acts,bt,sp=4):
    z=cpw(z0)
    for a in acts:
        if not AL.doact(co.c,C.byref(z),C.byref(Act(*a))): return None
    B=(-9e9,0,None)
    if bt-sp>0: run(z,[(0,max(14,bt-sp),0,0)]); t=max(14,bt-sp)
    while t<=bt+sp:
        g=AL.guess(C.byref(z),None)
        if g>B[0]: B=(g,t,cpw(z))
        run(z,[(0,2,0,0)]); t+=2
    return B
if __name__=='__main__':
    wf,seed,secs,f,idx=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4],int(sys.argv[5]); NR=int(os.environ.get('NR','0')); w=ldw(wf); w.nrand=0; rg=random.Random(seed); o=pickle.load(open(f,'rb'))[idx]; acts=[tuple(a) for a in o[1]]; bt=o[2]; t0=time.time()
    z=replay(w,acts,bt); b=shot(z); cur=(b[0],acts,bt,(b[1],b[2]),AL.guess(C.byref(z),None)); best=cur; n=m=0; print('start',cur[0],round(cur[4]))
    while time.time()-t0<secs:
        n+=1; f_=(time.time()-t0)/secs; T=25*(1-f_)+3; A=[list(a) for a in cur[1]]
        for _ in range(rg.choice([1,1,2,3])):
            i=len(A)-1-min(len(A)-1,int(rg.expovariate(.6))); a=A[i]; u=rg.random(); s=rg.choice([1,2,5])
            if u<.7: a[2]=max(-80,min(80,a[2]+round(rg.gauss(0,s)))); a[3]=max(-80,min(80,a[3]+round(rg.gauss(0,s))))
            elif u<.85: a[1]=max(8,min(75,a[1]+rg.choice([-2,-1,1,2])))
            else: a[6]=max(0,a[6]+rg.choice([-3,-2,-1,1,2,3]))
        A=[tuple(a) for a in A]; r=ft(w,A,cur[2])
        if r is None or r[2] is None or r[0]<cur[4]-130 or r[2].nrand>NR: continue
        m+=1; b=shot2(r[2],cur[3])
        if b[0]>=cur[0] or rg.random()<math.exp((b[0]-cur[0])/T): cur=(b[0],A,r[1],(b[1],b[2]),r[0])
        if cur[0]>best[0]: best=cur
    z=replay(w,best[1],best[2]); b=shot(z); print(seed,n,m,'best',best[0],b[0],sd(b[3]),desc(z)); pickle.dump([(b[0],best[1],best[2],best[4])],open('fine_%s_%d.p'%(wf[2:-2],seed),'wb'))
