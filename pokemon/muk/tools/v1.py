import sys; sys.path.insert(0,'/tmp/m')
from c3 import *
import random; random.seed(2)
def stat(n,g,starts,seg,k=400):
    v=[]
    for _ in range(k):
        s=random.choice(starts)
        for j in range(4): _,e=g.walk(s,random.randrange(3)); s=tuple(map(float,e))
        v.append(g.val(s))
    v=np.array(v); f=v<9e4; print(n,'reach %.2f'%f.mean(),'median',np.median(v[f]) if f.any() else None,'zero %.3f'%(v==0).mean())
M=(300,189.,.01,60)
for t in((810,1350,60),(800,1360,75),(835,1400,75)): stat('G2 muk %s'%(t,),GW(*t,BOX[2],*M),[(881,1433,3.3)],300)
for t in((-150,2950,45,-.3,.5),(-150,2955,55,-.3,.7)):
    stat('G3 grimer %s'%(t,),GW(*t[:3],BOX[3],yaw=t[3:]),[(-187,2948,6.28),(-330,2931,1.5)],144)
    stat('G3 muk %s'%(t,),GW(*t[:3],BOX[3],*M,yaw=t[3:]),[(-187,2948,6.28),(-330,2931,1.5)],300)
for t in((920,-220,220),(980,-250,330)): stat('G1 muk %s'%(t,),GW(*t,BOX[1],*M),[(964,-395,5.8)],300)
