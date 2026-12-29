from S import *
print(np.array_equal(M[(0,30.)][0],M[(1,30.)][0]),[k for k in M if k[0]==1][:2])
for t in range(0,94,8):
    m=M[(0,float(t))][0].reshape(-1,3); cy=(m[:,1].min()+m[:,1].max())/2; 
    print(t,round(cy),*[[int(score((0,0,0),0,p,[(0,500*math.sin(p)-cy,500*math.cos(p),math.pi+k*math.pi/12,0,t)])[2][0][2]) for k in range(13)] for p in (0,.35)])
