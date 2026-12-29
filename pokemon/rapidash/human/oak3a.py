from rl import *
import os
e=Biz('oak3a',secs=170); e.step(); e.load('/srv/bz/w/FN3.State'); L=[]; n=[0]
def w(k,b='',x=0,y=0):
    for i in range(k): e.step(b,x,y); L.append((b,x,y)); n[0]+=1
def s(t): e.shot('/srv/bz/w/ok3_%s.png'%t)
w(20); w(2,'Start'); w(30); s('a'); w(3,'',0,-80); w(12); s('b'); w(2,'A'); w(60); s('c')
for i in range(8): w(2,'A'); w(58); s('d%d'%i)
w(2,'B'); w(50); w(2,'B'); w(50); s('e0'); w(3,'',0,-80); w(15); w(3,'',0,-80); w(15); s('e1')
for i in range(9): w(2,'A'); w(88); s('f%d'%i)
pickle.dump(L,open('oak3a.p','wb')); e.save('/srv/bz/w/OAK3.State'); e.close()
