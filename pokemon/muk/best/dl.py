from p5 import *; import os
src,dst,Tp,lim,goal,W,H,P1,Tt=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),float(sys.argv[8]),int(sys.argv[9]); sk=float(sys.argv[10]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P5(c,W=W,H=H,skill=sk,nmax=4); T0=c.T(); p0=c.p(); p.Tend={1:Tp,2:Tp,3:Tp-25}; c.sn=(c.sn+15)//16*16; c.pend=0
def plan(ban):
    want=p0+(P1-p0)*(c.T()-T0)/max(1,Tt-T0); p.lamn=1. if c.p()>want+.004 else .4 if c.p()>want-.004 else -.3
    p.H=max(6,min(H,(Tp-c.T())//16+2)); p.ban=ban; a=p.plan()[0][0]; p.ban=0; return a,sum(p.best.values()),dict(p.best)
a,E,_=plan(0); E0=E; req=lambda: E0-6+(goal-E0+6)*max(0,min(1,(c.T()-T0)/(Tt-T0)))**1.5; print('start',c.T(),round(E),flush=True)
st=[[c.save('d0'),0,0,0]]; nb=n=0; cur=True; top=None
while time.time()-t<lim and st:
    s=st[-1]
    if not cur: c.load(s[0]); c.pend=s[1]
    cur=False
    if s[3]>=6: st.pop(); nb+=1; continue
    a,E,_=plan(s[2])
    if s[2]==0 and E<req()-1: st.pop(); nb+=1; continue
    s[2]|=1<<a; s[3]+=1; p.turn(a); n+=1; q=c.pend; _,E1,b=plan(0)
    if E1<req(): continue
    st.append([c.save('d%d'%len(st)),q,0,0]); cur=True
    if top is None or c.T()>top[0]+20: top=(c.T(),); print(c.T(),'%.4f'%c.p(),round(E1),{k:round(v) for k,v in b.items()},'turns',n,'back',nb,info(c)[16:],'%.0fs'%(time.time()-t),flush=True)
    if c.T()>=Tt-15 and abs((view(c.e)[1]+2.78+math.pi)%(2*math.pi)-math.pi)<.25:
        print('DONE',info(c),[round(f(*c.pose(b)[:k])) for f,b,k in((F1,1,2),(F2,2,2),(F3,3,3))],flush=True); pickle.dump(c.save('done'),open(dst+'.p','wb')); break
else: print('no','turns',n,'back',nb,c.T())
c.e.close()
