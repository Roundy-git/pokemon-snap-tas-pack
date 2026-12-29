from c3 import *
src,dst,lim,W,H=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); t=time.time(); G={1:(980,-250,330),2:(835,1400,75),3:(-185,2950,45,-.3,.75)}
c=C3(dst,G); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P3(c,W,H,free=int(sys.argv[6])); n=c.T(); print(info(c,p),flush=True)

while time.time()-t<lim:
    p.turn(p.plan()[0][0])
    if c.T()-n>400: n=c.T(); print(info(c,p),view(c.e)[1],'%.0fs'%(time.time()-t),flush=True)
    if all(c.st[b][0]==0 and p.v(b,c.pose(b))==0 for b in G): print('ALL IN'); break
print(info(c,p)); pickle.dump(c.save('end'),open(dst+'.p','wb')); c.e.close()
