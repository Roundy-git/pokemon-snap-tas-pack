from ctl import *
e=Biz('r1'); e.load(S+'fwd.State'); c=Ctl(e)
for i in range(4): c.step()
for i in range(430):
    c.step()
    if i%20==0:
        s=st(e); print(len(c.log),round(s['p'],4),round(s['yaw'],2),[row(e,m) for m in raw(e).values()])
    if i in(250,300,350,400): e.save(S+'r1_%d.State'%len(c.log)); print('saved',len(c.log))
e.close()
