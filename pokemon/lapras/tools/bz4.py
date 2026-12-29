from ride import *
lg,X=pickle.load(open('/srv/lp/ride2.p','rb')); W='/srv/bz/w/'
r=Ride('r4',W+'p3.State',X=list(X)); e=r.e; base=len(lg)
while r.ls()<6740:
    tgt=None
    if r.mt()>5.5 and r.ls()%2==0:
        L=r.scan(); tgt=r.at(L[5],up=430) if 5 in L else None
        if tgt: r.T=tgt
    r.step('Z',tgt)
# settle
e.save(W+'p4.State'); pickle.dump((lg+r.log,list(r.X),r.sx,r.sy),open('/srv/lp/ride4.p','wb')); sx,sy=r.sx,r.sy
O={}
for n in range(24,64,2):
    e.load(W+'p4.State'); e.c={}; r.sx,r.sy=sx,sy; r.X=None
    for i in range(n): r.step('Z')
    r.scan(); S=r.S; l=r.ls(); t={k:p['t'] for k,p in r.lap().items()}
    for i in range(3): r.step('Z A')
    for i in range(6): r.step('Z')
    c=[e.w(0x800B0598+0x3a0*i) not in(0,0xfe000000) for i in range(5)]
    O[n]=(l,t,S['eye'],e.rd(0x800B0598+0x3a0*2,0x3a0)); print(n,l,t,c,round(r.mt(),3),flush=True)
pickle.dump(O,open('/srv/lp/rec4.p','wb')); e.close()
