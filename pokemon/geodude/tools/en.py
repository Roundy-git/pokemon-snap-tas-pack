from gb import *
lg=pickle.load(open('j/c13.p','rb'))[5][1]; n=[i for i,l in enumerate(lg) if 'A' in l[0]][-1]; lg=lg[:n+1]+[('Z',0,0)]*4
e=Biz('en',secs=160); e.step(); e.load('/srv/bz/w/S2.State'); e.c={}; e.log=[]; [e.step(*l) for l in lg]; print(T(e)); k=0
def g(n): [e.step() for _ in range(n)]
def sh():
    global k; e.shot('/srv/bz/w/e%02d.png'%k); k+=1
def pr(b='',x=0,y=0,w=40): [e.step(b,x,y) for _ in range(2)]; g(w); sh()
g(34); ph=e.rd(0x800B0598,0x3a0); sh(); pr('Start',w=30); pr('',0,-80,10); pr('A',w=300)
for i in range(4): pr('A',w=40)
pr('A',w=130); pr('B'); pr('',0,-80,24); pr('',0,-80,24); pr('A'); pr('A',w=80); pr('A',w=80); pr('A',w=120)
e.save('/srv/bz/w/oak.State'); pickle.dump((list(e.log),ph),open('j/en.p','wb'))
for i in range(12): pr('A',w=80); pickle.dump((list(e.log),ph),open('j/en.p','wb'))
e.close()
