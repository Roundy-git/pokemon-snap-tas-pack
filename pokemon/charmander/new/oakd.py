from rl import *
e=Biz('oakd',secs=170); e.step(); e.load('/srv/bz/w/OAKC1.State'); L=[]
def w(k,b='',x=0,y=0):
    for i in range(k): e.step(b,x,y); L.append((b,x,y))
def s(t): e.shot('/srv/bz/w/okd_%s.png'%t)
w(2,'B'); w(50); w(2,'B'); w(50); s('00'); w(3,'',0,-80); w(15); w(3,'',0,-80); w(15); s('01')
for i in range(14): w(2,'A'); w(88); s('%02d'%(i+2))
pickle.dump(L,open('oakd.p','wb')); e.save('/srv/bz/w/OAKD1.State'); e.close()
