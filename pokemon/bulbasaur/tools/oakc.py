from G import *
g=P('oak'); g.load('oak1'); g.inp=[]; k=30
def st(b='',x=0,y=0,n=1):
    for _ in range(n): g.step(b,x,y)
def snap():
    global k; g.e.shot('/tmp/po%02d.png'%k); k+=1
st('B',n=2); st(n=40); st('B',n=2); st(n=40); snap(); st(y=-80,n=2); st(n=14); st(y=-80,n=2); st(n=14); snap(); st('A',n=2); st(n=70); snap()
for i in range(21): st('A',n=2); st(n=68); snap()
st(n=120); snap(); g.save('oak2'); pickle.dump(g.inp,open('oak2.p','wb')); g.e.close()
