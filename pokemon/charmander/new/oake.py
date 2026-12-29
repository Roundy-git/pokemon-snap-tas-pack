from rl import *
# replay the known menu inputs on the 6590 run and read Oak's screen
e=Biz('oake',secs=240); e.step(); e.load('/srv/bz/w/FULLB.State'); L=[]
def s(t): e.shot('/srv/bz/w/oke_%s.png'%t)
def w(k,b='',x=0,y=0):
    for i in range(k): e.step(b,x,y); L.append((b,x,y))
for x in pickle.load(open('oakc.p','rb')): w(1,*x)
s('0')
for x in pickle.load(open('oakd.p','rb')): w(1,*x)
s('1')
for i in range(6): w(2,'A'); w(88); s('%d'%(i+2))
pickle.dump(L,open('oake.p','wb')); e.close(); print(len(L))
