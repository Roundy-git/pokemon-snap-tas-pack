from lib import *
E2=(5479.7,19.6,-1544.5); G=1.24; V=50.
wrap=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def cur(e,E): g=[e.rf(0x80382C1C+4*i) for i in range(3)]; d=(g[0]-E[0],g[1]-E[1]+100,g[2]-E[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
def cv(e): return [e.rf(0x80382CA0+4*i) for i in range(3)]
def solve(e,s,T,high=False):
    E=s['E']; c=cv(e); dx,dy,dz=[T[i]-s['W'][i]-E[i] for i in range(3)]; tf=math.hypot(dx,dz)/42
    for _ in range(8):
        hx,hz=dx-c[0]*tf,dz-c[2]*tf; yy=dy-c[1]*tf; d=math.hypot(hx,hz); q=G*d*d/(2*V*V); disc=d*d-4*q*(q+yy)
        if disc<0: return math.atan2(hx,hz),None,d
        p=math.atan((d+(1 if high else -1)*math.sqrt(disc))/(2*q)); tf=d/(V*math.cos(p))
    return math.atan2(hx,hz),p,d
