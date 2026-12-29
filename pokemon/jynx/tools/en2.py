from a3 import *
e=Biz('en2',secs=110); e.load('/srv/bz/w/pick.State'); e.c={}; e.log=[]; k=0
def pr(b='',x=0,y=0,g=40):
    global k
    [e.step(b,x,y) for _ in range(2)]; [e.step() for _ in range(g)]; e.shot('/srv/bz/w/h%02d.png'%k); k+=1
pr('A',g=130); pr('B'); pr('',0,-80,24); pr('',0,-80,24); pr('A'); pr('A',g=80); pr('A',g=80); pr('A',g=120)
for i in range(17): pr('A',g=80); pickle.dump(list(e.log),open('endC.p','wb'))
e.close()
