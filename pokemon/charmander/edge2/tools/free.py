# best photo with the six placed freely on the ground they can really reach; one cart place per job
from geo import *
import os,multiprocessing as mp
from lib import *; from search import *; from ph import fast
from cart import course
CLR=float(os.environ.get('CLR',26)); SEP=float(os.environ.get('SEP',107)); PMIN=float(os.environ.get('PMIN',-.41))
AN={3:32,8:100,0:60,4:30}
def eyes(ps):
    co=course('volcano'); a=co.road(4,lines=1,every=1); b=co.road(5,lines=1,every=1); o=[]
    for p in ps:
        r,off,q=(a,np.zeros(3),p-4) if p<4.999 else (b,np.array([-3000,0,2000]),p-5); i=np.argmin(abs(r[:,3]-q)); o.append(tuple(r[i,:3]+off))
    return o
def mon(x,z,y,a,t): return dict(id=4,anim=a,spec=0,pose=106 if a==8 else 0,time=float(t),pos=(x,ground(x,z)[0],z),yaw=y)
def feas(M,k):
    x,_,z=M[k]['pos']
    if edge_(x,z)<CLR: return 0
    c=cen(M[k]); return all(j==k or np.linalg.norm(c-cen(M[j]))>=SEP for j in range(len(M)))
def edge_(x,z): return 999 if okr(x,z,CLR) else 0
def rt(g,a): 
    t=g.integers(0,AN[a]); return int(t) if a in(3,8) else int(t)//2*2
def job(j):
    p,e,seed,secs,M0=j; g=np.random.default_rng(seed); G=np.load('/srv/sim/c/grid.npy').astype(float); d=np.hypot(G[:,0]-e[0],G[:,1]-e[2]); near=G[d<d.min()+170]; near=near[np.argsort(np.hypot(near[:,0]-e[0],near[:,1]-e[2]))]
    B=(0,None,None); t0=time.time(); n=0
    def sc(M,y,pt,lk=0):
        s,m=compose(2,4,M,e); r=fast(s,e,at_of(e,y,pt),m); return (r.total if r.idx>=0 and M[r.idx]['anim']==8 else 0),s,m
    def aimof(M):
        c=np.mean([cen(q) for q in M[:4]],0)-e; return math.atan2(c[0],c[2]),max(PMIN,math.atan2(c[1],math.hypot(c[0],c[2])))
    if M0 is None:
        for _ in range(60):
            M=[]; f=near[g.integers(0,max(2,len(near)//12))]
            for _ in range(4000):
                if len(M)==6: break
                x,z=near[g.integers(len(near))] if M else f
                if M and np.hypot(x-f[0],z-f[1])>330: continue
                a=8 if not M else int(g.choice([3,8,3,0])); M.append(mon(x,z,g.uniform(0,6.28),a,rt(g,a)))
                if not feas(M,len(M)-1): M.pop()
            if len(M)<6: continue
            y,pt=aimof(M); v,s,m=sc(M,y,pt)
            if v>=B[0]: B=(v,M,(y,pt))
        if B[1] is None: return p,0,None,None,e
        M,(y,pt)=B[1:]
    else: M,(y,pt)=M0
    c=sc(M,y,pt)[0]; B=(c,M,(y,pt)); S0,M_=compose(2,4,M,e)
    hot=70 if M0 is None else 25
    while True:
        f=(time.time()-t0)/secs
        if f>=1: break
        T=hot*(1-f)**2+4; r=g.random(); sg=10**(-1.6*g.random()); k=int(g.integers(6)); y2,p2=y,pt; new=None
        if r<.25: y2=y+g.normal()*.12*sg; p2=pt+g.normal()*.1*sg
        else:
            q=dict(M[k])
            if r<.75:
                x=q['pos'][0]+g.normal()*70*sg; z=q['pos'][2]+g.normal()*70*sg; q['pos']=(x,ground(x,z)[0],z)
                if g.random()<.3: q['yaw']=q['yaw']+g.normal()*1.2*sg
            elif r<.88: q['yaw']=g.uniform(0,6.28) if g.random()<.2 else q['yaw']+g.normal()*1.5*sg
            else:
                a=q['anim'] if g.random()<.6 else int(g.choice([3,8,8,0,4])); q=mon(q['pos'][0],q['pos'][2],q['yaw'],a,rt(g,a))
            new=q
        if p2<PMIN or p2>.7: continue
        N=M if new is None else M[:k]+[new]+M[k+1:]
        if new is not None and (not feas(N,k) or not any(q['anim']==8 for q in N)): continue
        same=new is None or (new['anim']==M[k]['anim'] and new['time']==M[k]['time'])
        if same:
            if new is not None: move(S0,M_,k,new['pos'],new['yaw'])
            R=fast(S0,e,at_of(e,y2,p2),M_); s_,m_=S0,M_
        else: s_,m_=compose(2,4,N,e); R=fast(s_,e,at_of(e,y2,p2),m_)
        n+=1; v=R.total if R.idx>=0 and N[R.idx]['anim']==8 else 0
        if v>=c or math.exp((v-c)/T)>g.random():
            c,M,y,pt,S0,M_=v,N,y2,p2,s_,m_
            if c>B[0]: B=(c,M,(y,pt))
        elif same and new is not None: move(S0,M_,k,M[k]['pos'],M[k]['yaw'])
    return p,B[0],B[1],B[2],e,n
if __name__=='__main__':
    ps=[float(x) for x in sys.argv[2].split(',')]; secs=float(sys.argv[3]); reps=int(sys.argv[4]); E=eyes(ps); terrains([(2,4,e) for e in E]); poses([(4,a,float(t)) for a in AN for t in range(0,AN[a],1 if a in(3,8) else 2)],2)
    J=[(p,e,100*i+int(p*1000)+int(os.environ.get('SEED','0')),secs,None) for i in range(reps) for p,e in zip(ps,E)]; O=[]
    with mp.get_context('fork').Pool(4) as pool:
        for r in pool.imap_unordered(job,J):
            O.append(r); print(round(r[0],3),r[1],r[2] and [(q['anim'],int(q['time']),int(q['pos'][0]),int(q['pos'][2])) for q in r[2]],r[3] and np.round(r[3],2),r[5:],flush=True); pickle.dump(O,open(sys.argv[1],'wb'))
