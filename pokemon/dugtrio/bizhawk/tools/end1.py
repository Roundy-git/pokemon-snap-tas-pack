from snapio import *
best=pickle.load(open('/srv/bz/land_1.p','rb')); w=[b for b in best if b[0]>=4910]; print(len(w),[b[2] for b in w]); b=w[0]; s=b[1]; lg=b[4]
A=pickle.load(open('/srv/bz/R155.p','rb'))[0]; C=pickle.load(open('/srv/bz/d3.p','rb'))[0]; pre=s[5][7]; L=list(A)+list(C)+list(pre)+list(lg); pickle.dump((L,b[3]),open('/srv/bz/full.p','wb')); print([len(q) for q in(A,C,pre,lg)],len(L))
e=Gm('en',secs=200); e.load(s[5][6]); e.c={}; e.log=[]
for q in lg: e.step(*q)
e.save('/srv/bz/w/shot4910.State'); e.log=[]; n=e.rd(PH,8*0x3a0); print([hex(n[i*0x3a0+0x20]) for i in range(8)],n[5*0x3a0:6*0x3a0][:0x1a0]==b[3][:0x1a0])
def wait(k,b='',x=0,y=0): [e.step(b,x,y) for _ in range(k)]
k=0
def sh():
    global k; e.shot('/srv/bz/w/e%02d.png'%k); k+=1
wait(20); wait(2,'Start'); wait(30); sh(); wait(2,'',0,-80); wait(10); sh(); wait(2,'A'); 
for i in range(6): wait(50); sh()
e.save('/srv/bz/w/quit.State'); pickle.dump(e.log,open('/srv/bz/endA.p','wb'))
for i in range(8): wait(2,'A'); wait(40); sh()
e.close()
