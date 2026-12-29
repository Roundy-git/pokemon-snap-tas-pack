# after ball 3: vary R ticks / delay, record real photos around the swell, re-aim each in the scorer
import sys; ARG=sys.argv[:]; 
from p6 import *; from sh4 import aimzoom,getp,info4; import random
srcs,tag,lim=ARG[1].split(','),ARG[2],float(ARG[3]); VR=[int(v) for v in ARG[4].split(',')]; VD=[int(v) for v in ARG[5].split(',')]; t=time.time()
c=C3(tag,GO); c.pair=True; out={}
for nm in srcs:
    S0=pickle.load(open(nm+'.p','rb')); c.load(S0); h3=[e[0] for e in c.ev if e[1]==3 and e[2]==3][-1]
    for r in VR:
        for d in VD:
            if time.time()-t>lim: break
            c.load(S0); 
            for i in range(d): c.step(raw=True)
            for i in range(r): c.step('R',raw=True)
            x=y=0; k=0
            while c.T()<h3+111:
                E,yw,pt=wview(c); q=c.pose(3); dx,dz=q[0]-E[0],q[1]-E[2]; ya=math.atan2(dx,dz); pi=math.atan2(620+250-E[1],math.hypot(dx,dz))
                x,y,X,Y=aimzoom(c,ya,pi,0,x,y); c.step('Z',X,Y,raw=True); k+=1
                if c.T()>=h3+100 and k>14 and c.T()%2==0:
                    U=c.save('pp'); p0=getp(c.e); c.step('Z A',raw=True); c.step('Z A',raw=True)
                    for _ in range(12): c.step('Z',raw=True)
                    g=getp(c.e); ch=[i for i in range(8) if g[i*0x3a0:(i+1)*0x3a0]!=p0[i*0x3a0:(i+1)*0x3a0]]; T=c.T(); c.load(U)
                    if ch: out[(nm,r,d,c.T()-h3,round(c.p(),4))]=g[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0]
            pickle.dump(out,open(tag+'.ph','wb'))
            print(nm,'R',r,'d',d,'photos',len(out),info(c),[round(v,3) for v in wview(c)[1:]],'%.0fs'%(time.time()-t),flush=True)
pickle.dump(out,open(tag+'.ph','wb')); c.e.close()
