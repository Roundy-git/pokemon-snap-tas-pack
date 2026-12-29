from G import *
g=P('tk'); g.load('I6'); k=[0]
def on(s):
    k[0]+=1
    if k[0]%4==0: _,y,p=aim(s.e); v=view(s.e); print(k[0],'q%.4f aim %.3f %.3f view %.3f %.3f'%(g.q()[0],y,p,v[1],v[2]),s.inp[-1])
g.on=on
trk(g,T_land(g,1520,-3850)); g.e.close()
