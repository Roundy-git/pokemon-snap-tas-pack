from p5 import *
src,dst,Tp,lim=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); W,H,sk=int(sys.argv[5]),int(sys.argv[6]),float(sys.argv[7]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P5(c,lamn=.3,W=W,H=H,skill=sk,nmax=4); Ta=Tp-340; Tt=Ta-85; p.Tend={1:Tp,2:Tp,3:Ta}
p.plan(); print(info5(c,p),'%.0fs'%(time.time()-t),flush=True); n=c.T(); p0,T0=c.p(),c.T(); P1=1.222
def go(T1):
    global n
    while time.time()-t<lim and c.T()<T1:
        want=p0+(P1-p0)*(c.T()-T0)/max(1,Tt-T0) if c.T()<Tt else 9; p.lamn=(1. if c.p()>want+.004 else .3 if c.p()>want-.004 else -.8) if c.T()<Tt else 1.
        p.turn(p.plan()[0][0])
        if c.T()-n>180: n=c.T(); print(info5(c,p),'%.0fs'%(time.time()-t),flush=True)
go(Tt-15); print('A',info5(c,p),'%.0fs'%(time.time()-t),flush=True); pickle.dump(c.save('a'),open(dst+'a.p','wb'))
def yaw3(): E,_,_=wview(c); q=c.pose(3); return math.atan2(q[0]-E[0],q[1]-E[2])
hits=[]
for k in range(3):
    if time.time()-t>lim: break
    while 1:   # face the direction from which the pan is shorter
        d=[abs((view(c.e)[1]-yaw3()+math.pi)%(2*math.pi)-math.pi)]
        if d[0]<.95 and (k==0 or c.T()>=hits[-1]-5): break
        p.turn(p.plan()[0][0])
    S=c.save('s%d'%k); r=shoot(c,p,3)
    if not r:
        c.load(S); p.turn(p.plan()[0][0]); p.turn(p.plan()[0][0]); r=shoot(c,p,3)
        if not r: print('throw failed'); break
    hits.append(r); p.Tend[3]=int(r); c.pend=0
print('throws',hits,info5(c,p)); 
while c.T()<hits[-1]+6: p.turn(p.plan()[0][0])
print('B',[e for e in c.ev if e[1]==3 and e[2]==3][-6:],info5(c,p),'%.0fs'%(time.time()-t)); pickle.dump(c.save('b'),open(dst+'b.p','wb')); c.e.close()
