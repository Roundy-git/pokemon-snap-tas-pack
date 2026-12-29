from fixm import *
g=G('mk',50); g.load('q17')
for _ in range(4): g.step('')
fix(g); g.step(''); print(g.last,g.z.m); g.save('q17f')
while g.z.m<.185: g.step('')
g.step(''); g.save('q18f'); print(g.last,g.z.m,g.cart()['lat']); g.e.close()
