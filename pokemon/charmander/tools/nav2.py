from herd import *
import heapq
from rsc import OK,xs,zs
GX,GZ=float(xs[0]),float(zs[0])
def okp(x,z): j,i=int(round((x-GX)/20)),int(round((z-GZ)/20)); return 0<=i<OK.shape[0] and 0<=j<OK.shape[1] and OK[i,j]
def field(x,z):
    D=np.full(OK.shape,1e9); i,j=int(round((z-GZ)/20)),int(round((x-GX)/20)); D[i,j]=0; h=[(0,i,j)]
    while h:
        d,i,j=heapq.heappop(h)
        if d>D[i,j]: continue
        for a in(-1,0,1):
            for b in(-1,0,1):
                u,v=i+a,j+b
                if (a or b) and OK[u,v] and d+20*math.hypot(a,b)<D[u,v]-1e-6: D[u,v]=d+20*math.hypot(a,b); heapq.heappush(h,(D[u,v],u,v))
    return D
def los(a,b):
    n=int(math.hypot(a[0]-b[0],a[1]-b[1])/15)+1; return all(okp(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n+1))
def fv(D,x,z): j,i=int(round((x-GX)/20)),int(round((z-GZ)/20)); return D[i,j]
