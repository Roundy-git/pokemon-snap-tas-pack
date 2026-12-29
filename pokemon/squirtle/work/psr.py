# ph.py startworld tag secs init seed : lure + ball at G1 + photo, annealed with the real photo score
from ev import *
def val(z,floor=0):
    if z is None: return -9e3,None
    b=shot(z,floor); return b[0]-300*max(0,z.nrand),b
def mut(a,sz,rg,kind=None):
    a=list(a); u=rg.random(); cl=lambda v,l,h:max(l,min(h,v))
    if u<.6: s=1.5+20*sz*rg.random(); a[2]=cl(a[2]+round(rg.gauss(0,s)),-80,80); a[3]=cl(a[3]+round(rg.gauss(0,s)),-80,80)
    elif u<.75: a[1]=cl(a[1]+round(rg.gauss(0,1+5*sz)),4,70)
    elif u<.95: a[6]=cl(a[6]+rg.choice([-2,-1,1,2]),-15,20)
    else: a[0]=rg.choice([0,1,2,4,8])
    return tuple(a)
if __name__=='__main__':
    s,tag,secs,init,seed=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4],int(sys.argv[5]); rg=random.Random(seed*77+5); w=ldb(open(s,'rb').read()); w.nrand=0; w.step=0; I=pickle.load(open(init,'rb')); t0=time.time(); best=(-9e9,)
    if init.startswith('ph'): R,ag=I[1],I[2]; cur=val(fin(w,R,ag))[0]
    else:
        C_=[]
        while time.time()-t0<secs*.35:
            R0=I[(seed+len(C_))%min(4,len(I))][1]; k=rg.choice([len(R0),len(R0),len(R0)-1]); z=pos(w,R0[:k]); st=rg.randint(0,7)
            d=thr(z,0xA2,mon=0,wmin=-st,wmax=-st+3,cm=15,secs=.5,seed=rg.randrange(9999)); 
            if d[0]>25: continue
            R=R0[:k]+[d[1]]; ag=rg.choice([28.,30.]); z=fin(w,R,ag); v=val(z)[0]; C_.append((v,R,ag))
        C_.sort(key=lambda q:-q[0]); print(seed,'starts',[round(c[0]) for c in C_[:8]],flush=True)
        if not C_: sys.exit()
        cur,R,ag=C_[0]
    best=(cur,R,ag); t1=time.time(); ev=0
    while time.time()-t0<secs:
        f=(time.time()-t1)/(secs-(t1-t0)); T=120*(1-f)**2+4; Q=list(R); ag2=ag; u=rg.random()
        i=int(len(Q)*rg.random()**.5); Q[i]=mut(Q[i],1-f,rg)
        if u<.08: ag2=rg.choice([28.,29.,30.,31.])
        elif u<.13 and len(Q)<12: j=rg.randint(max(0,len(Q)-3),len(Q)); Q.insert(j,(rg.choice([0,1,2,8]),rg.randint(4,25),rg.randint(-80,80),rg.randint(-80,80),0x8000,0,-rg.randint(0,4)))
        elif u<.17 and len(Q)>3: j=rg.randrange(len(Q)-1); Q.pop(j)
        ev+=1; z=fin(w,Q,ag2)
        if z is None: continue
        e=eye(z); 
        if any(v.st==HID or math.hypot(v.x-e[0],v.z-e[2])>900 for v in z.v[3:6]) and cur>4500: continue
        v=val(z,cur-400 if cur>3000 else 0)[0]
        if v>=cur or rg.random()<math.exp((v-cur)/T): cur,R,ag=v,Q,ag2
        if v>best[0]: best=(v,Q,ag2)
    z=fin(w,best[1],best[2]); b=shot(z); print(seed,'BEST',round(best[0]),'ev',ev,'n',len(best[1]),'ag',best[2],'m %.4f'%z.c.m,'step',z.step,'nr',z.nrand,sd(b[3]),dsc(z),flush=True); pickle.dump(best+(seed,),open('ph_%s_%d.p'%(tag,seed),'wb'))
