from sg import *
e=Biz('a2'); e.load(S+'r1_355.State'); c=Ctl(e)
print(cross(e)[:2],st(e)['p'])
for i in range(int(sys.argv[1])): c.step()
r=c.aim(.77,-.36,tol=.012); print(r,len(c.log)+355,'p',st(e)['p'])
c.step('A'); n0=len(c.log); print('throw',n0+355)
sx,sy=c.x,c.y
for i in range(100):
    c.step()
    if i in(14,30,60,78,90,99): print(n0+i+1+355,round(st(e)['p'],4),[q['pos'] for q in items(e)],[row(e,m) for m in raw(e).values()])
    if i in(20,78): e.save(S+'a2x_%d.State'%len(c.log)); pickle.dump(c.log,open('a2x_%d.log'%len(c.log),'wb')); print('saved',len(c.log))
e.close()
