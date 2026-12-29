from ms import *
iz,ix=np.nonzero(r[3]); P4=np.c_[X0+10*ix,Z0+10*iz][::40]
iz,ix=np.nonzero(r[2]); P3=np.c_[X0+10*ix,Z0+10*iz]
for k in range(60,len(RK),14):
    E=RAIL[k]; vis=[]
    for x,z in P4:
        q=np.zeros(21); q[0]=k; q[8]=q[12]=q[16]=-1; q[17:21]=[x,z,0,45]; d=math.hypot(x-E[0],z-E[2]); q[3]=math.atan2(x-E[0],z-E[2]); q[4]=math.atan2(730+140-E[1],d)
        w=score(3,q)[2][3]; vis.append((w[3]/max(1,w[2]) ,w[3],round(d),round(q[3],2),round(x),round(z)))
    b=max(vis); a3=np.arctan2(P3[:,0]-E[0],P3[:,1]-E[2]); d3=np.hypot(P3[:,0]-E[0],P3[:,1]-E[2]); m=(d3>300)&(d3<750)
    dy=(a3-b[3]+math.pi)%(2*math.pi)-math.pi
    print('p%.3f'%RK[k],'G4 vis frac %.2f px %d d %d yaw %.2f'%b[:4],'frac>.5: %d/%d'%(sum(v[0]>.5 for v in vis),len(vis)),'G3 min yaw gap at 300-750: ',round(float(np.abs(dy[m]).min()),2) if m.any() else None)
