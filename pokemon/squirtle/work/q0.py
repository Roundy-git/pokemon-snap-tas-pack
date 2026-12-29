from sq import *
w=world(co.start(SW)); L=[]
s0=[0]*5; t=time.time()
for k in range(1700):
    wstep(w,0,0,0); s=[v.st for v in w.v]
    if s!=s0: print(k,w.c.blk,round(w.c.m,3),[(SN[v.st],round(v.pd)) for v in w.v]); s0=s
print(time.time()-t); print(show(w),[round(x) for x in w.c.eye])
