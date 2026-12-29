from p4 import *
# ride to p1 (R taps free), then stall until all are in, up to p2
src,dst,p1,p2,lim,lam=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]); t=time.time()
G={1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}
c=C3(dst,G); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); w={1:.7,2:1.3,3:1.}; a=P4(c,2000,14,nmax=8,lamn=0.,lamr=0,wt=w); b=P4(c,3000,15,nmax=4,lamn=lam,wt=w); n=c.T(); print(info(c,b),flush=True)
def allin(): return all(c.st[k][0]==0 and b.v(k,c.pose(k))==0 for k in G)
while time.time()-t<lim and c.p()<p2:
    p=a if c.p()<p1 else b; p.turn(p.plan()[0][0])
    if c.T()-n>300: n=c.T(); print(info(c,b),'%.0fs'%(time.time()-t),flush=True)
    if p is b and allin(): print('ALL IN'); break
print(info(c,b)); pickle.dump(c.save('end'),open(dst+'.p','wb')); c.e.close()
