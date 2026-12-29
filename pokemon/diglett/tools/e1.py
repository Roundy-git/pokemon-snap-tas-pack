from snapio import *
L,p,S=pickle.load(open('full.p','rb')); e=Gm('en',secs=85); e.load('/srv/bz/w/nA20_5449.State'); e.log=[]; e.c={}
for q in S: e.step(*q)
n=e.rd(PH,8*0x3a0); print([hex(n[i*0x3a0+0x20]) for i in range(8)],n[0x3a0:2*0x3a0][:0x1a0]==p[:0x1a0]); e.save('/srv/bz/w/shot.State'); e.log=[]; k=0
def wait(k,b='',x=0,y=0): [e.step(b,x,y) for _ in range(k)]
def sh():
    global k; e.shot('/srv/bz/w/e%02d.png'%k); k+=1
wait(6); sh(); wait(20); wait(2,'Start'); wait(30); sh(); wait(2,'',0,-80); wait(10); sh(); wait(2,'A')
for i in range(6): wait(50); sh()
e.save('/srv/bz/w/quit.State'); pickle.dump(e.log,open('/srv/bz/endA.p','wb')); print('ok'); e.close()
