import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from feed import *
o=sys.argv[1]; a,b,ev=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
r=pickle.load(open('plan1.p','rb')); w=ld('q3804'); L=steps(w,r[1][:3])[0]+[(0,0,0)]*20
g=G('tr'+o,100); g.load('q3804'); ZE=[cpw(w)]
for u in L: z=cpw(ZE[-1]); wstep(z,*u); ZE.append(z)
# drive via feed in slices
of=OFFW[g.z.blk]; Z,i,n=feed(g,w,L[:a],o,60); print('at',i); t0=g.z.t-i
while g.z.t-t0<b:
    j=g.z.t-t0; u=L[j]; g.step(bn(u[0]),u[1],u[2]); j=g.z.t-t0
    if j%ev: continue
    v=sorted(ZE[min(j,len(ZE)-1)].v,key=lambda v:v.seq); print(j,'btn',L[j][0],'last %.3f'%g.last)
    for q,m in zip(v,mons3(g)): print('   G an%x %.1f (%.0f,%.0f) y%.2f | S %s %.1f (%.0f,%.0f) y%.2f'%(m['an'],m['at'],m['x']-of[0],m['z']-of[1],m['yaw'],SN[q.st],q.at,q.x,q.z,q.yaw))
    print('   it',[(t['id'],t['st'],[round(p-(of[0],0,of[1])[k]) for k,p in enumerate(t['p'])]) for t in g.items() if t['st'] in(1,2)]); zz=ZE[min(j,len(ZE)-1)]; print('   si',[(x.kind,x.state,[round(p) for p in x.pos[:]]) for x in zz.it if x.state>0])
g.e.close()
