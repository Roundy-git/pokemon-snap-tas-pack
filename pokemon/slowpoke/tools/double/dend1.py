from sh import *
e=Biz('dend1',secs=115); e.step(); O=pickle.load(open('ea60.sh','rb')); o=[q for q in O if q[0]==6058][0]; L0=pickle.load(open('te60.pk','rb'))['log']; assert o[4][:len(L0)]==L0; S=o[4][len(L0):]; pickle.dump(o[4],open('dphoto.log','wb')); e.load('/srv/bz/w/te60.State'); e.c={}; e.log=[]
p0=e.rd(PH,8*0x3a0)
for q in S: e.step(*q)
print('same photo',newp(e,p0)==o[3]); k=0
def sh():
    global k; e.shot('/srv/bz/w/dq%02d.png'%k); k+=1
def pr(b='',x=0,y=0,g=40,h=2):
    for _ in range(h): e.step(b,x,y)
    for _ in range(g): e.step()
    sh(); e.log and pickle.dump(list(e.log),open('dend1.log','wb'))
def wait(n): [e.step() for _ in range(n)]
wait(30); sh(); pr('Start',g=30); pr('',0,-80,10); pr('A',g=50)
for i in range(5): wait(50); sh()
for i in range(4): pr('A')
e.save('/srv/bz/w/dpick.State'); pickle.dump(list(e.log),open('dend1.log','wb')); print(len(e.log)); e.close()
