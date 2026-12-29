import sys; from take2 import *
# replays live result last act from saved state? uses state given
st,wbf,n=sys.argv[1:4]; W=W3(); q=open(wbf,'rb').read(); C.memmove(C.byref(W),q,C.sizeof(W)); g=G('ax'); g.load(st); of=OFFW[W.c.blk]; z=W
print('blk',W.c.blk,'sim items',[(W.it[x].kind,W.it[x].state,W.id[x],[round(c,1) for c in W.it[x].pos]) for x in range(8) if W.it[x].state],'V',[(SN[v.st],v.ap,v.tg,v.cmd,round(v.pd)) for v in W.v], 'cart',W.c.blk+W.c.m,g.z.blk+g.z.m)
print('game items',[(t['id'],t['st'],[round(t['p'][0]-of[0],1),round(t['p'][1],1),round(t['p'][2]-of[1],1)]) for t in g.items()], dev(g,W))
for k in range(int(n)):
    n_=g.step('',0,0)
    for _ in range(n_): z=cpw(z); wstep(z,0,0,0)
    if 1: print(k,n_,round(g.last,2),round(z.c.blk+z.c.m-g.z.blk-g.z.m,5),dev(g,z),[(t['id'],[round(t['p'][0]-of[0]),round(t['p'][1]),round(t['p'][2]-of[1])]) for t in g.items() if t['st']==1])
g.e.close()
