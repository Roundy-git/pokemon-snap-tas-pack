import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from ds import *
s,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ws,U_,RD,_=pickle.load(open('/srv/arc/cmp_%s.p'%s,'rb')); w=wb(ws); D={}
for r in RD: D[r[0]]=r
for k,u in enumerate(U_[:b],1):
    r=wstep(w,*u)
    if r&0xffff in(0xA2,0xA3): print('THROW',k,hex(r),[(hex(t.kind),t.state,t.hit,[round(p) for p in t.pos]) for t in w.it])
    if k>=a:
        V=sorted(w.v,key=lambda v:v.seq); R=D.get(k)
        print(k,u,' | '.join((('%s%.1f(%.1f %.1f)%.2f'%m) if m else '--')+'/%s%d%.1f(%.1f %.1f)%.2f t%d'%(SN[v.st],v.turn,v.at,v.x,v.z,v.yaw,v.tg) for m,v in zip(R[3] if R else [None]*3,V)),'G',[(q[1],*[round(p) for p in q[2:]]) for q in R[4]][-2:] if R else '','S',[(w.id[i],t.state,*[round(p) for p in t.pos]) for i,t in enumerate(w.it) if t.state>0])
