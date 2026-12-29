from ctl import *; from dr import look
k=int(sys.argv[1]); e=Biz('p%d'%k); sv='/srv/bz/w/z1_1.State'; t0=time.time(); O=[]
C=[(x,n,s,y) for s in(4,12) for x,y in((0,0),(8,0),(10,0),(14,0),(20,0),(0,8),(0,12),(0,-8),(0,-12),(-8,0),(12,-8)) for n in(4,8)][k::3]
for x,n,s,y in C:
    if time.time()-t0>70: break
    e.load(sv)
    for i in range(28): e.step('Z',x if s<=i<s+n else 0,y if s<=i<s+n else 0)
    for i in range(3): e.step('Z A')
    for i in range(6): e.step('Z')
    l=look(e.rd(0x800B0598,0x3a0)); print((x,n,s,y),[round(q,5) for q in l[1:]],flush=True)
e.close()
