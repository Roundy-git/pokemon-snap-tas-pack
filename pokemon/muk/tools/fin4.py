from fin import *
from ceil3 import show
if __name__=='__main__':
    show(BB[0],2,BB[3])
    # best anim per monster at good spots
    base=[(840,-180,0,5),(830,1400,0,5),(-300,2890,0,0)]; J=[]; K=[]
    def add(n,P,a=80):
        K.append(n); J.append((P,a,1.3,1.42,1))
    for y in(0,1.57,3.14,4.71): add('g2 idle yaw%.1f'%y,[base[0],(830,1400,y,5),base[2]]); add('g1 idle yaw%.1f'%y,[(840,-180,y,5),base[1],base[2]])
    for a,n in((45,'walk15'),(80,'hit20'),(130,'ev10'),(140,'ev20')): add('g2 '+n,[base[0],(830,1400,0,a),base[2]]); add('g1 '+n,[(840,-180,0,a),base[1],base[2]])
    for a in(0,5,15,25,35,45,65,70,75,80,85,130,140): add('g3 anim%d'%a,base,a)
    for y in(-.6,-.3,.3,.6): add('g3 yaw%.1f'%y,[base[0],base[1],(-300,2890,y,0)])
    for x,z in((830,1500),(760,1500),(900,1300),(950,1250),(830,1330)): add('g2 at %d %d'%(x,z),[base[0],(x,z,0,5),base[2]])
    for x,z in((986,-356),(840,-500),(700,-300),(1000,-100),(1200,-300),(1400,-300)): add('g1 at %d %d'%(x,z),[(x,z,0,5),base[1],base[2]])
    with Pool(4) as p: O=p.map(h,J,chunksize=1)
    for n,o in zip(K,O): w=score(2,o[2])[2]; print(n,o[0],w[:3,3].tolist(),w[:3,2].tolist(),'p%.3f'%RK[int(o[2][0])])
