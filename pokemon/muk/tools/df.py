from p5 import *; import os
src,dst,Tp,lim,thr,W,H,P1=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),float(sys.argv[8]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P5(c,W=W,H=H,skill=.9,nmax=4); Ta=Tp-340; Tt=Ta-55; T0=c.T(); p0=c.p(); p.Tend={1:Tp,2:Tp,3:Ta+int(os.environ.get('D3','5'))}
def plan(ban):
    want=p0+(P1-p0)*(c.T()-T0)/max(1,Tt-T0); p.lamn=1. if c.p()>want+.004 else .3 if c.p()>want-.004 else -.8
    p.H=max(8,min(H,(Tp-c.T())//16+2)); p.ban=ban; a=p.plan()[0][0]; p.ban=0; return a,sum(p.best.values()),dict(p.best)
a,E,_=plan(0); goal=thr; E0=E; req=lambda: E0-12+(goal-E0+12)*max(0,min(1,(c.T()-T0)/(Tt-T0)))**1.3; print('start',c.T(),round(E),'thr',thr,flush=True)
st=[[c.save('df0'),0,0,0]]; deep=0; nb=0; n=0; cur=True
while time.time()-t<lim and st:
    s=st[-1]
    if not cur: c.load(s[0]); c.pend=s[1]
    cur=False
    if s[3]>=5: st.pop(); nb+=1; continue
    a,E,_=plan(s[2])
    if E<req(): st.pop(); nb+=1; continue
    s[2]|=1<<a; s[3]+=1; p.turn(a); n+=1; q=c.pend; _,E1,b=plan(0)
    if E1<req(): continue
    st.append([c.save('df%d'%len(st)),q,0,0]); cur=True
    if len(st)>deep and len(st)%4==0 or c.T()>=Tt-60: deep=len(st); print(c.T(),'%.4f'%c.p(),round(E1),b,'turns',n,'back',nb,'%.0fs'%(time.time()-t),flush=True)
    if c.T()>=Tt-15:
        print('DONE',info5(c,p),flush=True); pickle.dump(c.save('done'),open(dst+'.p','wb')); break
else: print('no: deepest',deep,'turns',n,'back',nb)
c.e.close()
