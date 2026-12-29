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
def sig(z): return '_'.join('%d.%d'%(round(v.x/45),round(v.z/45)) for v in sorted(z.v,key=lambda v:v.x))
def work(a):
    sd,secs,S=a; rg=random.Random(sd+int(time.time())); t0=time.time(); AL.setcb.argtypes=[C.c_void_p]
    def rd(d,m):
        Q=[]
        for f in glob.glob(d+'/*.p'):
            p=os.path.basename(f)[:-2].split('~'); 
            if p[1] in S: Q.append((-int(p[0]),f,p[1]))
        return sorted(Q)[:m]
    def put(d,v,n,sg,o):
        old=glob.glob(d+'/*~%s~%s.p'%(n,sg))
        if old and max(int(os.path.basename(f).split('~')[0]) for f in old)>=v: return
        pickle.dump(o,open(d+'/%05d~%s~%s.p'%(v,n,sg),'wb'))
        for f in old:
            try: os.remove(f)
            except OSError: pass
    while time.time()-t0<secs:
        P=rd('poolc',60); Q=rd('poold',40); u=rg.random()
        try:
            if u<.2 or len(P)<6: n,_,r=one((rg.choice(S),rg.randrange(1<<30),16,rg.randint(1,5)))
            elif u<.5: f=P[min(len(P)-1,int(rg.expovariate(.06)))]; n=f[2]; r=ann2(ld(n),pickle.load(open(f[1],'rb'))[1],14,rg.randrange(1<<30),rg.choice([40,100,250,400]))
            else:
                G=Q if Q and rg.random()<.7 else P; f=G[min(len(G)-1,int(rg.expovariate(.1)))]; n=f[2]; o=pickle.load(open(f[1],'rb')); AL.setcb(C.cast(KEEP,C.c_void_p)); r=ann2(ld(n),o[1],22,rg.randrange(1<<30),rg.choice([15,40,80,150])); AL.setcb(None)
        except (OSError,EOFError): continue
        if r[0]<5650: continue
        _,z=steps(ld(n),r[1],r[2])
        if z.nrand: continue
        if u<.5: put('poolc',int(r[0]),n,sig(z),tuple(r[:3]))
        b=pic(z)
        if b[0]>=5900:
            s=game([(z,b)])[0]; tn=sum((1 if a_[0] else 0)+2*(a_[5]>>1) for a_ in r[1]); put('poold',int(s)-4*tn,n,sig(z),(r[0],r[1],r[2],b))
            if s>=6150: print('turns',tn,round(time.time()-t0),n,'%.2f'%u,'sim',b[0],'GAME',s,round(r[0]),len(r[1]),sig(z),flush=True)
if __name__=='__main__':
    secs=float(sys.argv[1]); S=sys.argv[2].split(',')
    for d in ('poolc','poold'): os.makedirs(d,exist_ok=True)
    if '-s' in sys.argv:
        for f in sorted(glob.glob('pool2/*.p'),reverse=True):
            r=pickle.load(open(f,'rb')); n=os.path.basename(f).split('_')[1]; _,z=steps(ld(n),r[1],r[2]); q='poold/%05d~%s~%s.p'%(r[3][0]-40,n,sig(z))
            if not glob.glob('poold/*~'+q.split('~',1)[1]): pickle.dump(r,open(q,'wb'))
        print('seeds',len(os.listdir('poold')))
    with mp.Pool(4) as p: p.map(work,[(i*7919,secs,S) for i in range(4)])
    print(sorted(os.listdir('poold'),reverse=True)[:14])
