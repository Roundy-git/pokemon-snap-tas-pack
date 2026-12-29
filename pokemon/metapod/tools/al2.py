from base import *
inp,lg=pickle.load(open('B3.p','rb')); co=course('river'); D={}
for n,c in lg: D[c['T']]=c
Tl=lg[-1][1]['T']; res=[]
for w in (59,60,61,181,182,183):
    z=co.start(w); T=303; er=[]
    # step T=304.. sim; allow offset by matching progress
    tr=[]
    for k in range(2200):
        tr.append((z.blk,z.m,list(z.eye),cpy(z) if z.blk==3 else None)); co.step(z,0x10,0,0)
        if z.blk==3 and z.m>.03: break
    q=np.array([a[0]+a[1] for a in tr])
    E=[]
    for t in range(700,Tl+1,50):
        if t not in D: continue
        c=D[t]; j=int(np.argmin(abs(q-(c['blk']+c['p'])))); E.append((t-j,round(q[j]-c['blk']-c['p'],7),round(tr[j][2][1]-c['eye'][1],3)))
    c=lg[-1][1]; j=int(np.argmin(abs(q-(c['blk']+c['p'])))); print(w,E[::6],E[-1],'last',Tl-j,q[j]-3-c['p'],[tr[j][2][i]-c['eye'][i] for i in range(3)]); res.append((abs(tr[j][2][1]-c['eye'][1]),w,j))
r=min(res); print(r); pickle.dump((r[1],r[2]),open('align.p','wb'))
