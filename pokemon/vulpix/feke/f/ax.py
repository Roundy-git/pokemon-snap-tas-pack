import sys; from take2 import *
tag=sys.argv[1]; W=W3(); q=open('/tmp/%s.wb'%tag,'rb').read(); C.memmove(C.byref(W),q,C.sizeof(W)); g=G('ax'); g.load(tag+'_x'); of=OFFW[W.c.blk]
print('sim items',[(W.it[x].kind,W.it[x].state,W.id[x],[round(c,1) for c in W.it[x].pos],round(W.it[x].rest,1)) for x in range(8) if W.it[x].state],'V',[(SN[v.st],v.ap,v.tg) for v in W.v])
print('game items',[(t['id'],t['st'],[round(t['p'][0]-of[0],1),round(t['p'][1],1),round(t['p'][2]-of[1],1)],t['rest']) for t in g.items()])
z=W
for k in range(int(sys.argv[2])):
    n=g.step('',0,0)
    for _ in range(n): z=cpw(z); wstep(z,0,0,0)
    if n: print(k,n,round(g.last,2),dev(g,z),[(t['id'],[round(t['p'][0]-of[0]),round(t['p'][1]),round(t['p'][2]-of[1])]) for t in g.items() if t['st']==1],[(z.it[x].kind,[round(c) for c in z.it[x].pos]) for x in range(8) if z.it[x].state==1])
g.e.close()
