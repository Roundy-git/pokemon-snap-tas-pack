import snipe as S
from s2bot import *
L=pickle.load(open('sn0.log','rb')); b=SB('sn1','sn0.State',L[0],secs=80); b.old=[]
o=b.step; n=[0]
for i in range(45):
    s=b.st(); w=solve(b.e,s,(5492,0,-2446)); c=cur(b.e,s['E']); up=w[1]
    ey,ep=wrap(w[0]-c[0]),up-c[1]
    wx=max(-60,min(60,-ey*140)); wx+=math.copysign(16,wx) if abs(ey)>.006 else 0
    print(s['T'],round(ey,4),round(ep,4),round(b.x),round(b.y),end=' | ')
    b.step('',wx,0)
b.e.close()
