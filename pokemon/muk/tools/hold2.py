from p5 import *
src,dst,Tp,v=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); c.pend=0
p=P5(c,W=1000,H=13,skill=.9,nmax=4,lamn=1.); p.Tend={1:Tp,2:Tp,3:c.T()-1}; c.sn=(c.sn+15)//16*16; mk=0
while c.T()<21690 and time.time()-t<95:
    advance(p); print('F2 %.0f F1 %.0f'%(F2(*c.pose(2)[:2]),F1(*c.pose(1)[:2])),c.T(),'%.4f'%c.p(),p.best,[round(x,2) for x in c.pose(1)],[round(x,2) for x in c.pose(2)],'%x'%c.P[3]['anim'],c.mk.get(3),'3:',[round(x,2) for x in c.pose(3)],'%.0fs'%(time.time()-t),flush=True)
    if c.mk.get(3) and not mk: mk=c.T(); print('MUK by',mk); pickle.dump(c.save('m'),open(dst+'m.p','wb'))
pickle.dump(c.save('e'),open(dst+'e.p','wb')); print('events',c.ev[-12:]); c.e.close()
