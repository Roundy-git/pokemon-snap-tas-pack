import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from ds import *
s=sys.argv[1]; every=int(sys.argv[2]); ws,U_,RD,_=pickle.load(open('/srv/arc/cmp_%s.p'%s,'rb')); w=wb(ws); ZS=[cpw(w)]
for u in U_: wstep(w,*u); ZS.append(cpw(w))
print('nrand',w.nrand); last=0
for k,i,er,M,I in RD:
    if k%every or k==last: continue
    last=k; V=sorted(ZS[k].v,key=lambda v:v.seq); o=[]
    for m,v in zip(M,V): o.append('%s%.1f(%d %d)%.2f/%s%.1f(%d %d)%.2f d%.1f'%(m[0],m[1],*m[2:],SN[v.st],v.at,v.x,v.z,v.yaw,math.hypot(m[2]-v.x,m[3]-v.z)))
    print(k,i,' | '.join(o),'IT',[(hex(q[0])[-1],q[1],*[round(p) for p in q[2:]]) for q in I],[(hex(t.kind)[-1],t.state,*[round(p) for p in t.pos]) for t in ZS[k].it if t.state>0] if '-i' in sys.argv else '')
