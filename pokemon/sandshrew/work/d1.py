from ride import *
g=G('d1',60); g.load('k0'); w=ldb(open('st/k0.wb','rb').read())
L,_=lst(w,[(2,56,49,-28,0x8000,0,27)]); print(len(L)); z=cpw(w)
for i in range(60):
    u=L[i]; n=g.step(bn(u[0]),u[1],u[2]); 
    if i>20: print(i,u,n,round(g.last,3),g.cart()['m'],g.cart()['blk'],len(g.mons((27,74))),g.T(),[(t['id'],t['st']) for t in g.items()])
g.e.close()
