from geo import *
from collections import deque
xs=np.arange(-2000,1000,10); zs=np.arange(-900,2700,10)
ok=np.array([[ground(x,z)[1] for z in zs] for x in xs]); lab=np.zeros(ok.shape,int); n=0; I=[]
for i in range(len(xs)):
    for j in range(len(zs)):
        if ok[i,j] and not lab[i,j]:
            n+=1; q=deque([(i,j)]); lab[i,j]=n; k=0
            while q:
                a,b=q.popleft(); k+=1
                for u,v in((1,0),(-1,0),(0,1),(0,-1)):
                    c,d=a+u,b+v
                    if 0<=c<len(xs) and 0<=d<len(zs) and ok[c,d] and not lab[c,d]: lab[c,d]=n; q.append((c,d))
            if k>150: I.append((k,n,xs[i],zs[j]))
print(sorted(I)[::-1][:8]); f=lambda x,z: lab[int((x+2000)//10),int((z+900)//10)]
print('ledge',f(-600,-250),'spawns',f(600,1389),f(-267,150)); L=f(-600,-250)
g=np.array([(xs[i],zs[j]) for i,j in zip(*np.where(lab==L)) if okr(xs[i],zs[j],24)]); np.save('grid.npy',g); print(len(g))
from cart import *
co=course('volcano'); R=co.road(4,lines=1,every=8)
for p,e in [(4+r[3],r[:3]) for r in R[::4]]+[(5+r[3],r[:3]+np.array([-3000,0,2000])) for r in co.road(5,lines=1,every=8)[:60:4]]:
    d=np.hypot(g[:,0]-e[0],g[:,1]-e[2]); i=d.argmin(); print(round(float(p),3),np.round(e),'nearest',round(d[i]),g[i],'down %.2f'%math.atan2(ground(*g[i])[0]+50-e[1],d[i]),'<300:',(d<300).sum(),'<400:',(d<400).sum())
