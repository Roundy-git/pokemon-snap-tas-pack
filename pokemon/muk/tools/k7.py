from p4 import *
src,dst,pend,lim,free=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); t=time.time(); G={1:(980,-250,330),2:(835,1400,75),3:(-185,2950,45,-.3,.75)}
c=C3(dst,G); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P4(c,2500,14,nmax=4,lamn=20,free=free); n=c.T(); print(info(c,p),flush=True)
while time.time()-t<lim and c.p()<pend:
    p.turn(p.plan()[0][0])
    if c.T()-n>90: n=c.T(); print(info(c,p),'%.0fs'%(time.time()-t),flush=True)
print(info(c,p)); pickle.dump(c.save('end'),open(dst+'.p','wb')); c.e.close()
