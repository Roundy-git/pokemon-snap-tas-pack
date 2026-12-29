from snapio import *
e=Gm('en2',secs=85); e.load('/srv/bz/w/quit.State'); e.c={}; e.log=[]; k=0
def wait(n,b='',x=0,y=0): [e.step(b,x,y) for _ in range(n)]
def sh():
    global k; e.shot('/srv/bz/w/f%02d.png'%k); k+=1
def pr(b='',x=0,y=0,g=40): wait(2,b,x,y); wait(g); sh()
for i in range(4): pr('A')
e.save('/srv/bz/w/pick.State'); pickle.dump(e.log,open('/srv/bz/endB0.p','wb'))
pr('',0,-80,24); pr('',80,0,24); pr('A'); pr('A',g=70); wait(60); sh(); e.close()
