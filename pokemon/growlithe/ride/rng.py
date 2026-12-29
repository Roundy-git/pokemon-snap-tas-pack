from spawn import *
def dist(a,b):
    n=0
    while a!=b and n<5000: a=(a*0x343FD+0x269EC3)&0xffffffff; n+=1
    return n
g=G('rng',50); g.load('q17f'); s=g.e.w(SEED); o=[]
for k in range(70):
    b='R' if 10<=k<30 else 'C_Left' if k==40 else 'Z' if 60<k else 'B' if k==5 else ''
    n=g.step(b); t=g.e.w(SEED); o.append((k,n,dist(s,t))); s=t
print(o); g.e.close()
