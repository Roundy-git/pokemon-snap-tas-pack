from p5 import *
import random
c=C3('ac2'+sys.argv[1],{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(sys.argv[1]+'.p','rb'))); p=P5(c); random.seed(5); p.turn(0); t=time.time(); g=b=0
DL=[120,320,320,50]
while time.time()-t<42:
    a=random.choice((0,1,1,3,5,6)); r,n=a&1,a>>1; T0=c.T(); s=c.e.w(SEED); te=T0+16+n
    ev=[]
    for w in (1,2,3):
        if c.st[w][0]<2: tt,q=p.cur(w); ev.append((tt,0,w))
    tt,ps=p.dittos(); 
    for i,x in enumerate(tt): ev.append((x,1,i))
    ev=sorted(e for e in ev if e[0]<=te+1); sd=s; done=0; pr=[]; pe=getattr(c,'pend',0); cl=lambda a,b:max(0,min(a,b)); RD=lambda t:(4 if pe and t>1 else 0)+4*(cl(t-2,15+n) if r else cl(t-18,n-1) if n else 0)
    for x,k,w in ev:
        if x>te: continue
        m=max(done,RD(max(1,x-T0))); sd=adv(sd,m-done); done=m
        if k: 
            sd,v=rr(sd,400); 
            if v//100==1: sd=adv(sd,1)
            pr.append((x,'D',v//100))
        else: o,sd=outcome(sd); pr.append((x,w,o))
    sd=adv(sd,RD(17+n)-done); n0=len(c.ev); old={w:list(c.st[w]) for w in (1,2,3)}; log=[]
    S=c.save('z'); p.turn(a); end=c.e.w(SEED); 
    act={w:c.st[w][:3] for w in (1,2,3)}
    for x,w,o in pr:
        if w=='D': continue
        k=act[w]; got='idle' if k[0]==0 else 'walk'; 
        ok=(o<0)==(k[0]==0) and end==sd
        g+=ok; b+=not ok
        if not ok: print('T0',T0,'a',a,'pred',pr,'got',w,k,'final seed match',draws(sd,end,400),draws(end,sd,400))
    if not [1 for x,w,o in pr if w!='D'] and end!=sd: print('  seed off no decision T0',T0,'a',a,pr,draws(sd,end,400),draws(end,sd,400))
print('good',g,'bad',b); c.e.close()
