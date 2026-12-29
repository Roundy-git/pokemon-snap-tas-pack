from z7 import *
V=[]
for z in B: V.append(z)
for q in range(70):
    z=cpw(rg.choice(B))
    for v in z.v: v.x+=rg.gauss(0,12); v.z+=rg.gauss(0,12); v.yaw+=rg.gauss(0,.5); v.at=max(60.4,min(65,v.at+.2*round(rg.gauss(0,2))))
    V.append(z)
V=[z for z in V if AL.gout(C.byref(z))>0]; R=[]
for z in V: AL.gout(C.byref(z)); R.append(val(z,C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value,True)[0])
R=np.array(R)
pickle.dump(([bytes(z) for z in V],R),open('/tmp/z8.p','wb'))
r=[]
for vx in (.36,.38,.4,.42,.45):
    for vy in (.21,.22,.23,.24,.25,.26,.27,.28):
        fl.in_dll(AL,'VX').value=vx; fl.in_dll(AL,'VY').value=vy; G=np.array([AL.gout(C.byref(z)) for z in V]); r.append((round((G-R).std()),vx,vy,round((G-R).mean()),round(np.corrcoef(G,R)[0,1],3)))
print(*sorted(r)[:10],sep='\n')
