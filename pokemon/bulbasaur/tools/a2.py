from G import *
g=P('a2'); e=g.e; g.load('r50'); print(g.desc())
A=(600,149,-2747)
best_hit=lambda E,cv,c:[x[1:] for x in hits(E,cv,c)]
t0=time.time()
for st in('r35','r50','r60'):
    g.load(st); cv=cvel(g); E=cart(e)['eye']; b=best_hit(E,cv,A); print(st,cv,b[:4])
    if not b: continue
    _,y,p=b[0]; n=g.turn(y,p); cv=cvel(g); E=cart(e)['eye']; b=best_hit(E,cv,A); print('n',n,b[:3])
    if not b: continue
    g.turn(b[0][1],b[0][2]); g.step('B'); 
    for i in range(330):
        g.step()
        if i in(20,45,60,80,100,130,200,290,329): print(g.desc(),flush=True)
        if i==60 and st=='r50': e.shot('/srv/bz/w/bb2.png')
    g.save('A'+st)
print(time.time()-t0); e.close()
