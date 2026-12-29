# live.py STATE result.p tag [opt secs] : ride a plan throw by throw in the game; before every throw the rest of the plan is searched again from the true state. Then aim, photo, real score.
from take2 import *
from tune import tune
from rl2 import anneal,judge,on,AL,Act,replay,shot
import multiprocessing as mp, subprocess
C.c_float.in_dll(AL,'QMIN').value=3.1
def wb(b): z=W3(); C.memmove(C.byref(z),b,C.sizeof(z)); return z
ASP_=[.4,.8,1.2,.5,.7,.5,.35,.5]; ALN_=[40,40,37,15,52,10,45,54]
def sync(b,g):
    # put the game's own item flight and Vulpix places into the simulator state
    z=wb(b); of=OFFW[g.z.blk]; I=[t for t in g.items() if t['st']==1]; out=[]
    if z.c.blk!=g.z.blk: return b
    for x in range(8):
        t=z.it[x]
        if t.state!=1: continue
        c=[(sum(abs(p-q_) for p,q_ in zip((i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]),t.pos)),k) for k,i in enumerate(I) if i['id']==t.kind]
        if c and min(c)[0]<40:
            d,k=min(c); i=I[k]; dv=sum(abs(p-q_) for p,q_ in zip(i['v'],t.vel))
            if d>.05 and dv<8: t.pos[:]=(i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]); t.vel[:]=i['v']; out.append(('item',round(d,1),round(dv,2)))
    M=g.mons()
    if len(M)==3 and all(m['an']==v.an and min(abs(m['at']-v.at),abs(abs(m['at']-v.at)-ALN_[v.an]))<1.35*ASP_[v.an]+.02 for m,v in zip(M,z.v)):
        for m,v in zip(M,z.v):
            d=math.hypot(m['x']-of[0]-v.x,m['z']-of[1]-v.z)
            if d<9 and (d>.05 or abs(m['at']-v.at)>.02): out.append(('V',round(d,1),round(m['at']-v.at,2))); v.x=m['x']-of[0]; v.z=m['z']-of[1]; v.y=m['loc'][1]; v.yaw=m['yaw']; v.at=m['at']
    else: out.append(('NOT SYNCED',[(m['an'],round(m['at'],1),v.an,round(v.at,1)) for m,v in zip(M,z.v)]))
    print('      sync',out,flush=True); return bytes(z)
def job(a):
    b,R,secs,seed,T=a; bt=R[1] if isinstance(R,tuple) and len(R)==2 and isinstance(R[1],int) else None; acts,bt=R
    if T>=40 and acts:
        w=wb(b); on(True); r=anneal(w,max(1,len(acts)),[tuple(x) for x in acts],secs*.4,seed,T,1); on(False); q_=tune(b,r[1],r[2],secs*.6,seed,2); p_=tune(b,acts,bt,.3,seed) if 0 else None
        return q_
    return tune(b,acts,bt,secs,seed,T/5.)
if __name__=='__main__':
    st_,f,tag=sys.argv[1:4]; secs=float(sys.argv[4]) if len(sys.argv)>4 else 10; P=mp.Pool(4); o=pickle.load(open(f,'rb')); R=[tuple(a) for a in o[1]]; bt=o[2]; w=ldw('w_%s.p'%st_); w.nrand=0; b=bytes(w); t0=time.time()
    g=G('l'+tag,3000); RS=len(sys.argv)>5 and sys.argv[5]
    if RS: v=pickle.load(open('/tmp/%s.p'%RS,'rb')); b=open('/tmp/%s.wb'%RS,'rb').read(); R=[tuple(a) for a in v[1][1:]]; bt=v[2]; a=R[0]; R[0]=a[:6]+(max(0,a[6]-v[4]),); g.load(RS)
    else: g.load(st_)
    if RS: b=sync(b,g)
    g.save(tag+'_c'); seed=int(time.time())%100000; k=0; done=[]; pr=lambda *a:print('%4d'%(time.time()-t0),*a,flush=True); cur=None
    if RS: k=len(v[3]); done=list(v[3])
    while R:
        w=wb(b); seed+=10; T=[0,15,40,40]; O=P.map(job,[(b,(R,bt),secs,seed+i,T[i%4]) for i in range(4)],1); z=replay(w,R,bt); s0=shot(z)[0] if not z.nrand else 0; O.append((s0,R,bt)); O=[(q[0],[tuple(a) for a in q[1]],q[2],q[3] if len(q)>3 else q[0]-12) for q in O if q[0]]; O.sort(key=lambda q:-(q[3] if len(q)>3 else q[0]-9)); pr('throw',k+1,'left',len(R),'old plan',s0,'new',[q[0] for q in O]); 
        n=0; tried=set()
        while 1:
            while n<len(O) and tuple(O[n][1][0]) in tried: n+=1
            if n>=len(O):
                V=[]; rg=random.Random(seed*100+n)
                for _ in range(200):
                    x=O[0] if len(O)<8 else O[rg.randrange(3)]; a=list(x[1][0]); i=rg.choice([0,1,2,3,6,6,1]); 
                    if i==0: i=1
                    a[i]+=rg.choice([-3,-2,-1,1,2,3]); a[1]=max(8,a[1]); a[6]=max(0,a[6])
                    if tuple(a) not in tried and tuple(a) not in [q[1][0] for q in V]: V.append((b,([tuple(a)]+list(x[1][1:]),x[2]),3,seed+n+len(V),0))
                    if len(V)>=8: break
                N_=[q for q in P.map(job,V,1) if q[0]]; N_.sort(key=lambda q:-q[0]); pr('  variants',[q[0] for q in N_]); O+=N_[:3]
                if len(O)>30: sys.exit('stuck at throw %d'%(k+1))
                continue
            v=O[n]; tried.add(tuple(v[1][0]))
            n+=1
            L,_=lst(wb(b),v[1][:1],[]); tl=8
            if len(v[1])>1: z_=wb(bytes(_)); z_.nrand=0; L2,_=lst(z_,v[1][1:2],[]); tl=min(8,([k for k,u in enumerate(L2) if u!=(0,0,0)]+[8])[0])
            L=L+[(0,0,0)]*tl; g.load(tag+'_c'); ZE,i,note=feed(g,wb(b),L,'l'+tag)
            if i>=len(L): break
            pr('  no',v[0],'at',i,'of',len(L),[x for x in note if len(x)==3 and x[1]=='throw'][-1:])
        g.save(tag+'_c'); b=sync(bytes(ZE[len(L)]),g); k+=1; g.save(tag+'_s%d'%k); open('/tmp/%s_s%d.wb'%(tag,k),'wb').write(b); pickle.dump((v[0],[tuple(a) for a in v[1]],v[2],done[:],tl),open('/tmp/%s_s%d.p'%(tag,k),'wb')); done.append(v[1][0]); R=[tuple(a) for a in v[1][1:]]; bt=v[2]
        if R: a=R[0]; R[0]=a[:6]+(max(0,a[6]-tl),)
        else: bt=max(14,bt-8)
        pr('threw',k,v[1][0],'plan',v[0],dev(g,ZE[len(L)]))
    pickle.dump(dict(b=b,bt=bt,done=done,st=st_),open('live_%s.p'%tag,'wb')); g.save(tag+'_x'); open('/tmp/%s.wb'%tag,'wb').write(b); pickle.dump((0,[],bt,0),open('/tmp/%s_a.p'%tag,'wb')); g.e.close(); P.terminate()
    os.execvp('python3',['python3','-u','f/fin3.py',tag])
