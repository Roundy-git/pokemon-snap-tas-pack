# rp.py world pat seed secs tag : fine tuning with the exact photo score over knock moment and photo moment (not the quick guess)
import sys; A_=sys.argv[:]; sys.argv=['x',A_[1],'1','1','zz']; exec(open('/srv/v/f3/vk.py').read().split("if __name__")[0])
pat,seed,secs,TG=A_[2],int(A_[3]),float(A_[4]),A_[5]; w=ldw(wf); w.nrand=0; rg=random.Random(seed+int(time.time())); t0=time.time()
g_('QMIN',C.c_float).value=3.1
def after(a):
    z=cpw(w)
    for x in a:
        if not AL.doact(co.c,C.byref(z),C.byref(Act(*x))): return None
    return z
VAL=lambda c,t:0. if c<4 or not t else min(1,c/t)*(200+800*(min(c,768)-4)/764)
def sm(r): return r.total if r else 0
def en(a,bk,bt,j,floor=0,rk=(-3,-2,-1,0,1,2,3),rp=(-6,-4,-2,0,2,4,6),seed_=None):
    z=after(a); B=(0,)
    if z is None: return B
    RB=[floor]
    lo=max(58,bk+min(rk)); run(z,[(0,lo,0,0)]); t=lo
    for d in sorted(rk):
        if bk+d<lo: continue
        while t<bk+d: run(z,[(0,1,0,0)]); t+=1
        y=cpw(z); y.v[j].cmd=9; s=t; L=sorted(max(t+14,bt+d+e) for e in rp)
        for u in dict.fromkeys(L):
            while s<u: run(y,[(0,1,0,0)]); s+=1
            if y.nrand: break
            F=max(0,int((max(floor,RB[0])-12)//10*10))
            if y.c.blk!=3: continue
            m_,mm=scene(y); e=eye(y)
            if seed_ is None: b=best_aim(m_,mm,e,floor=F)
            else: b=best_aim(m_,mm,e,floor=F,seeds=[seed_],grid=2.,ring=1,top=1,steps=(1.,.5,.25))
            if b[0]>=max(F,1):
                r=fast(m_,e,at_of(e,b[1],b[2]),mm); V=[VAL(r.clr[q],r.tot[q]) for q in range(3)]; R_=2*V[r.idx]+2*r.posepts+sum(V)-V[r.idx] if r.idx>=0 and r.framed else 0
                R_=max(R_,0)
                if R_>RB[0]: RB[0]=R_; B=(R_,t,u,(b[1],b[2]),bytes(y),b[0])
    return B
if __name__=='__main__':
    # one family of rides per run: best ones first, never the same twice (list in fam_<tag>.txt)
    seen={}; TF='/srv/v/fam_%s.txt'%TG; done=set(open(TF).read().split('\n')) if os.path.exists(TF) else set()
    for f in sorted(sum([glob.glob('/srv/v/pool/'+p) for p in pat.split(',')],[]),reverse=True)[:1500]:
        o=pickle.load(open(f,'rb')); a=[tuple(x) for x in o[1]]; key='%s|%d|%d|%s'%(wf[-6:-3],o[4],o[3]//15,','.join('%d/%d'%(round(x[2]/25),round(x[3]/25)) for x in a))
        if key not in seen and key not in done: seen[key]=(o,a)
        if len(seen)>=6: break
    if not seen: sys.exit()
    key=list(seen)[min(len(seen)-1,int(rg.expovariate(.8)))]; open(TF,'a').write(key+'\n'); o,a=seen[key]; b=en(a,o[3],o[2],o[4]); C_=[(b[0],a,b[1],b[2],o[4],b[3])] if b[0] else sys.exit(); print(wf[-6:-3],o[0],'->',round(b[0]),b[5],flush=True)
    C_.sort(key=lambda c:-c[0]); C_=C_[int(os.environ.get('SK','0')):][:2]; n=0; top=C_[0][0]; t1=t0
    while time.time()-t0<secs-3 and (time.time()-t0<100 or time.time()-t1<70):
        n+=1; i=min(len(C_)-1,int(rg.expovariate(1.))); c=C_[i]; a=[list(x) for x in c[1]]
        for _ in range(rg.choice([1,1,2])):
            x=a[rg.randrange(len(a))]; u=rg.random()
            if u<.7: s=rg.choice([1,2,4]); x[2]=max(-80,min(80,x[2]+round(rg.gauss(0,s)))); x[3]=max(-80,min(80,x[3]+round(rg.gauss(0,s))))
            elif u<.85: x[1]=max(8,min(75,x[1]+rg.choice([-1,1])))
            else: x[6]=max(0,x[6]+rg.choice([-2,-1,1,2]))
        a=[tuple(x) for x in a]
        if a==c[1]: continue
        z=vt(w,a)
        if z[0]<c[0]-260: continue
        b=en(a,c[2],c[3],c[4],c[0] if rg.random()<.85 else c[0]-rg.choice([4,10,25]),(-2,0,2),(-4,0,4),c[5])
        if not b[0]: continue
        if b[0]>c[0]: b2=en(a,b[1],b[2],c[4],b[0],(-1,0,1),(-2,0,2)); b=b2 if b2[0]>b[0] else b
        C_[i]=(b[0],a,b[1],b[2],c[4],b[3])
        if b[0]>c[0]: pickle.dump((b[5],a,b[2],b[1],c[4],0,9),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,b[5],seed,n),'wb'))
        if b[0]>top: t1=time.time(); top=b[0]; o=W3.from_buffer_copy(b[4]); print('%4ds'%(time.time()-t0),n,'top',round(top,1),b[5],'knock',b[1],'photo',b[2],desc(o),flush=True)
    print('done',n,[round(c[0]) for c in C_])
