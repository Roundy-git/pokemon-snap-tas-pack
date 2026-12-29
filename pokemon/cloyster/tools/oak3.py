from B import *
g=G('oakc',115); e=g.e; g.load('OAK2'); k=0
for i in range(8):
    for _ in range(2): g.step('A')
    for _ in range(68): g.step('')
    e.shot('/srv/bz/w/clr%02d.png'%i)
for _ in range(150): g.step('')
e.shot('/srv/bz/w/clr08.png'); g.save('OAK3'); g.e.close()
