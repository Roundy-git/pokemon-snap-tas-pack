from G import *
g=P('tk'); g.load('D20'); TL=2332
while g.T<TL-94:
    for b in('C_Left','C_Right'): g.step(b); ride(g,17)
print(g.desc()); k=[0]; F0=T_land(g,1629.2,-3664.4); last=[None]
def F(E,cv):
    r=F0(E,cv); last[0]=r; return r
def on(s):
    k[0]+=1
    if k[0]%6==0: _,y,p=aim(s.e); v=view(s.e); print(g.T,'q%.4f aim %.3f %.3f view %.3f'%(g.q()[0],y,p,v[1]),s.inp[-1],last[0])
g.on=on
trk(g,F,land=TL,mx=200); g.e.close()
