from dr import *
def fixpx(p,l=1.,step=15,keys=None,bob=0):
    E=np.array(eye(p,l)); E[1]+=bob; R={}
    for i in keys if keys is not None else range(len(KEY)):
        c=keep[i].reshape(-1,3).mean(0)
        for y in range(0,360,step):
            fy=math.radians(y); d=np.array(FXP)+[0,c[1],0]-E; yw=math.atan2(d[0],d[2]); pt=math.atan2(d[1],math.hypot(d[0],d[2]))
            # use the fixed one as 'main' slot
            v,r,w=sc(E,yw,pt,(*FXP,fy),0.,i,i); R[(KEY[i],y)]=w[2] or int(v+5000-(300 if w[4] else 0))
    return R
R=fixpx(.082)
for a in(0,1,2):
    print('anim',a)
    for i in range(RG[a][0],RG[a][1]+1,4):
        v=[R[(KEY[i],y)] for y in range(0,360,15)]
        if max(v)>=140: print(' t%.1f'%KEY[i][1],v)
