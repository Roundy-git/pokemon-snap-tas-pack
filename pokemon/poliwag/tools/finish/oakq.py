import sys; sys.path.insert(0,'/srv/pw/t')
from lib import *
e=open_('oakq',secs=300); e.load(W+'oak1.State'); e.log.clear(); k=20
def st(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y)
def snap():
    global k; e.shot(W+'po%02d.png'%k); k+=1
st('A',n=2); st(n=60); snap(); st('A',n=2); st(n=60); snap(); st('B',n=2); st(n=40); st('B',n=2); st(n=40); snap(); st(y=-80,n=2); st(n=14); st(y=-80,n=2); st(n=14); snap(); st('A',n=2); st(n=70); snap()
for i in range(20): st('A',n=2); st(n=68); snap()
st(n=120); snap(); pickle.dump(list(e.log),open('/srv/pw/t/oak2.p','wb')); e.close()
