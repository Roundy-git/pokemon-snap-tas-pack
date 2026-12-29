from p5 import *
src,dst,Tp,v=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); t=time.time(); lim=100
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); c.pend=0
p=P5(c,W=(1500,1200,1000)[v%3],H=20,skill=.9,nmax=4,lamn=(.5,1.,.2)[v%3]); p.Tend={1:Tp,2:Tp,3:c.T()-1}
S3=lambda b:round(F3(*c.pose(b)))
def yaw3(): E,_,_=wview(c); q=c.pose(3); return math.atan2(q[0]-E[0],q[1]-E[2])
hits=[c.T()-4]; c.sn=(c.sn+15)//16*16
for k in range(1,3):
    recover(c); 
    while 1:
        d=abs((view(c.e)[1]-yaw3()+math.pi)%(2*math.pi)-math.pi)
        if d<.95 and c.T()>=hits[-1]+2: break
        p.turn(p.plan()[0][0])
    n0=len(c.ev); S=c.save('t%d'%k); r=shoot(c,p,3)
    if not r: c.load(S); p.turn(0); p.turn(0); r=shoot(c,p,3)
    if not r: print('fail'); sys.exit()
    while c.T()<r+4: c.step(raw=True)
    h=[e for e in c.ev[n0:] if e[1]==3]; hits.append(r); print('hit',k+1,'exp',r,h,info5(c,p),'pose3',[round(x,2) for x in c.pose(3)],'%.0fs'%(time.time()-t),flush=True)
    c.pend=0; pickle.dump(c.save('t%d'%(k+1)),open(dst+'_%d.p'%(k+1),'wb'))
c.e.close()
