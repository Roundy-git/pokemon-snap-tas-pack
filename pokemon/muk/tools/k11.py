from p5 import *
src,dst,Ta,Tp,p2,lim,lamn=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P5(c,lamn=lamn,W=int(sys.argv[8]),H=int(sys.argv[9]),skill=float(sys.argv[10]),nmax=int(sys.argv[11])); p.Tend={1:Tp,2:Tp,3:Ta}; p.plan(); print(info5(c,p),'%.0fs'%(time.time()-t),flush=True); n=c.T()
while time.time()-t<lim and c.T()<Ta-40:
    a=p.plan()[0][0]; p.turn(a)
    if c.T()-n>180: n=c.T(); print(info5(c,p),'%.0fs'%(time.time()-t),flush=True)
print(info5(c,p)); pickle.dump(c.save('end'),open(dst+'.p','wb')); c.e.close()
