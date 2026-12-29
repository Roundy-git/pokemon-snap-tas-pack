# live.py state planfile k out : play the first k throws in the game, write the synced world and the rest of the plan
from feed import *
n,f,k,o=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0
A,di,bt=r[1],r[2],r[3]; back=int(sys.argv[5]) if len(sys.argv)>5 else 0
if k<len(A) : L,z=steps(w,A[:k])
else: L,z=steps(w,A,di,bt); LL=L; L=L[:len(L)-back]
N0=len(L)
if k>=len(A): L=LL[:N0+4]
if k<len(A): LL,_=steps(w,A,di,bt); L=LL[:N0+4]
ZS=[cpw(w)]
for u in L: q=cpw(ZS[-1]); wstep(q,*u); ZS.append(q)
g=G('lv'+o,100); g.load(n); t0=time.time(); i=0
ZE,i,note=feed(g,ZS[0],L,o,70,Nmin=N0)
print('steps',i,'of',N0,'notes',[x for x in note if len(x)==3 and x[1]=='throw'][-3:],'last',g.last)
if i<N0: print(note[-4:])
if g.last>.02 or i<N0: print('NOT SYNCED')
Z=cpw(ZS[i]); C.memmove(C.byref(Z.c),C.byref(g.z),C.sizeof(g.z)); of=OFFW[5]; bad=0
g.save(o); PL=(steps(w,A,di,bt)[0]+[(0,0,0)]*30)[i:i+26]; SS={}; q=cpw(ZS[i]); SS[q.c.t]=cpw(q)
b_=cpw(ZS[i-1]) if i else None
if b_ is not None: SS[b_.c.t]=b_
for u in PL: wstep(q,*u); SS[q.c.t]=cpw(q)
V=lambda z:sorted(z.v,key=lambda v:v.seq); D=[[],[],[]]; t1=g.z.t; s_inp=len(g.inp); zc=cpy(g.z)
while g.z.t-t1<16:
    u=PL[g.z.t-t1]
    if g.step(bn(u[0]),*u[1:])!=1: continue
    for c,a in enumerate(mons3(g)):
        O=[]
        for l in (0,1,-1):
            y=SS.get(g.z.t-l)
            if y is None: continue
            v=V(y)[c]
            if v.an!=AK[a['an']]: continue
            O.append((math.hypot(a['x']-of[0]-v.x,a['z']-of[1]-v.z)+(.0 if l==0 else .3 if l==1 else .6),a['x']-of[0]-v.x,a['z']-of[1]-v.z,l,a['at']-v.at,(a['yaw']-v.yaw+math.pi)%(2*math.pi)-math.pi))
        if O: D[c].append(min(O))
for v,d in zip(V(Z),D):
    if not d: print('  NOTHING MATCHES',SN[v.st]); continue
    m_=lambda k:float(np.median([x[k] for x in d])); dx,dz,dy=m_(1),m_(2),m_(5); print('  off',round(dx,1),round(dz,1),'turn',round(dy,2),'steps matched at',[sum(x[3]==l for x in d) for l in (0,1,-1)],'time',round(m_(4),1),SN[v.st],round(v.at,1),'%d of 16'%len(d))
    if 0: v.x+=dx; v.z+=dz
    if 0: v.yaw+=dy
g.load(o)
Z.nrand=0; print([(t['id'],t['st'],[round(a-b) for a,b in zip(t['p'],(of[0],0,of[1]))]) for t in g.items()],'sim',[(q.kind,q.state,[round(v) for v in q.pos]) for q in Z.it if q.state])
for t in g.items():   # resting apples: exact place from the game
    if t['st']==2:
        p=[a-b for a,b in zip(t['p'],(of[0],0,of[1]))]; c=min((x for x in Z.it if x.state==2 and x.kind==t['id']),key=lambda x:math.dist(x.pos[:],p),default=None)
        if c is not None and math.dist(c.pos[:],p)<40: c.pos[:]=p
open('st/w_%s.wb'%o,'wb').write(bytes(Z))
if k<len(A):
    e=i-N0; q=list(A[k])
    if e>0:
        if q[6]>=e: q[6]-=e
        elif q[0]: e-=q[6]; q[6]=17-e; q[0],q[5]=(q[0],q[5]-2) if q[5]>>1 else (0,q[5])
        else: print('CANNOT EXPRESS',e,q)
    R=(r[0],[tuple(q)]+list(A[k+1:]),di,bt); pickle.dump(R,open('rest_%s.p'%o,'wb')); L,z=steps(wb(bytes(Z)),*R[1:]); a=geo2(z); print('rest of the plan from here:',round(a[0]),a[3],a[4],'nrand',z.nrand,dsc(z))
if k>=len(A): open('st/back_%s'%o,'w').write(str(back-(i-N0))); print('left to the photo',back-(i-N0))
g.e.close()
