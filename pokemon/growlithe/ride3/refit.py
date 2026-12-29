from cost import *
import sys
out=[]
for k,d in enumerate(D):
    rg=random.Random(k); n=(100,50)[k]; f=lambda o:sum(cost(d,o)[:n])/n; b=[0]*9; sb=f(b); t0=time.time(); print(SET[k][0],'start',sb)
    while time.time()-t0<22:
        sg=rg.choice([1,.3,.1,.03]); q=list(b)
        for j in rg.sample(range(9),rg.randint(1,3)): q[j]+=rg.gauss(0,sg*(.03 if j%3==2 else 1))
        s=f(q)
        if s<sb: b,sb=q,s
    T=cost(d,b); print('fit',round(sb,3),'all',round(sum(T)/len(T),3),[round(x,2) for x in b]); print([(i,round(x,1)) for i,x in enumerate(T) if x>.4][:40])
    w,od=d[0],d[3]
    for c,i in enumerate(od): w.v[i].x+=b[3*c]; w.v[i].z+=b[3*c+1]; w.v[i].yaw+=b[3*c+2]
    open('st/w_%sg.wb'%SET[k][0],'wb').write(bytes(w))
