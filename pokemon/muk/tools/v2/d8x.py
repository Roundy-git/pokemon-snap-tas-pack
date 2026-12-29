from p6 import *; import os, p6 as p5
_F=p5.F3
def F3i(x,z,y): cd=math.atan2(-522-x,3790-z); e=abs((y-cd+math.pi)%(2*math.pi)-math.pi); return _F(x,z,cd%(2*math.pi))-(0 if e<.21 else min(150,(e-.21)*1500))
p5.F3=F3i; F3=F3i
src,dst,Tp,lim,goal,W,H,P1,Tt=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),float(sys.argv[8]),int(sys.argv[9]); sk=float(sys.argv[10]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P5(c,W=W,H=H,skill=sk,nmax=int(os.environ.get('NM','1'))); T0=c.T(); p0=c.p(); p.Tend={1:Tp,2:Tp,3:int(os.environ['T3'])}; NM=int(os.environ.get('NM','1')); LN=float(os.environ.get('LN','3')); c.sn=(c.sn+15)//16*16; c.pend=0
for _ in range(0):
    if c.mk.get(3) and c.st[3][0]<2: break
    p.turn(0)
print('ready',info(c),flush=True); c.sn=(c.sn+15)//16*16; T0=c.T(); p0=c.p()
def plan(ban):
    want=p0+(P1-p0)*min(1,(c.T()-T0)/float(os.environ.get('TR','900'))); p.lamn=LN if c.p()>want+.004 else float(os.environ.get('LF','0')); p.lamr=float(os.environ.get('LR','1.5'))
    p.H=max(6,min(H,(Tp-c.T())//16+2)); p.ban=ban; a=p.plan()[0][0]; p.ban=0; return a,p.best[1]+p.best[2]+p.best[3],dict(p.best)
a,E,_=plan(0); E0=float(os.environ.get('E0',E)); req=lambda: E0-9+(goal-E0+9)*max(0,min(1,(c.T()-T0)/(Tt-T0)))**float(os.environ.get('RX','2.5')); print('start',c.T(),round(E),flush=True)
st=[[c.save('d0'),0,0,0]]; nb=n=0; cur=True; top=None
while time.time()-t<lim and st:
    s=st[-1]
    if not cur: c.load(s[0]); c.pend=s[1]
    cur=False
    if s[3]>=7: st.pop(); nb+=1; continue
    a,E,_=plan(s[2])
    if s[2]==0 and E<req()-1: st.pop(); nb+=1; continue
    if a<0 or s[2]>>a&1: st.pop(); nb+=1; continue
    s[2]|=1<<a; s[3]+=1; tight_turn(p,a); n+=1; q=c.pend; _,E1,b=plan(0)
    if E1<req() or (c.mk.get(3) and c.st[3][0]<2 and F3i(*p.cur(3)[1])<-48) or F2N(*p.cur(2)[1])<-26: continue
    st.append([c.save('d%d'%len(st)),q,0,0]); cur=True
    if top is None or c.T()>top[0]+20: top=(c.T(),); print(c.T(),'%.4f'%c.p(),round(E1),{k:round(v) for k,v in b.items()},'turns',n,'back',nb,info(c)[16:],'%.0fs'%(time.time()-t),flush=True)
    if len(st)%8==0: pickle.dump(st[-1][0],open(dst+'_p.p','wb'))
    if c.T()>=Tt-15:
        print('DONE',info(c),[round(f(*c.pose(b)[:k])) for f,b,k in((F1,1,2),(F2N,2,3),(F3,3,3))],flush=True); pickle.dump(c.save('done'),open(dst+'.p','wb')); break
else: print('no','turns',n,'back',nb,c.T())
c.e.close()
