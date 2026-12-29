from G import *
# from freed A: ride on, hit C from several spots
k=int(sys.argv[1]); g=P('a3%d'%k); e=g.e; g.load('Ar60'); C_=(1368,263,-4224)
qs=[.9,.96,1.02][k::3]
for Qx in qs:
    g.load('Ar60')
    while g.q()[0]<Qx: g.step('R')
    for _ in range(3): g.step()
    cv=cvel(g); E=cart(e)['eye']; b=hits(E,cv,C_,lo=0,r=80); print(Qx,g.desc(),cv,b[:2],flush=True)
    if not b: continue
    for it in range(3):
        g.turn(b[0][2],b[0][3]); cv=cvel(g); E=cart(e)['eye']; b=hits(E,cv,C_,lo=0,r=80)
        if not b: break
    if not b: print('lost'); continue
    g.turn(b[0][2],b[0][3],tol=.003); g.step('B')
    for i in range(100):
        g.step()
        if i in(50,75,99): print(Qx,g.desc(),flush=True)
    g.save('C%d'%(100*Qx))
e.close()
