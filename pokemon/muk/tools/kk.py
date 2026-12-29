from p5 import *
c=C3('kk',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open('I2_4.p','rb'))); p=P5(c,W=1000,H=22,skill=.9,nmax=1); p.lamn=6; p.lamr=1.2; p.Tend={1:22020,2:22020,3:22020}; c.pend=0; c.sn=(c.sn+15)//16*16; recover(c); t=time.time()
while c.T()<21460 and time.time()-t<95:
    L=p.plan(); a=L[0][0]; print(c.T(),'%.4f'%c.p(),a,{k:round(v) for k,v in p.best.items()},'st3',c.st[3][:3],c.mk.get(3),c.next(3),info(c)[16:],flush=True); tight_turn(p,max(a,0))
c.e.close()
