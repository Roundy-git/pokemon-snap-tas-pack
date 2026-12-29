from p5 import *
import random
src,dst,Tp,lim,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); t=time.time(); random.seed(seed)
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; S0=pickle.load(open(src+'.p','rb')); c.load(S0); p=P5(c,W=1500,H=34,skill=.9,nmax=4); Ta=Tp-340; Tt=Ta-55; P1=1.222; best=-999; T0=c.T(); p0=c.p(); L=[]
while time.time()-t<lim:
    c.load(S0); c.pend=0; p.Tend={1:Tp,2:Tp,3:Ta-20}; p.wt={3:random.choice((1,1.3))}; p.W=random.choice((900,1300,1700)); h0=random.choice((26,34)); 
    for i in range(random.randrange(0,3)): p.turn(random.randrange(4))
    nt=nn=0
    while c.T()<Tt-15:
        want=p0+(P1-p0)*(c.T()-T0)/max(1,Tt-T0); p.lamn=1. if c.p()>want+.004 else .3 if c.p()>want-.004 else -.8
        p.H=max(8,min(h0,(Tp-c.T())//16+2)); v=advance(p); nt+=p.tries; nn+=1; print('   ',c.T(),'%.4f'%c.p(),round(v),p.best,p.tries,'%.0fs'%(time.time()-t),flush=True)
        # give up early when the third one can no longer be right
        if c.T()>Tt-120 and p.best[3]<-60: break
    p.plan(); s=sum(p.best.values()); L.append((s,dict(p.best))); f=c.T()>=Tt-15
    print('%.0fs'%(time.time()-t),s,'done' if f else 'cut',info5(c,p),flush=True)
    if f and s>best: best=s; pickle.dump(c.save('best'),open(dst+'.p','wb'))
c.e.close(); print('best',best)
