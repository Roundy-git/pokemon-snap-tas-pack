from ms import *
M=r; Xs=[];
for i in range(4):
    iz,ix=np.nonzero(M[i][::3,::3]); Xs.append((X0+30*ix,Z0+30*iz))
hf=math.atan(4/3*math.tan(math.pi/12))
res=[]
for k in range(0,len(RK),4):
    E=RAIL[k]
    A=[np.arctan2(x-E[0],z-E[2]) for x,z in Xs]; Dd=[np.hypot(x-E[0],z-E[2]) for x,z in Xs]
    c=[]
    for yaw in np.arange(-math.pi,math.pi,.02):
        ok=[np.abs((a-yaw+math.pi)%(2*math.pi)-math.pi)<hf for a in A]; c.append((sum(o.any() for o in ok),yaw,[round(d[o].min()) if o.any() else None for d,o in zip(Dd,ok)]))
    m=max(c,key=lambda t:t[0]); q=[x for x in c if x[0]==4 or (x[2][3] and x[0]>=3)]
    b=min(q,key=lambda x:min(v for v in x[2] if v)) if q else None
    res.append((round(RK[k],3),m[0],b))
last=None
for z in res:
    if z[2]: print(z[0],z[1],round(z[2][1],2),z[2][2])
print([ (z[0],z[1]) for z in res][::8])
