from B import *
f='shots/F5310_1_y_-1_9_10_10_151.p'; c,s,b,inp,Z,N,o,T=pickle.load(open(f,'rb')); g=G('oak',115); e=g.e
g.load(Z); 
for x in inp: g.step(*x)
b2=bytes(e.rd(0x800B0598,0x3a0)); print('same photo',sorted([b2[32+24*i:56+24*i] for i in range(3)])==sorted([b[32+24*i:56+24*i] for i in range(3)]) and b2[:32]==b[:32],len(inp),flush=True)
k=0
def st(b='',x=0,y=0,n=1):
    for _ in range(n): g.step(b,x,y)
def snap():
    global k; e.shot('/srv/bz/w/clok%02d.png'%k); k+=1
snap(); st(n=66); st('Start',n=2); st(n=50); snap(); st(y=-80,n=2); st(n=12); snap(); st('A',n=2); st(n=70); snap()
for i in range(7): st('A',n=2); st(n=58); snap()
g.save('OAK1'); g.e.close()
