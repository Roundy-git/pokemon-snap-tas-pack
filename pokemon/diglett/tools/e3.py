from snapio import *
e=Gm('en3',secs=112); e.load('/srv/bz/w/pick.State'); e.c={}; e.log=[]; k=0
def wait(n,b='',x=0,y=0): [e.step(b,x,y) for _ in range(n)]
def pr(b='',x=0,y=0,g=40,s=0):
    global k; wait(2,b,x,y); wait(g)
    if s: e.shot('/srv/bz/w/h%02d.png'%k); k+=1
pr('',0,-80,24); pr('',80,0,24); pr('A'); pr('A',g=130)
pr('B'); pr('',0,-80,24); pr('',0,-80,24); pr('A'); pr('A',g=80); pr('A',g=80); pr('A',g=120,s=1)
for i in range(11): pr('A',g=80,s=1); pickle.dump(e.log,open('/srv/bz/endC.p','wb'))
e.close()
