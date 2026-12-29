from c3 import *
import random,collections
random.seed(1); g=GW(-300,2950,60,BOX[3]); m=GW(-300,2950,60,BOX[3],300,189.,.01,60); I=0; pts=collections.Counter(); GE=[]
def full(gw,s,ch,seg):  # all poses along the walk
    k,v=gw.walk(s,ch); return k,tuple(map(float,v))
s=(-330.,2931.,1.51)
for i in range(60000):
    k,s=full(g,s,random.randrange(3),144)
    GE.append(s)
    if s[1]<3010: pts[(round(s[0]/40)*40,round(s[1]/40)*40,round((s[2]%6.2832)/(math.pi/6))%12)]+=1
print('grimer endpoints z<3000:'); 
for (x,z) in sorted({k[:2] for k in pts}): print(x,z,[pts[(x,z,y)] for y in range(12)])
print('min z',min(s[1] for s in GE))
P2=collections.Counter()
for t in range(1500):
    s=random.choice(GE)
    for j in range(6):
        ch=random.randrange(3); k,e=full(m,s,ch,300)
        for n in range(20,k,20):
            _,v=m.walk(s,ch,n); 
            if v[1]<3010: P2[(round(v[0]/40)*40,round(v[1]/40)*40,round((v[2]%6.2832)/(math.pi/6))%12)]+=1
        s=e
print('muk poses'); 
for (x,z) in sorted({k[:2] for k in P2}): print(x,z,[P2[(x,z,y)] for y in range(12)])
