# WR layout, camera only: real road spots near it, +-10 bob
from base import *
e,a,l,b,_=view_of(WR); M=mons_of(WR); s,m=compose(l,b,M,e); prep(s); E=np.load('road1.npy')
print('aim only',best_aim(s,m,e)[0])
E=E[((E[:,:3]-e)**2).sum(1)<150**2]; J=[(x[0],x[1]+q,x[2]) for x in E[::2] for q in (-10,0,10)]; print(len(J))
for r in best_spot(s,m,J,keep=14): print(r[0],[round(v) for v in J[r[3]]],np.degrees(r[1:3]).round(1))
