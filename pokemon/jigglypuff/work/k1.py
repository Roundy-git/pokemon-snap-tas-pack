from jp import *
g=JG('k1',100); g.load('b6'); z0=g.z.t; R={}
while g.T()<4985:
    i=g.z.t-z0; T=g.T(); g.step(('C_Right ' if i==850 else '')+('R' if i<834 else ''))
    if T>4380: R[g.T()]=([m for m in g.jm() if m[0]==39],g.z.blk,g.z.m,g.z.yaw)
    if g.T() in (4440,4520,4600) : g.save('n%d'%g.T())
pickle.dump(R,open('st/track.p','wb'))
for T in sorted(R)[::40]: print(T,R[T][1:],[(m[1],m[2],m[3],[round(v) for v in m[4]]) for m in R[T][0]])
print(g.z.blk,W(g.z)); g.e.close()
