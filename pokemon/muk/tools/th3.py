from p5 import *
src,dst,Tp,delay=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P5(c,W=1500,H=20,skill=.9,nmax=4); p.Tend={1:Tp,2:Tp,3:Tp-360}
def yaw3(): E,_,_=wview(c); q=c.pose(3); return math.atan2(q[0]-E[0],q[1]-E[2])
df=lambda:abs((view(c.e)[1]-yaw3()+math.pi)%(2*math.pi)-math.pi)
print('start T',c.T(),'view',[round(v,2) for v in view(c.e)[1:]],'yaw to 3 %.2f'%yaw3(),info5(c,p))
for i in range(delay): c.step(raw=True)
n0=len(c.ev); r=shoot(c,p,3,verbose=1); print(r)
while c.T()<(r or 0)+4: 
    c.step(raw=True)
q=c.pose(3); print('delay',delay,'hit',[e for e in c.ev[n0:] if e[1]==3],'pose',[round(v,2) for v in q],'F3 %.0f'%F3(*q),'p%.4f'%c.p(),'%.0fs'%(time.time()-t)); pickle.dump(c.save('h1'),open(dst+'.p','wb')); c.e.close()
