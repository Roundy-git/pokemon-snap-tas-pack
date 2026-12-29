from a3 import *
e=Biz('en1',secs=110)
# frames cvB -> j6480
e.load('/srv/bz/w/cvB.State'); e.c={}; n=0
while e.w(0x80040CF4)<6480: e.step(); n+=1
print('empty',n,e.w(0x80040CF4)); 
F=pickle.load(open('a6_n1.full','rb')); o=[q for q in F if q[0]==(1,3)][0]
p=shoot(e,'/srv/bz/w/zt7288.State',o[2],o[3],196); print(p==o[1]); S=list(e.log); e.log=[]; k=0
def wait(k,b='',x=0,y=0): [e.step(b,x,y) for _ in range(k)]
def sh():
    global k; e.shot('/srv/bz/w/e%02d.png'%k); k+=1
wait(30); sh(); wait(2,'Start'); wait(30); sh(); wait(2,'',0,-80); wait(10); sh(); wait(2,'A')
for i in range(6): wait(50); sh()
e.save('/srv/bz/w/quit.State'); pickle.dump((n,S,list(e.log),p),open('endA.p','wb')); e.log=[]
for i in range(4): wait(2,'A'); wait(40); sh()
e.save('/srv/bz/w/pick.State'); pickle.dump(list(e.log),open('endB.p','wb')); print('ok'); e.close()
