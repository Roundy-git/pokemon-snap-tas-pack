from arm1 import *
import random,collections
random.seed(int(sys.argv[2])); mode=sys.argv[1]; N=int(sys.argv[3]); P=[];M=[]
Y0,P0=-44.335,0.765
for _ in range(N):
    x=random.uniform(359.7,363.7) if mode!='tight' else random.uniform(361.2,362.2)
    E=at_x(x)
    if mode=='human': dy,dp=random.uniform(-.5,.5),random.uniform(-.5,.5)
    elif mode=='tight': dy,dp=random.uniform(-.1,.1),random.uniform(-.1,.1)
    else: dy,dp=random.uniform(-3.5,-.7),random.uniform(-1,1)
    y,q=math.radians(Y0+dy),math.radians(P0+dp)
    P.append(setf(ph,8,*E,E[0]+20*math.cos(q)*math.sin(y),E[1]+20*math.sin(q),E[2]+20*math.cos(q)*math.cos(y))); M.append((x,dy,dp))
r=prun(P); c=collections.Counter(a['score'] for a in r); print(mode,N,sorted(c.items(),reverse=True))
print('best',max(a['clr'][3]/a['tot'][3] for a in r)); print([m for a,m in zip(r,M) if a['score']>=4080][:20])
