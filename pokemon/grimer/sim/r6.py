# walk Grimer 3 along a planned route (each walk has 3 possible paths, the random numbers pick one), then ball 1 while it faces the camera
import sys,json; AR=sys.argv[:]
from rt import *; import random
srcs,tag,seed,lim=AR[1].split(','),AR[2],int(AR[3]),float(AR[4]); random.seed(seed); t=time.time()
c=C3(tag,GO); c.pair=True; S=[(s,pickle.load(open(s+'.p','rb'))) for s in srcs]; nt=0; cnt={}
def add(k): cnt[k]=cnt.get(k,0)+1
def chosen(Td,q0):
    """None: still idling, else the path taken"""
    s=c.st[3]
    if s[0]!=1 or s[2]<Td-4: return None
    n=max(1,c.T()-s[2]+1); q=c.pose(3); L=[(math.hypot(*(a-b for a,b in zip(W(q0,ch,min(n,144))[1][:2],q[:2])))+25*abs((W(q0,ch,min(n,144))[1][2]-q[2]+math.pi)%6.28319-math.pi),ch) for ch in range(3)]; return min(L)[1]
def g12v():
    r=[]
    for b,F in((1,F1),(2,F2)):
        s=c.st[b]; q=c.pose(b) if s[0]!=1 else p.cur(b)[1]; r.append(F(*q[:2]))
    return r
def act(dash):
    if dash:
        g=random.randint(0,8); [c.step(raw=True) for _ in range(g)]; [c.step('R',raw=True) for _ in range(16-g)]; c.sn=0
    else: p.turn(random.choice((0,1,0,1,2,3)))
while time.time()-t<lim:
    nt+=1; nm,s=random.choice(S); c.load(s); c.pend=0; p=P5(c,W=250,H=14,skill=.8,nmax=1,lamn=1.,lamr=.02,wt={3:0.})
    q0=tuple(float(v) for v in (c.pose(3) if c.st[3][0]==0 else p.cur(3)[1])); C=[v for v in graph_q(q0,6)]; 
    C=[v for v in C if v[3][1]-v[3][0]>=20 and v[2]>-66 and v[0]>=3]; 
    if not C: add('noroute'); continue
    C.sort(key=lambda v:v[0]*9-v[2]-min(40,1.2*(v[3][1]-v[3][0]))+random.uniform(0,14)); R=C[0]; route=R[1]; n=len(route); print(nt,nm,info(c),'route',route,'hit pose',R[4],'win',R[3],flush=True); fail=None
    i=-1; idl=0
    while i<n-1:
        i+=1; ch=route[i]; last=i==n-1; Pt=1.195-.027*(n-1-i)
        while c.st[3][0]!=0 and c.p()<1.25:
            if c.p()<Pt-.022: act(True)
            else: T1=c.T()+300; p.Tend={1:T1,2:T1,3:T1}; a=p.plan()[0][0]; p.turn(a if a>=0 else 0)
        q0=c.pose(3); Td=c.next(3)
        while c.T()<Td-(76 if last else 56):
            if c.p()<Pt-.022: act(True)
            else: T1=c.T()+300; p.Tend={1:T1,2:T1,3:T1}; a=p.plan()[0][0]; p.turn(a if a>=0 else 0)
            if c.st[3][0]!=0: break
        Td=c.next(3)
        if Td is None: fail='state'; break
        if last and c.p()<1.185: fail='far'; print('  far',info(c)); break
        if last and c.p()>1.262: fail='toofar'; print('  toofar',info(c)); break
        U=c.save('r0%d'%(nt*10+i) if last else 'r0'); keep=None; kid=None; ok=False; pe=c.pend
        if last: pickle.dump(U,open('%s_L%d.p'%(tag,nt),'wb')); print('   LAST',info(c),'Td',Td,'view',[round(v,2) for v in view(c.e)[1:]],'D',c.e.w(0x80382BFC),'%.0fs'%(time.time()-t),flush=True); json.dump([R[0],list(R[1]),R[2],list(R[3]),R[4],R[5],Td],open('%s_L%d.json'%(tag,nt),'w')); ok=True; break
        N=40 if last else 24
        for k in range(N):
            c.load(U); c.pend=pe
            if last:
                n0=len(c.ev); m=random.randint(0,36)
                for j in range(m): c.step('R' if random.random()<.3 else '',raw=True)
                r=shoot(c,p,3,verbose=0,tmin=Td+R[3][0]+2,maxn=80)
                if not r or r>Td+R[3][1]+4: add('late' if r else 'nothrow'); continue
                while c.T()<Td+14 : c.step(raw=True)
                x=chosen(Td,q0)
                if x!=ch: add('last%s'%x); continue
                while c.T()<r+3: c.step(raw=True)
                h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]; fs=[F1(*c.pose(1)[:2]),F2(*c.pose(2)[:2]),F3(*c.pose(3))]
                if not h: add('miss'); continue
                print('   HIT',h[0][0],info(c),[round(v) for v in fs],'%.0fs'%(time.time()-t),flush=True); add('hit')
                if fs[2]>-85: pickle.dump(c.save('k%d_%d'%(nt,k)),open('%s_%d_%d.p'%(tag,nt,k),'wb')); add('SAVED'); ok=True
            else:
                while c.T()<Td+13: act(c.p()<Pt-.02 and random.random()<.8)
                x=chosen(Td,q0)
                if x!=ch:
                    add('c%s'%x)
                    if x is None and c.st[3][0]==0 and kid is None: kid=(c.save('r2'),c.pend)
                    if k>=7 and kid and not keep: break
                    continue
                v=g12v(); e=min(v)
                if keep is None or e>keep[0]: keep=(e,c.save('r1'),c.pend)
                if e>-130: break
            if time.time()-t>lim+40: break
        if last: 
            if not ok: fail='noshot'
        elif keep: c.load(keep[1]); c.pend=keep[2]; print('   step',i,ch,'tries',k+1,info(c),'v12 %.0f'%keep[0],'%.0fs'%(time.time()-t),flush=True)
        if not last and not keep and kid and idl<6: c.load(kid[0]); c.pend=kid[1]; idl+=1; i-=1; continue
        if not last and (not keep or keep[0]<-260): fail='step%d'%i; break
        if time.time()-t>lim+40: break
    if last and ok: fail='L'
    if fail: add(fail)
    print('  ',nt,fail,cnt,'%.0fs'%(time.time()-t),flush=True)
c.e.close()
