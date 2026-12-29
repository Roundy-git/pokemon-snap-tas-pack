from p5 import *; import os, random
src,tag,Tp,seed,lim=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); t=time.time(); random.seed(seed)
c=C3(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); c.pend=0
p=P5(c,W=700,H=22,skill=.9,nmax=4,lamn=1.)
h1=[e[0] for e in c.ev if e[1]==3 and e[2]==3][-1]; S0=c.save('ro0'); best=-999; nt=0
def wait(n,R):
    for i in range(n): c.step('R' if i in R else '',raw=True)
while time.time()-t<lim:
    c.load(S0); c.pend=0; nt+=1; hs=[];  ok=True; hs=[h1]
    for k in range(1,3):
        if k:
            while c.T()<hs[-1]+(16 if k==1 else 18): c.step(raw=True)
            m=random.randint(0,5); w=random.randint(max(m,4),9); wait(w,range(m))
        n0=len(c.ev); r=shoot(c,p,3,verbose=nt<2)
        if not r: ok=False; break
        while c.T()<r+3: c.step(raw=True)
        h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]; hs.append(h[-1][0] if h else -1)
        if nt<2: print(k,'exp',r,'got',c.ev[n0:],'p%.4f'%c.p(),[round(x,2) for x in c.pose(3)],c.P[3]['fl'],flush=True)
        if not h: ok=False; break
        if k==0 and nt<2: print('F3 %.0f'%F3(*c.pose(3)))
    if ok and min(b-a for a,b in zip(hs,hs[1:]))<46: ok=False
    if not ok: print('miss',k,hs,flush=True); continue
    f3=F3(*c.pose(3)); p.Tend={1:Tp,2:Tp,3:c.T()-1}; c.sn=(c.sn+15)//16*16; recover(c); p.plan(); s=p.best[1]+p.best[2]+f3
    kk='%d_%d'%(round(s),nt); pickle.dump(c.save('n%d'%nt),open('%s_%d.p'%(tag,nt),'wb')) if s>best-6 else None; best=max(best,s)
    print(nt,'sum %.0f'%s,'F3 %.0f'%f3,p.best,'hits',hs,info(c),'T',c.T(),'p%.4f'%c.p(),'%.0fs'%(time.time()-t),flush=True)
c.e.close()
