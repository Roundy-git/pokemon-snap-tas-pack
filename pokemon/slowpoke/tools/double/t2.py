from lib import *
e=Biz('t2',secs=60); e.step(); e.load('/srv/bz/w/r1N_2800.State'); e.c={}
adv(e,60); adv(e,10,'',0,40); 
for l in range(0,8): print(l,[hex(o) for o in link(e,l)][:3])
for k in range(5): e.step('A')
for i in range(6): 
    adv(e,6); print([ (l,len(list(link(e,l)))) for l in range(0,32)],items(e)); e.shot('/srv/bz/w/t2_%d.png'%i)
e.close()
