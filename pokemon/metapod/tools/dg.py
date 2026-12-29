import sys; I=int(sys.argv[1]); sys.argv=['x','1','1']
from jo import *
P=[]
for i in range(1,5): P+=pickle.load(open('jo_%d.p'%i,'rb'))
P.sort(key=lambda p:-p[0]); from sa import eye
if I<5:
    Q=replay(P[I][6]); w,p=Q.yaw(); q=pose_of(Q.m); e=Q.z.eye[:]; r=random.Random(1); r0=det(Q); print(I,'own',P[I][-1],[round(x,1) for x in e],round(Q.z.m,4),round(Q.z.cp,3),(round(w,3),round(p,3)),q,list(r0.clr)[:4],r0.size,r0.same)
    f=lambda e,q: [climb(e,q,w,p,150,random.Random(s))[0] for s in (1,2)]
    print(I,'best aim',f(e,q)); 
    for a,b in ((q[0][1],36),(4,36),(20,36)): z=[(0,a,2.12),q[1],(0,b,2.12),q[3]]; print(I,'phase',a,b,f(e,z))
    for j in (36,37,38): z=list(q); z[1]=(1,j//2,2.12+9.9*j); print(I,'M2',j,f(e,z)); z[2]=(0,36,2.12); print(I,'M2+ph36',j,f(e,z))
    for g in G0[3:4]: E=eye(g['m'],g['cp'],g['y']); print(I,'GC eye',E,f(E,q)); z=list(q); z[1]=(1,18,368.4); z[2]=(0,36,2.12); print(I,'GC eye+36+37',f(E,z), G0[3],G0[4])
