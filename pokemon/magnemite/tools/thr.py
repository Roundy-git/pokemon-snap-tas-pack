from o6 import *
def g2(x,z):
    i=(z-gz[0])/20; j=(x-gx[0])/20; a,b=int(i),int(j)
    if a<0 or b<0 or a>=len(gz)-1 or b>=len(gx)-1: return None
    f,q=i-a,j-b; return (GH[a,b]*(1-q)+GH[a,b+1]*q)*(1-f)+(GH[a+1,b]*(1-q)+GH[a+1,b+1]*q)*f
def fly(eye,yaw,pit,cv=(0,0,0),surf=.3):
    """throw from eye with crosshair aim yaw, pit(up +). returns (steps, first contact), (steps, rest)"""
    d=1870.; t=np.array([d*math.cos(pit)*math.sin(yaw),d*math.sin(pit)+100,d*math.cos(pit)*math.cos(yaw)]); v=t/np.linalg.norm(t)*50; v=v*.5+np.array(cv)
    x=np.array(eye,float); first=None
    for n in range(1,400):
        x0=x.copy(); v[1]-=.3; x=x+v
        G=g2(x[0],x[2])
        if G is None: return first,None
        if x[1]<=G+0:
            if first is None: first=(n,x.copy())
            e=5.; nx,nz=[(g2(x[0]+a,x[2]+b) or G)-G for a,b in((e,0),(0,e))]; N=np.array([-nx/e,1,-nz/e]); N/=np.linalg.norm(N)
            sp=np.linalg.norm(v)*2; w=v/np.linalg.norm(v); w=w-2*(w@N)*N; sp*=surf
            x[1]=G+12
            if sp<13: return first,(n,x)
            v=w*sp/2; x=x+v*1.0
    return first,None
def aims(eye,A,cv=(0,0,0),tol=12):
    """aims whose resting place is A"""
    y0=math.atan2(A[0]-eye[0],A[1]-eye[2]); R=[]
    for p in np.arange(-.45,1.0,.01):
        f,r=fly(eye,y0,p,cv)
        if r is None: continue
        d=math.hypot(r[1][0]-A[0],r[1][2]-A[1]); R.append((d,round(p,3),f[0],r[0],[round(v) for v in f[1]],[round(v) for v in r[1]]))
    R.sort(key=lambda r:r[0]); return y0,R[:6]
if __name__=='__main__':
    print(fly((-1544,109,-830),1.5717,0.,(.35,0,0)))   # game: first contact ~ step 31, rest (-583,12,-830) at ~58
    for p,A in((.273,(-971,-296)),(.29,(-1241,-633)),(.303,(-1241,-633))): print(p,aims(eyeat(p),A))
