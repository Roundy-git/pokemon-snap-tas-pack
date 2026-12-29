from rl import *
import os
e=Biz('oak2',secs=110); e.step(); e.load('/srv/bz/w/OAK1.State'); L=[]
def w(k,b=''):
    for i in range(k): e.step(b,0,0); L.append((b,0,0))
for i in range(11): w(2,'A'); w(88); e.shot('/srv/bz/w/oak_g%d.png'%i)
pickle.dump(L,open('oak2.p','wb')); e.close()
