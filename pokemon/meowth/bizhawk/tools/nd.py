from mk import *; import math
r=pickle.load(open('/tmp/w/ta1_12.p','rb'))[5]; I=full(r)+[('',0,0)]*6; S=2008; A=next(f for f in range(S,len(I)) if 'A' in I[f][0].split())
def hump(ax,ay,n0=24,off=2):
    J=[I[f] for f in range(S,A+14)]
    for j in range(n0):
        w=math.sin(math.pi*(j+.5)/n0); f=A-off-n0+j-S; J[f]=(J[f][0],int(round(ax*w)),int(round(ay*w)))
    return J
if __name__=="__main__":
    T={f'{x}_{y}':hump(x,y) for x,y in((0,0),(20,0),(40,0),(-30,0),(0,20),(0,40),(0,-30),(25,25),(60,20))}
    ph,lg=tr.run('/srv/bz/w/m1.State',S,T,'nd',t=100,movie='/srv/bz/w/m1.bk2')
    E=lambda p:struct.unpack('>6f',p[8:32]); b0=tr.view(E(ph['0_0'])); 
    for k in T: v=tr.view(E(ph[k])); J=T[k]; print(k,'sum',sum(j[1] for j in J),sum(j[2] for j in J),'dyaw %.5f dpitch %.5f'%(v[0]-b0[0],v[1]-b0[1]), E(ph[k])[:3])
