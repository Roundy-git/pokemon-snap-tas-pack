from snapio import *
e=Gm('en3',secs=260); e.load('/srv/bz/w/chosen.State'); e.c={}; e.log=[]; k=0
def wait(n,b='',x=0,y=0): [e.step(b,x,y) for _ in range(n)]
def sh():
    global k; e.shot('/srv/bz/w/h%02d.png'%k); k+=1
def pr(b='',x=0,y=0,g=40,s=0):
    wait(2,b,x,y); wait(g)
    if s: sh()
pr('B'); pr('',0,-80,24); pr('',0,-80,24); pr('A'); pr('A',g=80); pr('A',g=80); pr('A',g=120,s=1)
for i in range(15): pr('A',g=80,s=1); pickle.dump(e.log,open('/srv/bz/endC.p','wb'))
e.close()
