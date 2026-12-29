from G import *; from join import *
j=pickle.load(open('best/N2_11_6010.p','rb')); g=P('oak'); g.load('N2_11')
for a in j[2]: g.step(*a)
b=bytes(g.e.rd(0x800B0598,0x3a0)); print('photo same',b==j[3],flush=True); g.e.shot('best/photo.png'); k=0; g.inp=[]
def st(b='',x=0,y=0,n=1):
    for _ in range(n): g.step(b,x,y)
def snap():
    global k; g.e.shot('/tmp/po%02d.png'%k); k+=1
st('Z',n=4); snap(); st(n=62); st('Start',n=2); st(n=50); snap(); st(y=-80,n=2); st(n=12); snap(); st('A',n=2); st(n=70); snap()
for i in range(8): st('A',n=2); st(n=58); snap()
g.save('oak1'); pickle.dump(g.inp,open('oak1.p','wb')); g.e.close()
