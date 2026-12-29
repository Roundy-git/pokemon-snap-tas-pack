from plan import *
src,tag,Tend,W,H,lim=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]); t=time.time()
g1=GW(1050,-250,200,(500,2900,-1200,800)); g2=GW(890,1340,85,(650,2300,1100,1950))
c=Ctl(tag,'/srv/bz/w/n200.State',{1:g1,2:g2}); c.load(pickle.load(open(src+'.p','rb'))); p=Planner(c,W,H,3)
go(c,p,Tend,stop=lambda c: all(p.v(b,p.cur(b)[1])==0 for b in (1,2) if c.st[b][0]<2) ,t0=t,limit=lim,every=600)
pickle.dump(c.save('end'),open('/tmp/m/%s.p'%tag,'wb')); c.e.close()
