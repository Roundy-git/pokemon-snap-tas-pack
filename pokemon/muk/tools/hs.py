from p5 import *; import os, random
src,tag,seed,lim=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); t=time.time(); random.seed(seed)
W=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def F3i(x,z,y): cd=math.atan2(-522-x,3790-z); e=abs(W(y-cd)); return F3(x,z,cd)-(0 if e<.2 else (e-.2)*2000)
class CR(C3):
    RS=()
    def step(c,b='',x=0,y=0,raw=False):
        if raw and c.T() in c.RS and 'R' not in b.split(): b=(b+' R').strip()
        C3.step(c,b,x,y,raw)
c=CR(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); c.pend=0
p=P5(c,W=600,H=20,skill=.9,nmax=1); S0=c.save('s0'); n0=len(c.ev); nt=0; res=[]; cnt={}
while time.time()-t<lim:
    c.RS=(); c.load(S0); c.pend=0; nt+=1; ok=0
    for k in range(20):
        p.turn(random.choice((0,0,0,1))); s=c.st[3]
        if s[0]>1: break
        # the next decision, where it is taken from, and the best moment to be hit after it
        td,ps=p.cur(3); ps=tuple(map(float,ps)); best=max(((F3i(*map(float,c.w[3].walk(ps,ch,n)[1])),ch,n) for ch in range(3) for n in range(3,60,3)))
        if best[0]>-32 and 54<=td+best[2]-c.T()<78: ok=1; break
    if not ok: cnt['no']=cnt.get('no',0)+1; continue
    tm=td+best[2]
    if tm-c.T()<55: cnt['late']=cnt.get('late',0)+1; continue
    a=random.randint(0,6); s=random.randint(c.T()+1,td-3); c.RS=set(range(s,min(s+a,td)))|{-1}; T1=c.T(); p1=c.p()
    r=shoot(c,p,3,verbose=0,tmin=tm,maxn=95)
    if not r: cnt['nothrow']=cnt.get('nothrow',0)+1; continue
    c.RS=()
    while c.T()<r+3: c.step(raw=True)
    h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]; q=c.pose(3); f=F3i(*q)
    if not h: cnt['miss']=cnt.get('miss',0)+1; continue
    cnt[('walk' if any(e[1]==3 and e[2]==1 and e[0]>=td-3 for e in c.ev[n0:]) else 'idle')]=cnt.get(('walk' if any(e[1]==3 and e[2]==1 and e[0]>=td-3 for e in c.ev[n0:]) else 'idle'),0)+1
    if f>-60:
        p.Tend={1:22020,2:22020,3:c.T()-1}; p.H=20; p.plan(); print(nt,'F3i %.0f'%f,[round(v,2) for v in q],{k:round(v) for k,v in p.best.items()},'hit',h[0][0],'plan',tm,best[1:],'p%.4f'%c.p(),'pan p',round(c.p()-p1,4),info(c)[16:60],'%.0fs'%(time.time()-t),flush=True)
        pickle.dump(c.save('k%d'%nt),open('%s_%d.p'%(tag,nt),'wb'))
print('tries',nt,cnt); c.e.close()
