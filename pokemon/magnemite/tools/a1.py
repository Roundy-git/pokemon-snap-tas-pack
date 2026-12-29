from sg import *
e=Biz('a1'); e.load(S+'fwd.State'); c=Ctl(e)
for i in range(4): c.step()
print('t0',e.n)
r=c.aim(.91,-.08,tol=.01); print(r,len(c.log))
c.step('A'); print('throw at',len(c.log),st(e)['p'])
for i in range(115):
    c.step()
    if i in(20,50,80,100,114): print(len(c.log),round(st(e)['p'],4),[q['pos'] for q in items(e)],[row(e,m) for m in raw(e).values()])
    if i in(60,90,114): e.save(S+'a1_%d.State'%len(c.log)); pickle.dump(c.log,open('a1_%d.log'%len(c.log),'wb')); print('saved',len(c.log))
e.close()
