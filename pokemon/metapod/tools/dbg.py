from plan import *
S=Sim()
while S.z.m<.3: S.step(0x10)
print(S.z.m,S.z.eye[:],[round(x,2) for x in S.yaw()],S.z.di,S.z.stop,S.z.dash)
for k in range(4):
    p=S.m.sph()[k]; e=S.z.eye; print(k,'az %.2f el %.2f d %.0f'%(math.atan2(p[0]-e[0],p[2]-e[2]),math.atan2(p[1]-e[1],math.hypot(p[0]-e[0],p[2]-e[2])),math.hypot(p[0]-e[0],p[2]-e[2])))
    v,Q,x=aimthrow(S,k,(),24,0,tries=80); print(v,x,Q and (Q.ev,Q.z.rx,Q.z.ry,Q.z.pitch,Q.yaw()))
Q=S.copy()
for _ in range(20): Q.step(0,0,70)
print(Q.z.pitch,Q.z.ry,Q.z.rx,Q.z.ay,Q.yaw()); print(Q.step(0x4000),Q.z.thr); i=Q.it[-1]; print(i.pos[:],i.vel[:])
for _ in range(40):
    Q.step(0)
    if Q.it: print([round(a) for a in Q.it[0].pos],end=' ')
print(Q.ev)
