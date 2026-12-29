import sys,time,pickle; sys.path[:0]=['/srv/bz']
from biz import Biz
e=Biz('oak2',secs=200); e.step(); e.load('/srv/bz/w/FV_shot.State'); e.log.clear(); k=0; e.shot('/srv/bz/w/mukv_shot0.png')
def st(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y)
def snap():
    global k; e.shot('/srv/bz/w/voak%02d.png'%k); k+=1
st('Z',n=4); snap(); st(n=62); st('Start',n=2); st(n=50); snap(); st(y=-80,n=2); st(n=12); snap(); st('A',n=2); st(n=70); snap()
for i in range(6): st('A',n=2); st(n=58); snap()
k=20; st(x=80,n=2); st(n=14); snap(); st('A',n=2); st(n=60); snap(); st('A',n=2); st(n=60); snap(); st('B',n=2); st(n=40); st('B',n=2); st(n=40); snap(); st(y=-80,n=2); st(n=14); snap(); st(y=-80,n=2); st(n=14); snap(); st('A',n=2); st(n=70); snap()
for i in range(24): st('A',n=2); st(n=68); snap()
st(n=120); snap(); pickle.dump(list(e.log),open('/tmp/m/oak_b.p','wb')); e.close()
