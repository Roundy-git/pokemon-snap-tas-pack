from p5 import *
src,dst,Tp,v,Te=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); c.pend=0
p=P5(c,W=(1500,1000,2000)[v%3],H=22,skill=(.9,.7,.95)[v%3],nmax=(4,5,3)[v%3],lamn=(.8,.5,1.)[v%3]); p.Tend={1:Tp,2:Tp,3:Tp-25}; c.sn=(c.sn+15)//16*16; k=0
while c.T()<Te and time.time()-t<95:
    p.H=max(6,min(22,(Tp-c.T())//16+2)); advance(p); k+=1
    if k%2==0: print(c.T(),'p%.4f'%c.p(),{b:round(x) for b,x in p.best.items()},'tries',p.tries,info(c)[15:],'%.0fs'%(time.time()-t),flush=True); pickle.dump(c.save('l'),open(dst+'.p','wb'))
print('F',[round(f(*c.pose(b)[:n])) for f,b,n in((F1,1,2),(F2,2,2),(F3,3,3))]); pickle.dump(c.save('l'),open(dst+'.p','wb')); c.e.close()
