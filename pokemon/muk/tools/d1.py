from ctl import *
tag,Tend,lam,maxn,pst=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); t=time.time()
g1=GW(950,-200,130,(500,2900,-1200,800)); g2=GW(765,1560,40,(650,2300,1100,1950))
if len(sys.argv)>6:
    c=Ctl(tag,'/srv/bz/w/n200.State',{1:g1,2:g2}); c.load(pickle.load(open(sys.argv[6],'rb')))
else:
    c=Ctl(tag,'/srv/bz/w/n200.State',{1:g1,2:g2})
    while c.T()<310: c.step()
    c.st={}; c.look()
if not c.stall:
    drive(c,Tend,lam,maxn=maxn,stop=lambda c:c.p()>=pst)
    c.stall=16
S=None
while c.T()<Tend and time.time()-t<150:
    drive(c,min(Tend,c.T()+300),lam,maxn=maxn,verbose=0); print(tag,'T',c.T(),'p%.4f'%c.p(),' '.join('%d:%s(%.0f,%.0f,%.2f)V%.0f'%(b,'iwX'[c.st[b][0]],*c.pose(b),c.val(b)) for b in c.w if b in c.st),'%.0fs'%(time.time()-t),flush=True)
pickle.dump(c.save('end'),open('/tmp/m/%s.p'%tag,'wb')); c.e.close()
