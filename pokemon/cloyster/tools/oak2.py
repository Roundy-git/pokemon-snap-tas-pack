from B import *
g=G('oakb',115); e=g.e; g.load('OAK1'); k=0
def st(b='',x=0,y=0,n=1):
    for _ in range(n): g.step(b,x,y)
def snap():
    global k; e.shot('/srv/bz/w/clq%02d.png'%k); k+=1
st('A',n=2); st(n=60); snap(); st('B',n=2); st(n=40); st('B',n=2); st(n=40); snap(); st(y=-80,n=2); st(n=14); st(y=-80,n=2); st(n=14); snap(); st('A',n=2); st(n=70); snap()
for i in range(12): st('A',n=2); st(n=68); snap()
g.save('OAK2'); g.e.close()
