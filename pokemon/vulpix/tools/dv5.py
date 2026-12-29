from take import *
st_,f=sys.argv[1:3]; d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); L,zs=lst(w,d['acts'],d['S']); g=G('dv'); g.load(st_); z=cpw(w); i=0; c=0
TH=[k for k,u in enumerate(L) if u[0]&0xC000]
while i<len(L):
    n=g.step(bn(L[i][0]),L[i][1],L[i][2])
    for _ in range(n): wstep(z,*L[i])
    j=i; i+=n; of=OFFW[g.z.blk]; I=g.items(); S_=[z.it[k] for k in range(8) if z.it[k].state>0]
    e=[min([math.dist((t['p'][0]-of[0],t['p'][1],t['p'][2]-of[1]),s.pos[:]) for s in S_ if s.kind==t['id']] or [-1]) for t in I]
    if any(abs(j-k)<5 for k in TH): print(j,n,L[j],'thr',g.z.thr,z.c.thr,[round(x,1) for x in e],[t['st'] for t in I],'err',round(g.last,3))
g.e.close()
