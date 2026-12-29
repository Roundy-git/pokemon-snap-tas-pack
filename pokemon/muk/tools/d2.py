from plan import *
tag,Tend,lam,W,H,Ts=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); t=time.time()
g1=GW(950,-200,130,(500,2900,-1200,800)); g2=GW(765,1560,40,(650,2300,1100,1950))
c=Ctl(tag,'/srv/bz/w/n200.State',{1:g1,2:g2})
while c.T()<Ts: c.step()
c.st={k:v for k,v in c.st.items() if v[2]>=302}; 
if Ts<=312: c.st={}; c.look()
c.stall=16; p=Planner(c,W,H,lam); go(c,p,Tend,t0=t)
pickle.dump(c.save('end'),open('/tmp/m/%s.p'%tag,'wb')); c.e.close()
