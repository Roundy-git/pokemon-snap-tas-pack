from sg import *
e=Biz('a3'); e.load(S+'r1_355.State'); c=Ctl(e)
for i in range(10): c.step()
r=c.aim(.77,-.36,tol=.012); 
c.step('A')
for i in range(22):
    c.step(); s=st(e); m=raw(e)[2]; print(len(c.log)+355,round(s['p'],4),[round(v) for v in s['eye']],round(s['yaw'],2),row(e,m),round(math.dist(s['eye'],[v+(100 if k==1 else 0) for k,v in enumerate(getpos(e,m))])),[q['pos'] for q in items(e)])
e.close()
