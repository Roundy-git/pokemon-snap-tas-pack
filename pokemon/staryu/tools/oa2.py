from rl import *
import pickle
X=pickle.load(open('X_i4.p','rb')); s,i,I=X['mid']; e=Biz('oa2',secs=110); e.step(); e.load(s); rest=X['I'][len(I):]
for a in rest: e.step(*a)
ph=[e.rd(0x800B0598+j*0x3a0,0x3a0) for j in range(16)]; print('same',X['photo'] in ph,ph.index(X['photo']) if X['photo'] in ph else None,flush=True); e.log=[]; k=0
def st(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y)
def snap():
    global k; e.shot('/tmp/pq%02d.png'%k); k+=1
st(n=62); st('Start',n=2); st(n=50); snap(); st(y=-80,n=2); st(n=12); snap(); st('A',n=2); st(n=70); snap()
for i in range(6): st('A',n=2); st(n=58)
snap(); st(y=-80,n=2); st(n=16); snap(); st('A',n=2); st(n=58); snap(); st('A',n=2); st(n=58); snap()
st('B',n=2); st(n=40); snap(); st('B',n=2); st(n=40); snap(); st(y=-80,n=2); st(n=14); st(y=-80,n=2); st(n=14); snap(); st('A',n=2); st(n=70); snap()
e.save('/srv/bz/w/oa2.State'); pickle.dump(e.log,open('oa2.p','wb')); e.close()
