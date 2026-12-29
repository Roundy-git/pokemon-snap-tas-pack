from aim import *
g=G('a2'); g.load('B1'); t0=time.time(); LOG=[]
def lg(n): c=g.cart(); LOG.append(dict(n=n,T=g.T(),c=c,mons=g.mons(),items=g.items(),z=bytes(g.z),seed=g.e.w(0x80040F40)))
while g.z.blk+g.z.m<2.95: g.step('R')
g.save('B29'); print(time.time()-t0,g.err)
plan=[(-600,2000),(-700,2300),(-900,2000),(-800,1700)]
for k,tg in enumerate(plan):
    while g.z.thr>30: lg(g.step(''))
    A=aimfor(g.z,tg,[15,20,26,32],hold=0); a=A[0]; print(k,tg,W(g.z),[ (round(q[0]),*q[1:4]) for q in A[:3]],a[4],[(ANN[m['an']],round(m['x']),round(m['z']),hex(m['tg'])) for m in g.mons()],flush=True)
    for _ in range(a[1]): lg(g.step('',a[2],a[3]))
    lg(g.step('A',a[2],a[3]))
    for _ in range(25): lg(g.step(''))
    print('   items',[(round(i['p'][0]),round(i['p'][2]),i['st']) for i in g.items()],g.err,g.lag[-3:],time.time()-t0,flush=True)
for _ in range(120): lg(g.step(''))
pickle.dump(LOG,open('a2.log','wb')); print(time.time()-t0); g.e.close()
