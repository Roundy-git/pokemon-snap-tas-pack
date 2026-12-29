from plan import *
g1=GW(950,-200,130,(500,2900,-1200,800)); g2=GW(765,1560,40,(650,2300,1100,1950))
c=Ctl('dg','/srv/bz/w/n200.State',{1:g1,2:g2}); c.load(pickle.load(open('e.p','rb'))); p=Planner(c,30,9,4); t=time.time()
while time.time()-t<50:
    a,sc=p.plan(); T0=c.T(); s=c.e.w(SEED); W={b:p.cur(b) for b in c.w if c.st[b][0]<2}; due=[(t_,b,q) for b,(t_,q) in W.items() if t_<=T0+15]
    log=[]
    sd=s
    for i in range(16):
        c.step('R' if a[0] and i==0 else ''); s2=c.e.w(SEED); log.append((c.T()-T0,draws(sd,s2))); sd=s2
    for t_,b,q in due:
        x=c.st[b]; d=None
        if x[0]==1:
            o=c.P[b]; best=min((math.hypot(p.c.w[b].walk(q,ch,max(1,c.T()-x[2]+1))[1][0]-o['x'],p.c.w[b].walk(q,ch,max(1,c.T()-x[2]+1))[1][1]-o['z']),ch) for ch in range(3)); d=best[1]
        act=-1 if x[0]==0 else d
        ms=[m for m in range(0,70) if outcome(adv(s,m))[0]==act]
        print('R',a[0],'td-T0',t_-T0,'pred m',4*max(0,t_-1-T0)*a[0],'got',act,'startT-T0',x[2]-T0,'match',ms[:22],'log',[k for k in log if k[1] not in(4,8)] if a[0] else [k for k in log if k[1]],flush=True)
c.e.close()
