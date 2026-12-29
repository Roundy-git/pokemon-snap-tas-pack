from ride import *
s=sys.argv[1]; w=ldb(open('st/k0.wb','rb').read())
A=[(1,0,0,0,0,0,0)]
z=cpw(w); 
for a in A: doact(z,a)
run(z,int(sys.argv[2])); print(show(z))
for t in ((1500,950),(1700,900),(1900,850),(2100,800)):
    b=max([thr(z,0xA3,tx=t[0],tz=t[1],wmin=0,wmax=60,cm=8,secs=3,seed=int(s)+k)[::1] for k in (0,1)],key=lambda q:-q[0]); y=cpw(z); doact(y,b[1]); 
    k=max(range(8),key=lambda i:y.id[i]); pk=0
    for i in range(300):
        run(y,1); pk=max(pk,y.it[k].pos[1])
        if y.it[k].state!=1: break
    print(t,b,'steps',i,'peak %.0f'%pk,y.it[k].state,[round(q) for q in y.it[k].pos],flush=True)
