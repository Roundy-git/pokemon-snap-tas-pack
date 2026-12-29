import numpy as np,math
from collections import deque
from PIL import Image,ImageDraw
g=np.load('g.npz');H,T,xs,zs=g['H'],g['T'],g['xs'],g['zs'];S=20
ok=(T==0x7f4c00)
def flood(start,R):
    n=72;D=[(math.sin(2*math.pi*k/n),math.cos(2*math.pi*k/n)) for k in range(n)]
    seen=np.zeros(ok.shape,bool);q=deque()
    for s in start: seen[s]=1;q.append(s)
    f=lambda i,j:0<=i<ok.shape[0] and 0<=j<ok.shape[1] and ok[i,j]
    while q:
        i,j=q.popleft()
        for a,b in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
            l=math.hypot(a,b); 
            if not f(i+a,j+b) or seen[i+a,j+b]:continue
            if f(round(i+a/l*R/S),round(j+b/l*R/S)): seen[i+a,j+b]=1;q.append((i+a,j+b))
    return seen
sp=[(2457.3,-585.4),(1801.4,1588),(-648.7,3039.9),(1322.1,3523.8)]
im=np.zeros(ok.shape+(3,),'u1');im[ok]=(60,60,60)
hh=np.clip((H-0)/1500,0,1);im[ok]=(40+hh[ok][:,None]*120).astype('u1')
im[T==0x7f66]=(0,0,60)
Gs=[];Ms=[]
for k,(x,z) in enumerate(sp):
    s=(int(round((z-zs[0])/S)),int(round((x-xs[0])/S)))
    G=flood([s],130);M=flood(list(zip(*np.nonzero(G))),189);Gs.append(G);Ms.append(M)
    a=lambda A:(A.sum(),xs[A.any(0)].min(),xs[A.any(0)].max(),zs[A.any(1)].min(),zs[A.any(1)].max(),H[A].min(),H[A].max())
    print(k+1,'grimer',a(G),'muk',a(M))
    c=[(255,80,80),(80,255,80),(80,140,255),(255,255,80)][k]
    im[M]=im[M]//2+np.array(c)//3; im[G]=c
for a in range(4):
    for b in range(a):
        A=np.argwhere(Ms[a])*S;B=np.argwhere(Ms[b])*S
        from scipy.spatial import cKDTree
        d,_=cKDTree(A).query(B);print(b+1,a+1,'closest',d.min())
I=Image.fromarray(im[::-1]);dr=ImageDraw.Draw(I)
for x,z in sp:
    X,Y=(x-xs[0])/S,(zs[-1]-z)/S;dr.ellipse([X-3,Y-3,X+3,Y+3],outline=(255,255,255))
I=I.resize((I.width*2,I.height*2),0);I.save('reach.png');np.savez('r.npz',G=Gs,M=Ms)
