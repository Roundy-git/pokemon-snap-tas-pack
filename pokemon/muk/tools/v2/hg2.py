from p5 import *; from f2n import F2N; import random
tag,seed,lim,srcs=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4].split(','); t=time.time(); random.seed(seed)
class CR(C3):
    RS=()
    def step(c,b='',x=0,y=0,raw=False):
        if c.T() in c.RS and 'R' not in b.split(): b=(b+' R').strip()
        C3.step(c,b,x,y,raw)
c=CR(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.load(pickle.load(open(srcs[0]+'.p','rb'))); c.pair=True; p=P5(c,W=50,H=6); g=c.gw(2); c.mk[2]=1; W=c.gw(2); c.mk[2]=0
val=lambda u:F2N(*u)+6*sum(int(W.walk(u,h)[0])<12 for h in range(3)); nt=0; cnt={}; SV={s:pickle.load(open(s+'.p','rb')) for s in srcs}; best=-99; PL={}
while time.time()-t<lim:
    s=srcs[nt%len(srcs)]; nt+=1; c.RS=(); c.load(SV[s]); c.pend=0; n0=len(c.ev); td,ps=p.cur(2); ps=tuple(map(float,ps)); T0=c.T()
    if s not in PL: PL[s]=sorted([(val(tuple(map(float,g.walk(ps,ch,m)[1]))),ch,m) for ch in range(3) for m in range(2,60,2)],reverse=True); print(s,'td',td-T0,[(round(a[0]),a[1],a[2]) for a in PL[s][:5]],flush=True)
    B=PL[s][0]; tm=td+B[2]-random.choice((0,1,2))
    k=random.randint(0,10); c.RS=set(random.sample(range(T0+1,td-1),k)); c.sn=(c.sn+15)//16*16
    T1=c.T()
    while c.T()<T1+16: c.step('C_Right' if c.T()<T1+2 else '',raw=True)
    r=shoot(c,p,2,verbose=0,tmin=tm,maxn=60)
    if not r: cnt['nothrow']=cnt.get('nothrow',0)+1; continue
    while c.T()<r+4: c.step(raw=True)
    h=[e for e in c.ev[n0:] if e[1]==2 and e[2]==3]; u=tuple(map(float,c.pose(2)))
    if not h: cnt['miss']=cnt.get('miss',0)+1; continue
    v=val(u); cnt['hit']=cnt.get('hit',0)+1
    if v>-9: print(s,nt,'val %.0f F %.0f'%(v,F2N(*u)),[round(x,2) for x in u],'hit',h[0][0],'aimed',tm,info(c),'%.0fs'%(time.time()-t),flush=True); c.RS=(); pickle.dump(c.save('k%d'%nt),open('%s_%d.p'%(tag,nt),'wb'))
print(nt,cnt); c.e.close()
