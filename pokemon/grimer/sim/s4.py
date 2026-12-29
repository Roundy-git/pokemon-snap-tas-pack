# after ball 3: vary R ticks / delay, record real photos around the swell, re-aim each in the scorer
import sys; ARG=sys.argv[:]; 
from p6 import *; from sh4 import aimzoom,getp,info4; import random
srcs,tag,lim=ARG[1].split(','),ARG[2],float(ARG[3]); t=time.time()
c=C3(tag,GO); c.pair=True; out={}
seed=int(ARG[4]); random.seed(seed); nt=0
while time.time()-t<lim:
    nm=srcs[nt%len(srcs)] if seed%2 else random.choice(srcs); S0=pickle.load(open(nm+'.p','rb')); nt+=1; c.load(S0); h3=[e[0] for e in c.ev if e[1]==3 and e[2]==3][-1]; c.sn=0; k=random.choice((2,3,3,4)); seq=[]; c.pair=True
    for i in range(k):
        a=random.choice((0,1,1)); g=random.choice((0,0,0,1)); seq.append((a,g))
        for j in range(16): c.step('R' if (a and j<2) else '')
        for j in range(g): c.step('',raw=True)
    m=random.choice((0,0,1,2,3,4)); seq.append(m)
    for j in range(m): c.step('R',raw=True)
    x=y=0; k=0; W0=c.save('w%d'%nt); got=0
    while c.T()<h3+110:
        E,yw,pt=wview(c); q=c.pose(3); dx,dz=q[0]-E[0],q[1]-E[2]; ya=math.atan2(dx,dz); pi=math.atan2(620+250-E[1],math.hypot(dx,dz))
        x,y,X,Y=aimzoom(c,ya,pi,0,x,y); c.step('Z',X,Y,raw=True); k+=1
        if c.T()>=h3+101 and k>14 and c.T()%2==0:
            U=c.save('pp'); p0=getp(c.e); c.step('Z A',raw=True); c.step('Z A',raw=True)
            for _ in range(12): c.step('Z',raw=True)
            g=getp(c.e); ch=[i for i in range(8) if g[i*0x3a0:(i+1)*0x3a0]!=p0[i*0x3a0:(i+1)*0x3a0]]; T=c.T(); c.load(U)
            if ch: out[(nm,nt,str(seq),c.T()-h3,round(c.p(),4))]=g[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0]; got+=1
    pickle.dump(W0,open('%s_w%d.p'%(tag,nt),'wb')); pickle.dump(out,open(tag+'.ph','wb')); print(nm,nt,seq,'photos',got,info(c),[round(v,2) for v in wview(c)[1:]],'%.0fs'%(time.time()-t),flush=True)
c.e.close()
