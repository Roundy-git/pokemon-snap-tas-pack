import tb; from tb import *
P0=[tb.P('s',x)[0] for x in np.arange(0,153,3)]; P0=max(P0,key=lambda p:p[0]); print(P0)
def j(a):
    k,at=a; s,m=compose('cave',4,[dict(id=39,anim=k,time=float(at),pos=P0,yaw=0.,spec=12,pose=26)],EYE); o=[]
    for y in np.arange(0,6.28,.1):
        move(s,m,0,P0,y); c=centres(s)[0]; a,p=angles(EYE,c); r=fast(s,EYE,at_of(EYE,a,p),m); o.append((r.clr[0],r.tot[0],at,round(y,2)))
    return o
if __name__=='__main__':
    with Pool(4) as p: R=np.array(sum(p.map(j,[(5,x) for x in range(160)],chunksize=4),[]))
    T=R[:,0].reshape(160,-1); print('max by yaw',[(round(y*.1,1),int(v)) for y,v in enumerate(T.max(0))]); print(R[np.argsort(-R[:,0])[:12]].tolist())
