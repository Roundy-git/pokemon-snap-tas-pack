# from ball 1 landed: balls 2 and 3, keep Grimer 3's facing
from p6 import *; import random
srcs,tag,seed,lim=sys.argv[1].split(','),sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); random.seed(seed); t=time.time()
GAP=int(sys.argv[5]); c=C3(tag,GO); c.pair=True; S=[(s,pickle.load(open(s+'.p','rb'))) for s in srcs]; p=P5(c,W=300,H=14,skill=.8,nmax=1); nt=0; cnt={}
while time.time()-t<lim:
    nt+=1; nm,s=random.choice(S); c.load(s); c.pend=0; q0=c.pose(3); hs=[[e[0] for e in c.ev if e[1]==3 and e[2]==3][-1]]; ok=True
    for k in(1,2):
        g=random.choice((10,16,22))
        while c.T()<hs[-1]+g: c.step(raw=True)
        n0=len(c.ev); m=random.randint(0,12); [c.step("R" if random.random()<.4 else "",raw=True) for _ in range(m)]; r=shoot(c,p,3,verbose=0,tmin=hs[-1]+GAP)
        if not r: ok='nothrow%d'%k; break
        while c.T()<r+3: c.step(raw=True)
        h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]
        if not h: ok='miss%d'%k; break
        hs.append(h[-1][0]); q=c.pose(3)
        if F3(*q)<-120: ok='turned%d'%k; break
    if ok is not True: cnt[ok]=cnt.get(ok,0)+1; continue
    U=c.save('u'); n1=len(c.ev)
    for _ in range(52): c.step(raw=True)
    v=(c.P[3]['nh'],hex(c.P[3]['anim'])[-4:],round(c.P[3]['at'],1)); c.load(U)
    f=[round(F(*v)) for F,v in((F1,c.pose(1)[:2]),(F2,c.pose(2)[:2]),(F3,c.pose(3)))]; pickle.dump(c.save('n%d'%nt),open('%s_%d.p'%(tag,nt),'wb'))
    print(nt,nm,'hits',hs,'after52',v,'F',f,info(c),'cam',[round(v,2) for v in view(c.e)[1:]],'%.0fs'%(time.time()-t),flush=True)
print('tries',nt,cnt); c.e.close()
