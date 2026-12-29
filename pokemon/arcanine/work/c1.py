import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from feed import *
r=pickle.load(open('plan1.p','rb')); w=ld('q3804'); L=steps(w,r[1][:1])[0]+[(0,0,0)]*20
print(L)
g=G('c1',60); g.load('q3804'); ZE=[cpw(w)]
for u in L: z=cpw(ZE[-1]); wstep(z,*u); ZE.append(z)
i=0
for f in range(60):
    if i>=len(L): break
    u=L[i]; n=g.step(bn(u[0]),u[1],u[2]); i+=n; c=g.cart(); q=ZE[min(i,len(ZE)-1)].c
    print(f,i,u,'n',n,'last %.4f'%g.last,'m-sim %.6f'%(c['blk']+c['m']-q.blk-q.m),'at-sim',[round(c['at'][k]-c['eye'][k]-q.at[k]+q.eye[k],3) for k in range(3)],'H',len(g.H), 'pit %.4f %.4f yaw %.4f %.4f'%(g.z.pitch,q.pitch,g.z.yaw,q.yaw),[(t['id'],t['st'],[round(v) for v in t['p']]) for t in g.items() if t['st']!=2])
g.e.close()
