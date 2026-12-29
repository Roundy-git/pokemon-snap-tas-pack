import sys,time,pickle; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk']
from biz import Biz
e=Biz('end2',secs=200); e.step(); e.load('/srv/bz/w/SHOT5120.State'); k=0
def snap(t):
    global k; e.shot('/srv/bz/w/oak%02d.png'%k); print(k,t,e.n,flush=True); k+=1
def st(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y)
e.log.clear(); st(n=62); st('Start',n=2); st(n=50); st(y=-80,n=2); st(n=12); st('A',n=2); st(n=70)
for i in range(9): st('A',n=2); st(n=58)
snap('chosen'); st(x=80,n=2); st(n=14); snap('r1'); st(x=80,n=2); st(n=14); snap('r2'); st('A',n=2); st(n=60); snap('view'); st('A',n=2); st(n=60); snap('mark'); st('B',n=2); st(n=40); st('B',n=2); st(n=40); snap('B'); st(y=-80,n=2); st(n=14); snap('d1'); st(y=-80,n=2); st(n=14); snap('d2'); st('A',n=2); st(n=68); snap('A')
for i in range(29):
    st('A',n=2); st(n=68); (snap('A%d'%i) if 1 else 0)
st(n=120); snap('rest'); pickle.dump(e.log,open('/tmp/z/end5120.p','wb')); e.close()
