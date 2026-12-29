from sh import *
e=Biz('end2',secs=115); e.step(); e.load('/srv/bz/w/slpick.State'); e.c={}; e.log=[]; k=0
def pr(b='',x=0,y=0,g=40):
    global k
    [e.step(b,x,y) for _ in range(2)]; [e.step() for _ in range(g)]; e.shot('/srv/bz/w/k%02d.png'%k); k+=1; pickle.dump(list(e.log),open('end2.log','wb'))
pr('A',g=130); pr('B'); pr('',0,-80,24); pr('',0,-80,24); pr('A'); pr('A',g=80); pr('A',g=80); pr('A',g=120)
for i in range(17): pr('A',g=80)
e.close()
