import sys; sys.path.insert(0,'/srv/pw/t')
from lib import *
e=open_('oakp',secs=300); e.load(W+'shot5930.State'); e.log.clear(); k=0; e.shot(W+'pshot0.png')
def st(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y)
def snap():
    global k; e.shot(W+'po%02d.png'%k); k+=1
st('Z',n=4); snap(); st(n=62); st('Start',n=2); st(n=50); snap(); st(y=-80,n=2); st(n=12); snap(); st('A',n=2); st(n=70); snap()
for i in range(6): st('A',n=2); st(n=58); snap()
e.save(W+'oak1.State'); pickle.dump(list(e.log),open('/srv/pw/t/oak1.p','wb')); e.close()
