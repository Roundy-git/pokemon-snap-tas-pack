from rl import *
import os
e=Biz('oakc',secs=170); e.step(); e.load('/srv/bz/w/FULLA.State'); L=[]
def w(k,b='',x=0,y=0):
    for i in range(k): e.step(b,x,y); L.append((b,x,y))
def s(t): e.shot('/srv/bz/w/okc_%s.png'%t)
w(20); w(2,'Start'); w(30); s('a'); w(3,'',0,-80); w(12); s('b'); w(2,'A'); w(60); s('c')
for i in range(8): w(2,'A'); w(58); s('d%d'%i)
pickle.dump(L,open('oakc.p','wb')); e.save('/srv/bz/w/OAKC1.State'); e.close()
