from p5 import *; import os, random
src,tag,Tp,seed,lim=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); t=time.time(); random.seed(seed)
class CR(C3):
    RS=(); 
    def step(c,b='',x=0,y=0,raw=False):
        if raw and c.T() in c.RS and 'R' not in b.split(): b=(b+' R').strip()
        C3.step(c,b,x,y,raw)
        if c.RS!=() and c.T()>=21394 and (c.st[3][0]==0 or c.pose(3)[2]<1.0 and 0): raise ValueError
        if c.RS!=() and c.T()>=21402 and abs(c.pose(3)[2]-.3)>1.: raise ValueError
c=CR(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); c.pend=0
p=P5(c,W=600,H=22,skill=.9,nmax=4,lamn=1.); S0=c.save('s0'); T0=c.T(); n0=len(c.ev); res={}; nt=0; cnt={}
while time.time()-t<lim:
    c.RS=(); c.load(S0); c.pend=0; nt+=1; a=random.randint(0,1)+2*random.randint(0,7); p.turn(a)
    w0=random.randint(0,5); w1=random.randint(0,w0); [c.step('R' if i<w1 else '',raw=True) for i in range(w0)]
    y1=c.pose(1)[2]
    if c.T()<21370: [c.step(raw=True) for i in range(21370-c.T()) if c.T()<21370]
    y1=c.pose(1)[2]; k1=c.st[1][0]
    if not(k1==1 and y1>5.075): cnt[(k1,y1>5.075)]=cnt.get((k1,y1>5.075),0)+1; continue
    a=random.randint(0,7); s=random.randint(c.T()+1,21386); RS=set(range(s,min(s+a,21388))); a2=random.randint(0,5); s=random.randint(21392,21406); RS|=set(range(s,s+a2)); c.RS=RS
    RS.add(-1); c.RS=RS
    d=random.randint(0,int(sys.argv[6]))
    try:
        for i in range(d): c.step(raw=True)
        r=shoot(c,p,3,verbose=0)
        if not r: continue
        while c.T()<max(r+3,21416): c.step(raw=True)
    except ValueError: continue
    c.RS=(); h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]
    if not h: print('miss',d,a,[round(x,2) for x in c.pose(3)]); continue
    f3=F3(*c.pose(3)); p.Tend={1:Tp,2:Tp,3:c.T()-1}; p.plan(); s=p.best[1]+p.best[2]+f3
    k=(round(c.st[2][3]),round(c.pose(2)[2],1),round(f3/3))
    if k not in res or s>res[k]: res[k]=s; pickle.dump(c.save('k%d'%nt),open('%s_%d.p'%(tag,nt),'wb')); print(nt,'sum %.0f'%s,'F3 %.0f'%f3,p.best,'hit',h[0][0],'p%.4f'%c.p(),'d',d,'R',len(RS),info(c),'%.0fs'%(time.time()-t),flush=True)
print('tries',nt,cnt); c.e.close()
