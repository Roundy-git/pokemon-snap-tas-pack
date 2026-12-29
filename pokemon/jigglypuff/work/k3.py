from jp import *
z0=pickle_load('c1')[1]
def sim(nR,T=4983):
    q=cpy(z0)
    for i in range(T-z0.t): co.step(q,(1 if i==850 else 0)|(0x10 if i<nR else 0)|(0x2000 if i>=T-z0.t-190 else 0),0,0)
    return q
lo=min(range(760,960),key=lambda n:abs(sim(n).m-.3915) if sim(n).blk==4 else 9); print('nR',lo,sim(lo).m)
g=JG('k3',100); g.load('c1'); a=g.z.t; R={}
while g.T()<4990:
    i=g.z.t-a; g.step(('C_Right ' if i==850 else '')+('R' if i<lo else ''))
    if g.T()>4460: R[g.T()]=([m for m in g.jm() if m[0]==39],g.z.blk,g.z.m,g.z.yaw)
    if g.T() in (4540,4580): g.save('m%d'%g.T())
pickle.dump(R,open('st/track2.p','wb'))
for T in (4540,4680,4982,4984): print(T,R[T][1:3],[(m[1],m[2],m[3],[round(v,1) for v in m[4]]) for m in R[T][0]])
g.e.close()
