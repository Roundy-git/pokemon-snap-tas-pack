from an import *
w=ldw('w_M1.p'); w.nrand=0; rg=random.Random(int(sys.argv[1])); t0=time.time(); O={}; n=0
while time.time()-t0<40:
    n+=1; a=(rg.choice([0,0,0,1,2]),rg.randint(12,75),rg.randint(-80,80),rg.randint(-80,80),0x8000,0,rg.choice([0,0,rg.randint(0,250)]))
    z=cpw(w); 
    if not AL.doact(co.c,C.byref(z),C.byref(Act(*a))): continue
    s0=z.step-w.step; run(z,[(0,60,0,0)]); 
    if not all(v.st in(APP,EAT) for v in z.v): continue
    for _ in range(20):
        run(z,[(0,10,0,0)])
        if all(v.st==EAT for v in z.v): break
    else: continue
    if len({v.tg for v in z.v})>1: continue
    o=OFFW[z.c.blk]; i=z.v[0].tg; k=[j for j in range(8) if z.id[j]==i][0]; p=(z.it[k].pos[0]+o[0],z.it[k].pos[2]+o[1]); kk=(round(p[0]/80),round(p[1]/80)); c=z.step-w.step
    if kk not in O or c<O[kk][0]: O[kk]=(c,s0,a,[round(x) for x in p],z.nrand,q(z))
print(n,len(O)); pickle.dump(O,open('gat_%s.p'%sys.argv[1],'wb'))
for v in sorted(O.values(),key=lambda v:v[0])[:14]: print(v)
