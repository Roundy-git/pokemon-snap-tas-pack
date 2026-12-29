from judge import *
CT_=C.CFUNCTYPE(fl,C.c_void_p,fl,fl)
def cb(p,y,pt):
    z=W3.from_address(p); M=sceneA(z); k=[i for i,m in enumerate(M) if m['anim']==6]
    if not k: return -2500.
    b=0
    for i in k[:2]:
        e=tuple(z.c.eye); a=math.atan2(M[i]['pos'][0]-e[0],M[i]['pos'][2]-e[2])
        if abs((a-y+math.pi)%(2*math.pi)-math.pi)>.3: continue
        s,m=compose('volcano',z.c.blk,[M[i]]+[M[j] for j in range(3) if j!=i],teye(e))
        def f(y,p):
            r=fast(s,e,at_of(e,y,p),m)
            if r.idx!=0 or not r.framed: return 0.
            u=[(c/t)*(200+800*min(c,768)/768) if t>0 and c>4 else 0 for c,t in zip(r.clr[:3],r.tot[:3])]; return 2*(1200+u[0])+u[1]+u[2]
        q=max((f(y+dy,pt+dp),y+dy,pt+dp) for dy in (-.03,0,.03) for dp in (-.04,0,.04)); st=.015
        while st>.006:
            c=max((f(q[1]+i_*st,q[2]+j*st),q[1]+i_*st,q[2]+j*st) for i_,j in ((1,0),(-1,0),(0,1),(0,-1)))
            if c[0]>q[0]: q=c
            else: st/=2
        b=max(b,q[0])
    return float(b) if b else -2500.
KEEP=CT_(cb)
def work(a):
    sd,secs,S=a; rg=random.Random(sd+int(time.time())); t0=time.time(); k=0; AL.setcb.argtypes=[C.c_void_p]
    while time.time()-t0<secs:
        k+=1; P=sorted(f for f in glob.glob('pool/*.p')) ; P=[f for f in P if os.path.basename(f).split('_')[1] in S][:24]; Q=sorted((f for f in glob.glob('pool2/*.p') if os.path.basename(f).split('_')[1] in S),reverse=True)[:16]; u=rg.random()
        if u<.25 or len(P)<4: n,_,r=one((rg.choice(S),rg.randrange(1<<30),16,rg.randint(1,5))); 
        elif u<.55: f=P[min(len(P)-1,int(rg.expovariate(.15)))]; n=os.path.basename(f).split('_')[1]; o=pickle.load(open(f,'rb')); r=ann2(ld(n),o[1],14,rg.randrange(1<<30),rg.choice([40,100,250]))
        else:
            f=Q[min(len(Q)-1,int(rg.expovariate(.25)))] if Q and rg.random()<.7 else P[min(len(P)-1,int(rg.expovariate(.2)))]; n=os.path.basename(f).split('_')[1]; o=pickle.load(open(f,'rb')); AL.setcb(C.cast(KEEP,C.c_void_p)); r=ann2(ld(n),o[1],25,rg.randrange(1<<30),rg.choice([15,40,80])); AL.setcb(None)
        if r[0]<5700: continue
        _,z=steps(ld(n),r[1],r[2])
        if z.nrand: continue
        if u<.55: pickle.dump((r[0],r[1],r[2]),open('pool/%05d_%s_%d.p'%(9999-r[0],n,rg.randrange(10**7)),'wb'))
        b=pic(z)
        if b[0]>=5950: pickle.dump((r[0],r[1],r[2],b),open('pool2/%05d_%s_%d.p'%(b[0],n,rg.randrange(10**7)),'wb'))
        if b[0]>=6100: print(round(time.time()-t0),n,'%.2f'%u,b[0],round(r[0]),len(r[1]),flush=True)
if __name__=='__main__':
    os.makedirs('pool2',exist_ok=True); secs=float(sys.argv[1]); S=sys.argv[2].split(',')
    with mp.Pool(4) as p: p.map(work,[(i*7919,secs,S) for i in range(4)])
    print(sorted(os.listdir('pool2'),reverse=True)[:12])
